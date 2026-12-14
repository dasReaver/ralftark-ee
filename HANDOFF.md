# RALFTARK.EE — Project Handoff State

## Current Status (2026-12-14)
- **Repository**: `/home/ralf/Projects/ralftark-ee` (git remote: `https://github.com/dasReaver/ralftark-ee.git`, branch: `master`)
- **Latest Commits**:
  - `950c8f9`: Update background video CSS with standard responsive transform centering, add preload=auto, and lighten overlay for guaranteed visibility
  - `b7e7fff`: Fix background color fallback to dark (preventing white flash on Android/Opera) and add color-scheme meta for Dark Reader
- **Deployed via**: Cloudflare Pages (`ralftark.ee`)

## Architecture & Structure
- `public/index.html`: Main HTML file with `<meta name="color-scheme" content="dark">`, stationary video background (`<video autoplay muted loop playsinline preload="auto">`), overlay, audio toggle, and gallery grid.
- `public/assets/css/style.css`: Dark theme (`--bg: #0e0f11`), responsive fullscreen background video styling (`position: absolute; top: 50%; left: 50%; min-width: 100%; min-height: 100%; transform: translate(-50%, -50%); object-fit: cover`), and 40% dark overlay (`rgba(0, 0, 0, 0.4)`).
- `public/data/media.json`: Validated sample media items for gallery (photos, audio, project links).
- `scripts/validate.py`: Validation script ensuring `media.json` adheres to required schema.

## Known Issues / User Feedback
- User reported background video not displaying correctly across different devices/browsers (Chrome, Brave with Dark Reader, Android Chrome, Opera).
- Video element requires robust handling across mobile/desktop web views.

## Next Steps for Next Model/Session
1. Verify video playback behaviour on actual deployed `ralftark.ee` URL or test alternative video formats / poster fallback / container wrappers if autoplay is blocked by specific browser power-saving or data-saver modes.
2. Ensure gallery items display correctly alongside or over the video background.
