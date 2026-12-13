#!/usr/bin/env python3
"""Generate WebP thumbnails in public/media/thumbs/ for images in public/media/images/."""

from pathlib import Path
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = ROOT / "public" / "media" / "images"
THUMBS_DIR = ROOT / "public" / "media" / "thumbs"
MAX_THUMB_SIZE = (800, 800)
SUPPORTED = {".jpg", ".jpeg", ".png", ".webp"}


def main() -> None:
    THUMBS_DIR.mkdir(parents=True, exist_ok=True)
    if not IMAGES_DIR.exists():
        print(f"Images directory not found: {IMAGES_DIR}")
        return

    created = 0
    skipped = 0
    for img_path in sorted(IMAGES_DIR.iterdir()):
        if not img_path.is_file() or img_path.suffix.lower() not in SUPPORTED:
            continue
        thumb_path = THUMBS_DIR / f"{img_path.stem}.webp"
        if thumb_path.exists() and thumb_path.stat().st_mtime >= img_path.stat().st_mtime:
            skipped += 1
            continue
        with Image.open(img_path) as im:
            im = ImageOps.exif_transpose(im)
            im.thumbnail(MAX_THUMB_SIZE, Image.Resampling.LANCZOS)
            im.save(thumb_path, "WEBP", quality=82, method=6)
        created += 1
        print(f"Created thumb: {thumb_path.relative_to(ROOT)}")

    print(f"Done. Created: {created}, up-to-date: {skipped}.")


if __name__ == "__main__":
    main()
