#!/usr/bin/env python3
"""Validate public/data/media.json, referenced local files, and Cloudflare Pages limits."""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
MEDIA_JSON = PUBLIC / "data" / "media.json"
CF_PAGES_MAX_BYTES = 25 * 1024 * 1024  # 25 MiB per-file limit on Cloudflare Pages


def is_remote_url(path: str) -> bool:
    return path.startswith("http://") or path.startswith("https://")


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    if not MEDIA_JSON.exists():
        print(f"ERROR: Missing {MEDIA_JSON}")
        return 1

    try:
        data = json.loads(MEDIA_JSON.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"ERROR: Invalid JSON in {MEDIA_JSON}: {exc}")
        return 1

    items = data.get("items")
    if not isinstance(items, list):
        print("ERROR: 'items' in media.json must be a list")
        return 1

    seen_ids: set[str] = set()
    for idx, item in enumerate(items):
        prefix = f"items[{idx}]"
        if not isinstance(item, dict):
            errors.append(f"{prefix}: entry must be an object")
            continue

        item_id = item.get("id")
        if not item_id or not isinstance(item_id, str):
            errors.append(f"{prefix}: missing string 'id'")
        elif item_id in seen_ids:
            errors.append(f"{prefix}: duplicate id '{item_id}'")
        else:
            seen_ids.add(item_id)

        item_type = item.get("type")
        if item_type not in ("image", "audio"):
            errors.append(f"{prefix} ({item_id}): 'type' must be 'image' or 'audio'")

        src = item.get("src")
        if not src or not isinstance(src, str):
            errors.append(f"{prefix} ({item_id}): missing 'src'")
        elif not is_remote_url(src):
            fpath = PUBLIC / src
            if not fpath.exists():
                errors.append(f"{prefix} ({item_id}): missing local file public/{src}")
            elif fpath.stat().st_size > CF_PAGES_MAX_BYTES:
                size_mb = fpath.stat().st_size / (1024 * 1024)
                errors.append(
                    f"{prefix} ({item_id}): public/{src} is {size_mb:.1f} MiB (>25 MiB Cloudflare Pages limit — move to R2)"
                )

        thumb = item.get("thumb")
        if thumb and not is_remote_url(thumb):
            tpath = PUBLIC / thumb
            if not tpath.exists():
                warnings.append(f"{prefix} ({item_id}): missing thumb public/{thumb}")

    for p in PUBLIC.rglob("*"):
        if p.is_file() and p.stat().st_size > CF_PAGES_MAX_BYTES:
            rel = p.relative_to(PUBLIC)
            size_mb = p.stat().st_size / (1024 * 1024)
            warnings.append(
                f"Large file in public/{rel} ({size_mb:.1f} MiB) exceeds Cloudflare Pages 25 MiB limit"
            )

    for w in warnings:
        print(f"WARN: {w}")
    for e in errors:
        print(f"ERROR: {e}")

    if errors:
        print(f"\nValidation FAILED ({len(errors)} error(s), {len(warnings)} warning(s)).")
        return 1

    print(f"Validation OK: {len(items)} item(s) checked, 0 errors, {len(warnings)} warning(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
