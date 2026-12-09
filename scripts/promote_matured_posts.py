#!/usr/bin/env python3
"""Deterministic one-way promoter from private `website-embargo-vault` to `personal-website` staging.

Promotes a daily research-log post and its referenced vault figures IF AND ONLY IF:
  1. `as_of_date >= publish_after` (90-day physics embargo or configured window cleared),
  2. `embargo_status` is NOT `hold_for_owner`,
  3. Red review JSON exists under `<vault>/reviews/<stem>.json` with `verdict == "APPROVE"`
     and `scoop_risk != "high_unpublished_result"`,
  4. `require_privacy_hygiene()` passes with zero forbidden private tokens.

Rewrites `embargo_status: "published"` in the promoted staging copy and appends an
immutable SHA-256 receipt to `<vault>/promotions.jsonl`.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import re
import secrets
import shutil
import sys
from pathlib import Path
from typing import Any
import yaml

sys.dont_write_bytecode = True

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = Path(__file__).resolve().parent
SRC_DIR = REPO_ROOT / "src"
for _p in (SRC_DIR, SCRIPTS_DIR):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

from check_media_provenance import PRIVATE_REPO_SLUGS  # noqa: E402
from web_engine.domain.contracts import ContractViolationError, require_privacy_hygiene  # noqa: E402

FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n(.*)$", re.DOTALL)


def _load_promoted_ledger(receipts_file: Path) -> tuple[set[str], set[str]]:
    """Load already-promoted vault filenames and node_ids from promotions.jsonl."""
    vault_files: set[str] = set()
    node_ids: set[str] = set()
    if not receipts_file.is_file():
        return vault_files, node_ids
    for lineno, line in enumerate(receipts_file.read_text(encoding="utf-8").splitlines(), start=1):
        stripped = line.strip()
        if not stripped:
            continue
        try:
            rec = json.loads(stripped)
        except json.JSONDecodeError as exc:
            raise ContractViolationError(f"Corrupt JSON in {receipts_file}:{lineno}: {exc}") from exc
        if rec.get("vault_file"):
            vault_files.add(str(rec["vault_file"]))
        if rec.get("node_id"):
            node_ids.add(str(rec["node_id"]))
    return vault_files, node_ids


def _dest_has_revised_at(dest_md: Path) -> bool:
    """Return True if an already-staged destination post carries a non-empty revised_at field."""
    if not dest_md.is_file():
        return False
    m = FM_RE.match(dest_md.read_text(encoding="utf-8"))
    if not m:
        return False
    fm = yaml.safe_load(m.group(1)) or {}
    revised = fm.get("revised_at")
    return bool(revised and str(revised).strip())


def _require_no_private_repo_slugs(text: str, *, context: str) -> None:
    """Fail closed if any private repository slug appears in a candidate post or SVG."""
    lower = text.lower()
    for slug in PRIVATE_REPO_SLUGS:
        if slug.lower() in lower:
            raise ContractViolationError(f"Private repository slug {slug!r} detected in {context}.")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def atomic_write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + f".tmp.{os.getpid()}.{secrets.token_hex(4)}")
    tmp.write_text(text, encoding="utf-8")
    os.replace(tmp, path)


def _rewrite_embargo_status_published(raw_text: str) -> str:
    m = FM_RE.match(raw_text)
    if not m:
        raise ContractViolationError("Vault post missing YAML frontmatter.")
    fm_text, body = m.group(1), m.group(2)
    if re.search(r"(?m)^embargo_status\s*:", fm_text):
        fm_new = re.sub(r'(?m)^embargo_status\s*:.*$', 'embargo_status: "published"', fm_text)
    else:
        fm_new = fm_text.rstrip() + '\nembargo_status: "published"'
    return f"---\n{fm_new}\n---\n{body}"


def evaluate_and_promote(
    *,
    vault_dir: Path,
    site_root: Path,
    as_of_iso: str,
    dry_run: bool = False,
) -> dict[str, Any]:
    daily_dir = vault_dir / "daily_log"
    reviews_dir = vault_dir / "reviews"
    vault_assets = vault_dir / "assets" / "daily-log"
    target_feed_dir = site_root / "content" / "feed"
    target_img_dir = site_root / "assets" / "img" / "daily-log"
    receipts_file = vault_dir / "promotions.jsonl"

    promoted: list[dict[str, Any]] = []
    skipped: list[dict[str, str]] = []

    if not daily_dir.is_dir():
        return {"ok": True, "as_of": as_of_iso, "promoted": [], "skipped": []}

    promoted_vault_files, promoted_node_ids = _load_promoted_ledger(receipts_file)

    for md_path in sorted(daily_dir.glob("*.md")):
        raw = md_path.read_text(encoding="utf-8")
        m = FM_RE.match(raw)
        if not m:
            skipped.append({"file": md_path.name, "reason": "missing_frontmatter"})
            continue
        fm = yaml.safe_load(m.group(1)) or {}
        node_id = str(fm.get("id") or md_path.stem)
        status = str(fm.get("embargo_status", "quarantined"))
        publish_after = str(fm.get("publish_after", ""))

        if status == "hold_for_owner":
            skipped.append({"file": md_path.name, "reason": "hold_for_owner"})
            continue
        if not publish_after or publish_after > as_of_iso:
            skipped.append({"file": md_path.name, "reason": f"embargo_active_until_{publish_after or 'unset'}"})
            continue

        rev_path = reviews_dir / f"{md_path.stem}.json"
        if not rev_path.is_file():
            skipped.append({"file": md_path.name, "reason": "missing_red_review"})
            continue
        review = json.loads(rev_path.read_text(encoding="utf-8"))
        if str(review.get("verdict", "")).upper() != "APPROVE":
            skipped.append({"file": md_path.name, "reason": f"red_verdict_{review.get('verdict')}"})
            continue
        if str(review.get("scoop_risk", "low")).lower() == "high_unpublished_result":
            skipped.append({"file": md_path.name, "reason": "high_scoop_risk_blocked"})
            continue

        dest_md = target_feed_dir / f"log-{md_path.name}"
        if _dest_has_revised_at(dest_md):
            skipped.append({"file": md_path.name, "reason": "already_promoted_revised_in_dest"})
            continue
        if md_path.name in promoted_vault_files or node_id in promoted_node_ids:
            skipped.append({"file": md_path.name, "reason": "already_recorded_in_promotions_ledger"})
            continue

        try:
            require_privacy_hygiene(raw, context=str(md_path))
            _require_no_private_repo_slugs(raw, context=str(md_path))
        except ContractViolationError as exc:
            skipped.append({"file": md_path.name, "reason": f"privacy_violation: {exc}"})
            continue

        promoted_text = _rewrite_embargo_status_published(raw)
        dest_sha = sha256_bytes(promoted_text.encode("utf-8"))

        if dest_md.is_file() and sha256_bytes(dest_md.read_bytes()) == dest_sha:
            skipped.append({"file": md_path.name, "reason": "already_promoted_identical"})
            continue

        candidate_figs: list[tuple[str, Path]] = []
        fig_privacy_err: str | None = None
        for fig in fm.get("figures") or []:
            src_rel = str(fig.get("src", ""))
            fname = Path(src_rel).name
            v_fig = vault_assets / fname
            if fname and v_fig.is_file():
                if v_fig.suffix.lower() == ".svg":
                    svg_text = v_fig.read_text(encoding="utf-8", errors="replace")
                    if "\u22a0" in svg_text:
                        fig_privacy_err = f"SVG contains tofu glyph U+22A0 in {v_fig}"
                        break
                    try:
                        require_privacy_hygiene(svg_text, context=str(v_fig))
                        _require_no_private_repo_slugs(svg_text, context=str(v_fig))
                    except ContractViolationError as exc:
                        fig_privacy_err = str(exc)
                        break
                candidate_figs.append((fname, v_fig))
        if fig_privacy_err is not None:
            skipped.append({"file": md_path.name, "reason": f"figure_privacy_violation: {fig_privacy_err}"})
            continue

        copied_figs: list[str] = []
        for fname, v_fig in candidate_figs:
            if not dry_run:
                target_img_dir.mkdir(parents=True, exist_ok=True)
                shutil.copy2(v_fig, target_img_dir / fname)
            copied_figs.append(fname)

        if not dry_run:
            atomic_write_text(dest_md, promoted_text)
            rec = {
                "promoted_at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                "as_of_date": as_of_iso,
                "node_id": node_id,
                "vault_file": md_path.name,
                "dest_file": str(dest_md.relative_to(site_root)),
                "dest_sha256": dest_sha,
                "copied_figures": copied_figs,
                "red_review_file": rev_path.name,
            }
            with receipts_file.open("a", encoding="utf-8") as fh:
                fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
            promoted_vault_files.add(md_path.name)
            promoted_node_ids.add(node_id)

        promoted.append({"node_id": node_id, "dest": str(dest_md), "figures": copied_figs, "sha256": dest_sha})

    return {"ok": True, "as_of": as_of_iso, "dry_run": dry_run, "promoted": promoted, "skipped": skipped}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Promote matured Red-approved daily logs from private vault")
    parser.add_argument("--vault-dir", type=Path, default=Path("/home/lu/Projects/admin/website-embargo-vault"))
    parser.add_argument("--site-root", type=Path, default=REPO_ROOT / "site")
    parser.add_argument("--as-of-date", default=dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d"))
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)

    res = evaluate_and_promote(
        vault_dir=args.vault_dir,
        site_root=args.site_root,
        as_of_iso=args.as_of_date,
        dry_run=args.dry_run,
    )
    print(json.dumps(res, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
