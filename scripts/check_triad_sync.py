#!/usr/bin/env python3
"""Read-only drift reporter comparing website CONTENT_PROVENANCE.yaml against local QSL Triad & vault."""

from __future__ import annotations

import sys

sys.dont_write_bytecode = True

import datetime as dt
import re
import subprocess
from pathlib import Path
from typing import Any

import yaml

WEBSITE_ROOT = Path(__file__).resolve().parents[1]
if ".worktrees" in WEBSITE_ROOT.parts:
    # Normalize from admin/personal-website/.worktrees/<name> -> admin/personal-website -> hub
    HUB_ROOT = WEBSITE_ROOT.parents[3]
else:
    HUB_ROOT = WEBSITE_ROOT.parents[1]

PROVENANCE_PATH = WEBSITE_ROOT / "doc" / "CONTENT_PROVENANCE.yaml"
QSL_ROOT = HUB_ROOT / "research" / "qsl"
VAULT_ROOT = HUB_ROOT / "admin" / "website-embargo-vault"
FM_RE = re.compile(r"^---\s*\n(.*?)\n---", re.DOTALL)


def _git_head(repo_dir: Path) -> str:
    if not (repo_dir / ".git").exists():
        return ""
    res = subprocess.run(
        ["git", "--no-optional-locks", "-C", str(repo_dir), "rev-parse", "main"],
        text=True,
        capture_output=True,
        check=False,
        timeout=10,
    )
    return res.stdout.strip() if res.returncode == 0 else ""


def check_sync() -> int:
    if not PROVENANCE_PATH.is_file():
        print(f"[ERROR] Missing provenance manifest: {PROVENANCE_PATH}", file=sys.stderr)
        return 1
    data: dict[str, Any] = yaml.safe_load(PROVENANCE_PATH.read_text(encoding="utf-8")) or {}
    entries = data.get("entries") or []
    missing_local_paths = [e["website_path"] for e in entries if not (WEBSITE_ROOT / str(e["website_path"])).is_file()]
    if missing_local_paths:
        print(f"[ERROR] Provenance references missing website files: {missing_local_paths}", file=sys.stderr)
        return 1

    if not QSL_ROOT.is_dir():
        print(f"[TRIAD-SYNC] Verified {len(entries)} provenance targets; sibling research/qsl absent (CI mode).")
        return 0

    ahead_upstream: list[str] = []
    checked = 0
    for e in entries:
        repo = str(e.get("upstream_repo", ""))
        up_path = str(e.get("upstream_path", ""))
        rdir = (HUB_ROOT / "study" / "seminars-and-courses") if repo == "seminars-and-courses" else (QSL_ROOT / repo)
        if not rdir.is_dir():
            continue
        if up_path and not (rdir / up_path).exists():
            print(f"[WARN] Upstream path not found: {repo}/{up_path}")
        head_sha = _git_head(rdir)
        recorded = str(e.get("synced_git_sha", ""))
        checked += 1
        if head_sha and recorded and head_sha != recorded:
            ahead_upstream.append(f"{e['website_path']} <- {repo} ({recorded[:8]} -> {head_sha[:8]})")

    matured_ready = 0
    today = dt.date.today().isoformat()
    daily_dir = VAULT_ROOT / "daily_log"
    if daily_dir.is_dir():
        for md in sorted(daily_dir.glob("*.md")):
            m = FM_RE.match(md.read_text(encoding="utf-8", errors="ignore"))
            if not m:
                continue
            fm = yaml.safe_load(m.group(1)) or {}
            if str(fm.get("embargo_status", "")) not in {"published", "hold_for_owner"}:
                pub = str(fm.get("publish_after", ""))
                if pub and pub <= today:
                    matured_ready += 1

    print(
        f"[TRIAD-SYNC] checked={checked}/{len(entries)} provenance entries | "
        f"upstream_ahead={len(ahead_upstream)} | vault_matured_ready={matured_ready}"
    )
    for row in ahead_upstream:
        print(f"  - DRIFT: {row}")
    return 0


if __name__ == "__main__":
    raise SystemExit(check_sync())
