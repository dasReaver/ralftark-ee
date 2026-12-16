#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

MSG="${1:-Update site content and media}"

echo "=== 1. Removing unreferenced files in public/assets/photos ==="
python3 - <<'PY'
import json
from pathlib import Path

public = Path("public")
data = json.loads((public / "data" / "media.json").read_text(encoding="utf-8"))
referenced = set()
for item in data.get("items", []):
    for key in ("src", "thumb"):
        val = item.get(key)
        if val:
            referenced.add(val)

photos_dir = public / "assets" / "photos"
if photos_dir.exists():
    removed = 0
    for f in sorted(photos_dir.iterdir()):
        if f.is_file():
            rel = f"assets/photos/{f.name}"
            if rel not in referenced:
                print(f"Removing unreferenced file: {rel}")
                f.unlink()
                removed += 1
    print(f"Cleanup complete ({removed} file(s) removed).")
PY

echo "=== 2. Validating media.json and Cloudflare Pages limits ==="
python3 scripts/validate.py

echo "=== 3. Staging and committing changes ==="
git add public/ scripts/ HANDOFF.md HANDOFF_NEXT.md README.md .gitignore
if ! git diff --cached --quiet; then
    git commit -m "$MSG"
else
    echo "Nothing new to commit."
fi

echo "=== 4. Syncing main and master branches ==="
current_branch="$(git branch --show-current)"
if [ "$current_branch" != "main" ]; then
    git checkout main
fi

git branch -f master main
git push origin main master

echo "=== 5. Done! Cloudflare Pages builds from origin/master. ==="
