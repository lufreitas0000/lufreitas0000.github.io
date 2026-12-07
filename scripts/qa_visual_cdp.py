#!/usr/bin/env python3
"""Pure-stdlib Chrome DevTools Protocol (CDP) visual & layout QA (`make qa-visual`)."""

from __future__ import annotations

import argparse
import base64
import functools
import hashlib
import http.server
import json
import os
import shutil
import socket
import subprocess
import tempfile
import threading
import time
import urllib.request
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

DEFAULT_ROUTES: tuple[str, ...] = (
    "/index.html",
    "/seminars/non-integrable-kitaev-layer/fixed-point-dynamics-and-basins.html",
    "/notes/index.html",
    "/notes/feed/kitaev-mf.html",
)

VIEWPORTS: tuple[tuple[str, int, int], ...] = (
    ("iphone", 390, 844),
    ("ipad_split", 375, 1024),
    ("ipad_portrait", 820, 1180),
    ("ipad_landscape", 1180, 820),
    ("desktop", 1440, 900),
)

_WS_GUID = "258EAFA5-E914-47DA-95CA-C5AB0DC85B11"


class _QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args: object) -> None:
        return


def _free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return int(s.getsockname()[1])


def find_chrome_binary() -> str | None:
    """Return the first available headless Chrome/Chromium executable path."""
    for name in ("google-chrome", "chromium", "chromium-browser"):
        found = shutil.which(name)
        if found:
            return found
    return None


def split_route_and_fragment(route: str) -> tuple[str, str | None]:
    """Normalize a site route into (path_with_query, optional_fragment)."""
    parsed = urlsplit(route)
    path = parsed.path or "/"
    if not path.startswith("/"):
        path = "/" + path
    if parsed.query:
        path = f"{path}?{parsed.query}"
    frag = parsed.fragment or None
    return path, frag


def encode_ws_frame(payload: bytes, opcode: int = 0x1, mask_key: bytes | None = None) -> bytes:
    """Encode one RFC 6455 masked client frame."""
    key = mask_key if mask_key is not None else os.urandom(4)
    if len(key) != 4:
        raise ValueError("WebSocket mask key must be 4 bytes")
    length = len(payload)
    header = bytearray([0x80 | (opcode & 0x0F)])
    if length < 126:
        header.append(0x80 | length)
    elif length <= 0xFFFF:
        header.append(0x80 | 126)
        header.extend(struct_pack_u16(length))
    else:
        header.append(0x80 | 127)
        header.extend(struct_pack_u64(length))
    masked = bytes(b ^ key[i % 4] for i, b in enumerate(payload))
    return bytes(header) + key + masked


def struct_pack_u16(n: int) -> bytes:
    return n.to_bytes(2, "big")


def struct_pack_u64(n: int) -> bytes:
    return n.to_bytes(8, "big")


