# Ralf Tärk / ralftärk.ee — Handoff & Status Snapshot (17.12.2026)

## 1. Repository & Hosting
- **Local repo:** `/home/ralf/Projects/ralftark-ee`
- **Remote:** `https://github.com/dasReaver/ralftark-ee.git`
- **Branches:** `main` and `master` (keep both in sync; Cloudflare Pages builds from `origin/master`)
- **Live domain:** `https://ralftärk.ee` (`https://xn--ralftrk-9wa.ee`)
- **Google Drive source folder ID:** `1Uvi8NbQguP0r5wR14rtXFb1_fc6yJzFt`

## 2. Current Site State (Verified Live)
- **Previous missing-photos bug resolved:** `public/assets/photos/` is now tracked in Git and deployed to Cloudflare Pages.
- **Gallery count:** **507** items in `public/data/media.json` and `public/assets/photos/` (0 errors, 0 warnings via `scripts/validate.py`).
- **Removed items (from initial 670 files):**
  - `proof of address`, `Education` (`4572645`)
  - `IDkaart`, `IDkaart_back`, `Foto LInkedInni8`, `passikas`, `passikas200`, `passikas400`, `artworks-000040766771-y77dsi-t240x240`, `Sri-Tang-2.75`, `santex_web` (`a328058`)
  - 6 specific `IMG_20261125_*` photos (9 entries) + all 141 `GOPR*` photos (`ee1a677`)
  - `KleidiKersti`, `KleidiKersti2` (`131bf37`)
- **Untracked local dir:** `.raw_media/` (local raw source cache, not committed).

## 3. Architecture
- `public/index.html` — Landing page with background video (`assets/media/bg-video.mp4`), central card (`Laserhoov`), and link to `/gallery`.
- `public/gallery.html` + `public/assets/js/app.js` — Photo grid loaded from `data/media.json`, filtering, and Lightbox (`ESC` / `←` / `→`).
- `public/data/media.json` — Site metadata and 507 gallery entries.

## 4. Automation Scripts (`scripts/`)
**Preference:** User wants repeatable actions automated via scripts.
- `scripts/filter_photos.py` — Filter/remove photos from `public/data/media.json` and delete matching files in `public/assets/photos/`.
  - Dry-run (default): `python3 scripts/filter_photos.py --pattern "REGEX"`
  - Apply changes: `python3 scripts/filter_photos.py --pattern "REGEX" --apply`
- `scripts/deploy.sh "Commit message"` — End-to-end deploy pipeline:
  1. Removes unreferenced files in `public/assets/photos/`.
  2. Runs `python3 scripts/validate.py`.
  3. Runs `git add -A` and `git commit`.
  4. Pushes to both `origin/main` and `origin/master` (triggering Cloudflare Pages build).
- `scripts/validate.py` — Validates `media.json` references and Cloudflare Pages size limits.
- `scripts/build_media.py` — Media index builder.

## 5. Notes for Next Agent
- Always ask/confirm before deleting non-explicitly named photos (e.g., review date-stamped phone photos like `20261026_*`, `lenovo 20171214_084906`, `RT_maja_taustal`, etc. via dry-run first).
- After `./scripts/deploy.sh`, allow ~20–40s for Cloudflare Pages build propagation, then verify with cache-busted `curl` on `https://xn--ralftrk-9wa.ee/data/media.json?v=$(date +%s)`.
