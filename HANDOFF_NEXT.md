# Ralf Tärk / ralftark.ee — Handoff & Status Snapshot (16.12.2026)

## Current Status & Issues
1. **Repository & Deployment:**
   - Local path: `/home/ralf/Projects/ralftark-ee`
   - Git branches: `main` and `master` (both synchronized, pushed to `origin/master` and `origin/main`).
   - Hosting: Cloudflare Pages (configured to build from `master` branch). Domain: `ralftärk.ee` (`xn--ralftrk-9wa.ee`).
2. **Architecture:**
   - **Landing Page (`index.html`):** Dark background with stationary video/image background (`Laserhoov.jpg`) and a central card linking to `gallery.html`.
   - **Gallery Page (`gallery.html`):** Displays a grid of photos loaded via `public/data/media.json` with Lightbox support.
3. **Current Bug / Problem:**
   - User reports that photos fail to load (showing black boxes/placeholders in the browser).
   - Lokaalses testis (`http://127.0.0.1:8999`) pildid laevad ja `media.json` tagastab 200 OK. Võimalik, et Cloudflare Pages cache või CORS/path probleem (piltide teed `assets/photos/...` vs subdirektorid).
4. **Data:**
   - 669 optimized photos in `public/assets/photos/` (filtered out "Education" and "ID kaart").
   - Google Drive source folder ID: `1Uvi8NbQguP0r5wR14rtXFb1_fc6yJzFt`.
5. **Next Steps for Tomorrow / New Model:**
   - Inspect browser network console / CORS errors on `ralftärk.ee`.
   - Check if Cloudflare Pages deployment is actually serving `assets/photos/` correctly or if paths need absolute root leading slashes (`/assets/photos/...`).