class CdpClient:
    """Minimal pure-stdlib RFC 6455 WebSocket client for Chrome DevTools Protocol."""

    def __init__(self, ws_url: str, timeout: float = 15.0) -> None:
        parsed = urlsplit(ws_url)
        host = parsed.hostname or "127.0.0.1"
        port = parsed.port or 80
        target = parsed.path + (f"?{parsed.query}" if parsed.query else "")
        self.sock = socket.create_connection((host, port), timeout=timeout)
        self.sock.settimeout(timeout)

        sec_key = base64.b64encode(os.urandom(16)).decode("ascii")
        req = (
            f"GET {target} HTTP/1.1\r\n"
            f"Host: {host}:{port}\r\n"
            "Upgrade: websocket\r\n"
            "Connection: Upgrade\r\n"
            f"Sec-WebSocket-Key: {sec_key}\r\n"
            "Sec-WebSocket-Version: 13\r\n\r\n"
        ).encode("ascii")
        self.sock.sendall(req)

        buf = bytearray()
        while b"\r\n\r\n" not in buf:
            chunk = self.sock.recv(4096)
            if not chunk:
                raise RuntimeError("CDP WebSocket closed during handshake")
            buf.extend(chunk)
        header_end = buf.index(b"\r\n\r\n") + 4
        header_bytes = bytes(buf[:header_end])
        self._rx = bytearray(buf[header_end:])

        header_text = header_bytes.decode("iso-8859-1")
        if " 101 " not in header_text.splitlines()[0]:
            raise RuntimeError(f"Unexpected CDP handshake response: {header_text!r}")
        expected_accept = base64.b64encode(
            hashlib.sha1((sec_key + _WS_GUID).encode("ascii")).digest()
        ).decode("ascii")
        if expected_accept not in header_text:
            raise RuntimeError("Invalid Sec-WebSocket-Accept header from CDP target")

        self._next_id = 1
        self.events: list[dict[str, Any]] = []

    def close(self) -> None:
        try:
            self.sock.sendall(encode_ws_frame(b"", opcode=0x8))
        except OSError:
            pass
        self.sock.close()

    def _read_exact(self, n: int) -> bytes:
        while len(self._rx) < n:
            chunk = self.sock.recv(65536)
            if not chunk:
                raise RuntimeError("CDP WebSocket disconnected unexpectedly")
            self._rx.extend(chunk)
        out = bytes(self._rx[:n])
        del self._rx[:n]
        return out

    def _recv_frame(self) -> tuple[int, bool, bytes]:
        b1, b2 = self._read_exact(2)
        fin = bool(b1 & 0x80)
        opcode = b1 & 0x0F
        masked = bool(b2 & 0x80)
        length = b2 & 0x7F
        if length == 126:
            length = int.from_bytes(self._read_exact(2), "big")
        elif length == 127:
            length = int.from_bytes(self._read_exact(8), "big")
        mask = self._read_exact(4) if masked else b""
        payload = self._read_exact(length)
        if masked:
            payload = bytes(b ^ mask[i % 4] for i, b in enumerate(payload))
        return opcode, fin, payload

    def recv_json(self) -> dict[str, Any]:
        chunks: list[bytes] = []
        while True:
            opcode, fin, payload = self._recv_frame()
            if opcode == 0x9:  # Ping
                self.sock.sendall(encode_ws_frame(payload, opcode=0xA))
                continue
            if opcode == 0xA:  # Pong
                continue
            if opcode == 0x8:  # Close
                raise RuntimeError("CDP closed WebSocket")
            chunks.append(payload)
            if fin:
                return json.loads(b"".join(chunks).decode("utf-8"))  # type: ignore[no-any-return]

    def call(self, method: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        msg_id = self._next_id
        self._next_id += 1
        body = json.dumps({"id": msg_id, "method": method, "params": params or {}}).encode("utf-8")
        self.sock.sendall(encode_ws_frame(body, opcode=0x1))
        while True:
            msg = self.recv_json()
            if msg.get("id") == msg_id:
                if "error" in msg:
                    raise RuntimeError(f"CDP {method} failed: {msg['error']}")
                return msg.get("result", {})  # type: ignore[no-any-return]
            self.events.append(msg)


def _wait_cdp_ws_url(port: int, timeout: float = 10.0) -> str:
    deadline = time.monotonic() + timeout
    last_err: Exception | None = None
    while time.monotonic() < deadline:
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/json/list", timeout=1.5) as resp:
                targets = json.loads(resp.read().decode("utf-8"))
                for t in targets:
                    if t.get("type") == "page" and t.get("webSocketDebuggerUrl"):
                        return str(t["webSocketDebuggerUrl"])
        except Exception as exc:  # noqa: BLE001
            last_err = exc
        time.sleep(0.15)
    raise RuntimeError(f"Timed out waiting for Chrome CDP endpoint on port {port}: {last_err}")


def _wait_ready_and_optional(cdp: CdpClient, selector: str | None = None, timeout: float = 8.0) -> None:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        ready = _eval_js(cdp, "document.readyState")
        if ready == "complete":
            if selector is None or _eval_js(cdp, f"Boolean(document.querySelector({json.dumps(selector)}))"):
                return
        time.sleep(0.1)


def _eval_js(cdp: CdpClient, expr: str) -> Any:
    res = cdp.call(
        "Runtime.evaluate",
        {"expression": expr, "awaitPromise": True, "returnByValue": True},
    )
    if "exceptionDetails" in res:
        raise RuntimeError(f"JS exception during CDP evaluate: {res['exceptionDetails']}")
    return res.get("result", {}).get("value")


def inspect_site(
    *,
    site_dir: Path,
    routes: tuple[str, ...],
    selector: str | None = None,
    screenshots_dir: Path | None = None,
    pwa_e2e: bool = False,
) -> list[str]:
    """Serve built static HTML and inspect routes via headless Chrome CDP."""
    chrome = find_chrome_binary()
    if chrome is None:
        raise FileNotFoundError("Chrome/Chromium executable not found on PATH")
    if not site_dir.is_dir():
        raise FileNotFoundError(f"Built site directory does not exist: {site_dir}")

    handler = functools.partial(_QuietHandler, directory=str(site_dir))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    http_port = server.server_address[1]
    srv_thread = threading.Thread(target=server.serve_forever, daemon=True)
    srv_thread.start()

    cdp_port = _free_port()
    tmp_dir = Path(tempfile.mkdtemp(prefix="qa_visual_cdp_"))
    proc: subprocess.Popen[str] | None = None
    cdp: CdpClient | None = None
    issues: list[str] = []

    try:
        proc = subprocess.Popen(
            [
                chrome,
                "--headless=new",
                "--disable-gpu",
                "--no-sandbox",
                "--disable-dev-shm-usage",
                f"--remote-debugging-port={cdp_port}",
                f"--user-data-dir={tmp_dir}",
                "about:blank",
            ],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            text=True,
        )
        ws_url = _wait_cdp_ws_url(cdp_port)
        cdp = CdpClient(ws_url, timeout=20.0)
        cdp.call("Page.enable")
        cdp.call("Runtime.enable")
        cdp.call("Log.enable")

        for route in routes:
            path, fragment = split_route_and_fragment(route)
            url = f"http://127.0.0.1:{http_port}{path}"
            for vp_name, width, height in VIEWPORTS:
                cdp.events.clear()
                cdp.call(
                    "Emulation.setDeviceMetricsOverride",
                    {"width": width, "height": height, "deviceScaleFactor": 1, "mobile": vp_name == "mobile"},
                )
                cdp.call("Page.navigate", {"url": url})
                deadline = time.monotonic() + 12.0
                while time.monotonic() < deadline:
                    if _eval_js(cdp, "document.readyState") == "complete":
                        break
                    time.sleep(0.1)
                _eval_js(
                    cdp,
                    "(async () => { if (window.MathJax && MathJax.startup && MathJax.startup.promise) { await MathJax.startup.promise; } return true; })()",
                )
                # Scroll through lazy-loaded images so all below-the-fold figures actually fetch & decode
                _eval_js(
                    cdp,
                    """(async () => {
                        const imgs = [...document.querySelectorAll('img')];
                        for (const img of imgs) {
                            img.scrollIntoView({block: 'center', behavior: 'instant'});
                            if (!img.complete) {
                                await new Promise((resolve) => {
                                    img.addEventListener('load', resolve, {once: true});
                                    img.addEventListener('error', resolve, {once: true});
                                    setTimeout(resolve, 2500);
                                });
                            }
                        }
                        window.scrollTo(0, 0);
                        return imgs.length;
                    })()""",
                )
                scroll_target = f"#{fragment}" if fragment else selector
                if scroll_target:
                    _eval_js(
                        cdp,
                        f"(() => {{ const el = document.querySelector({json.dumps(scroll_target)}); if (el) {{ el.scrollIntoView({{block: 'center', behavior: 'instant'}}); }} return Boolean(el); }})()",
                    )
                    time.sleep(0.15)

                metrics = _eval_js(
                    cdp,
                    """(() => {
                        const isVisible = (el) => {
                            if (el.hidden || el.closest('[hidden]')) return false;
                            const st = window.getComputedStyle(el);
                            return st.display !== 'none' && st.visibility !== 'hidden';
                        };
                        const imgs = [...document.querySelectorAll('img')].filter(isVisible);
                        const brokenImgs = imgs.filter(i => !i.complete || i.naturalWidth === 0).map(i => i.getAttribute('src') || '');
                        const vids = [...document.querySelectorAll('video')].filter(isVisible);
                        const emptyVids = vids.filter(v => !v.currentSrc && !v.querySelector('source[src]') && !v.getAttribute('poster')).map(v => v.outerHTML.slice(0, 80));
                        return {
                            scrollWidth: document.documentElement.scrollWidth,
                            innerWidth: window.innerWidth,
                            brokenImgs,
                            emptyVids,
                        };
                    })()""",
                )
                if metrics["scrollWidth"] > metrics["innerWidth"]:
                    issues.append(
                        f"[{route} @ {vp_name}] horizontal overflow: scrollWidth={metrics['scrollWidth']} > innerWidth={metrics['innerWidth']}"
                    )
                if metrics["brokenImgs"]:
                    issues.append(f"[{route} @ {vp_name}] broken <img>: {metrics['brokenImgs']}")
                if metrics["emptyVids"]:
                    issues.append(f"[{route} @ {vp_name}] invalid <video>: {metrics['emptyVids']}")

                for ev in cdp.events:
                    if ev.get("method") == "Runtime.exceptionThrown":
                        issues.append(f"[{route} @ {vp_name}] uncaught JS exception: {ev.get('params')}")

                if pwa_e2e and vp_name in ("iphone", "ipad_split"):
                    touch_issues = _eval_js(
                        cdp,
                        """(() => {
                            const bad = [];
                            const els = document.querySelectorAll('.mobile-bottom-nav a, .directional-back-link, .feed-search-toggle');
                            for (const el of els) {
                                const r = el.getBoundingClientRect();
                                if (r.width === 0 && r.height === 0) continue;
                                if (r.height < 44) bad.push(el.className + ':' + Math.round(r.height));
                            }
                            return bad;
                        })()""",
                    )
                    if touch_issues:
                        issues.append(f"[{route} @ {vp_name}] touch target < 44px: {touch_issues}")

                if screenshots_dir is not None:
                    screenshots_dir.mkdir(parents=True, exist_ok=True)
                    shot = cdp.call("Page.captureScreenshot", {"format": "png"})
                    safe_name = route.strip("/").replace("/", "__").replace("#", "__") or "index"
                    out_png = screenshots_dir / f"{safe_name}__{vp_name}.png"
                    out_png.write_bytes(base64.b64decode(shot["data"]))

                print(f"CDP QA OK: {route} ({vp_name} {width}x{height}, scrollWidth={metrics['scrollWidth']})")

        if pwa_e2e:
            cdp.call("Emulation.setDeviceMetricsOverride", {"width": 390, "height": 844, "deviceScaleFactor": 1, "mobile": True})
            pwa_ok = True
            # 1. Public browser must have zero hub DOM nodes
            cdp.call("Page.navigate", {"url": f"http://127.0.0.1:{http_port}/notes/feed/kitaev-mf.html"})
            _wait_ready_and_optional(cdp)
            public_hub_nodes = _eval_js(cdp, "Boolean(document.querySelector('#pwa-hub-pill, #pwa-hub-drawer, #pwa-page-bar'))")
            if public_hub_nodes:
                pwa_ok = False
                issues.append("PWA E2E FAIL: hub elements leaked into public browser mode")

            # 2. Lightbox open + Escape close on seminar figure
            cdp.call("Page.navigate", {"url": f"http://127.0.0.1:{http_port}/seminars/non-integrable-kitaev-layer/fixed-point-dynamics-and-basins.html"})
            _wait_ready_and_optional(cdp, ".tufte-fullwidth-figure img")
            lb_ok = _eval_js(
                cdp,
                """(() => {
                    const img = document.querySelector('.tufte-fullwidth-figure img');
                    if (!img) return false;
                    img.click();
                    const dlg = document.getElementById('figure-lightbox');
                    const opened = Boolean(dlg && !dlg.hidden);
                    document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape', bubbles: true }));
                    const closed = Boolean(dlg && dlg.hidden);
                    return opened && closed;
                })()""",
            )
            if not lb_ok:
                pwa_ok = False
                issues.append("PWA E2E FAIL: figure lightbox open/Escape close failed")

            # 3. Standalone / ?hub=1 activation, drawer population, and ?hub=0 opt-out
            cdp.call("Page.navigate", {"url": f"http://127.0.0.1:{http_port}/notes/feed/kitaev-mf.html?hub=1"})
            _wait_ready_and_optional(cdp, "#pwa-page-bar")
            hub_ok = _eval_js(
                cdp,
                """(async () => {
                    const pill = document.getElementById('pwa-hub-pill');
                    if (!pill) return 'missing-pill';
                    pill.click();
                    await new Promise(r => setTimeout(r, 150));
                    const drawer = document.getElementById('pwa-hub-drawer');
                    if (!drawer || drawer.hidden) return 'drawer-closed';
                    const items = drawer.querySelectorAll('.pwa-hub-item');
                    if (!items.length) return 'no-update-items';
                    document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape', bubbles: true }));
                    const bar = document.getElementById('pwa-page-bar');
                    if (!bar) return 'missing-page-bar';
                    return 'ok';
                })()""",
            )
            if hub_ok != "ok":
                pwa_ok = False
                issues.append(f"PWA E2E FAIL (?hub=1 flow): {hub_ok}")

            # Verify #pwa-page-bar also renders on Seminar module pages (seminar-<id> mapping) and toggles Mark Read
            cdp.call("Page.navigate", {"url": f"http://127.0.0.1:{http_port}/seminars/non-integrable-kitaev-layer/fixed-point-dynamics-and-basins.html?hub=1"})
            _wait_ready_and_optional(cdp, "#pwa-page-bar")
            sem_bar_ok = _eval_js(
                cdp,
                """(async () => {
                    const bar = document.getElementById('pwa-page-bar');
                    if (!bar) return 'missing-seminar-page-bar';
                    const readBtn = bar.querySelector('.pwa-hub-btn');
                    if (!readBtn) return 'missing-read-btn';
                    readBtn.click();
                    await new Promise(r => setTimeout(r, 150));
                    const updatedBtn = document.querySelector('#pwa-page-bar .pwa-hub-btn');
                    return updatedBtn && updatedBtn.getAttribute('aria-pressed') === 'true' ? 'ok' : 'toggle-failed';
                })()""",
            )
            if sem_bar_ok != "ok":
                pwa_ok = False
                issues.append(f"PWA E2E FAIL (seminar page bar): {sem_bar_ok}")

            cdp.call("Page.navigate", {"url": f"http://127.0.0.1:{http_port}/index.html?hub=0"})
            _wait_ready_and_optional(cdp)
            cleared = _eval_js(cdp, "localStorage.getItem('lu_pwa_hub_optin') === null")
            if not cleared:
                pwa_ok = False
                issues.append("PWA E2E FAIL: ?hub=0 did not clear opt-in")
            if pwa_ok:
                print("CDP PWA E2E OK: public isolation, lightbox Esc, ?hub=1 Feed & Seminar bars, ?hub=0 reset")
    finally:
        if cdp is not None:
            cdp.close()
        if proc is not None and proc.poll() is None:
            proc.terminate()
            try:
                proc.wait(timeout=3.0)
            except subprocess.TimeoutExpired:
                proc.kill()
        server.shutdown()
        server.server_close()
        shutil.rmtree(tmp_dir, ignore_errors=True)
    return issues


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Headless Chrome CDP visual QA")
    parser.add_argument("--site-dir", type=Path, default=Path("build/_site"))
    parser.add_argument("--routes", nargs="+", default=list(DEFAULT_ROUTES))
    parser.add_argument("--selector", default=None)
    parser.add_argument("--screenshots-dir", type=Path, default=None)
    parser.add_argument("--allow-missing-chrome", action="store_true")
    parser.add_argument("--pwa-e2e", action="store_true")
    args = parser.parse_args(argv)

    if find_chrome_binary() is None:
        print("Chrome/Chromium binary not found; cannot run CDP visual QA.")
        return 0 if args.allow_missing_chrome else 2

    issues = inspect_site(
        site_dir=args.site_dir,
        routes=tuple(args.routes),
        selector=args.selector,
        screenshots_dir=args.screenshots_dir,
        pwa_e2e=args.pwa_e2e,
    )
    if issues:
        for issue in issues:
            print(f"CDP QA FAIL: {issue}")
        return 1
    print(f"PASS: CDP visual QA verified {len(args.routes)} route(s) across desktop & mobile viewports.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
