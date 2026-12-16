#!/usr/bin/env python3
"""Filter out non-art, document, ID, passport, and thumbnail photos from media.json."""

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
MEDIA_JSON = PUBLIC / "data" / "media.json"

DEFAULT_PATTERNS = [
    r"id[\s_-]*kaart",
    r"proof[\s_-]*of[\s_-]*address",
    r"education",
    r"linkedin",
    r"passikas",
    r"passport",
    r"juhiluba",
    r"tunnistus",
    r"diplom",
    r"leping",
    r"arve",
    r"receipt",
    r"screenshot",
    r"ekraani",
    r"santex_web",
    r"sri-tang",
    r"artworks-\d+",
    r"\bscan\b",
    r"\bdoc(ument)?\b",
]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--pattern",
        action="append",
        default=[],
        help="Additional case-insensitive regex pattern to exclude (can be repeated).",
    )
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Actually update media.json and remove unreferenced files (default is dry-run).",
    )
    args = parser.parse_args()

    patterns = DEFAULT_PATTERNS + args.pattern
    combined = re.compile("|".join(f"(?:{p})" for p in patterns), re.I)

    data = json.loads(MEDIA_JSON.read_text(encoding="utf-8"))
    items = data.get("items", [])

    kept = []
    removed = []
    for item in items:
        title = item.get("title", "")
        src = item.get("src", "")
        if combined.search(title) or combined.search(src):
            removed.append(item)
        else:
            kept.append(item)

    print(f"Matched {len(removed)} item(s) to remove (out of {len(items)}):")
    for item in removed:
        print(f"  - {item.get('id')}: {item.get('title')} ({item.get('src')})")

    if not args.apply:
        print("\nDry-run only. Re-run with --apply to modify media.json and delete files.")
        return 0

    data["items"] = kept
    MEDIA_JSON.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    for item in removed:
        src = item.get("src")
        if src and not src.startswith(("http://", "https://")):
            p = PUBLIC / src
            if p.exists():
                p.unlink()
    print(f"\nUpdated {MEDIA_JSON}: {len(kept)} item(s) remaining.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
