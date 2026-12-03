# Tierly — notes for Claude Code

Tier list web app (PWA) for a YouTube tier list video. TR/EN. Phone + desktop.
Owner: memirs. Copyright line everywhere: `© 2026 Tierly by memirs`.

## How to work with the owner
- Reply in casual Turkish.
- Don't explain GitHub upload steps after every change. He says "bitti" when he wants to ship.
- Design must feel like a professional app, not childish. Test on phone sizes (390×844, 375×667) AND desktop (1440×900).
- Never download photos of real people; the user supplies photos.

## Layout
- `src/index.html` — THE app. One file (~2700 lines): `<style>`, markup, one big `<script>`. Edit this.
- `src/sw.js` — service worker (offline cache). **Bump `CACHE = 'tierly-vN'` on every release** or phones keep the old version.
- `src/manifest.webmanifest`, icons — PWA bits.
- `build.py` — minifies `src/` → `dist/` with esbuild (`python build.py`, needs Node). `dist/` is what goes to GitHub Pages.
- Local test: `npx serve src` (or `python -m http.server -d src`), open on phone via LAN IP.

## Code structure (src/index.html)
- Main script is wrapped in a block `{ ... }`, so consts are NOT on `window`. In tests read state via localStorage, not globals.
- i18n: dictionaries `tr:{` / `en:{`, `t(key, vars)`; elements use `data-i` (text), `data-ia` (aria-label), `data-it` (title). Add every new string in BOTH languages.
- Modes (`body.one[data-mode=...]`): free (Serbest), one (Tek Tek), timed (Süreli), cmp (Kıyas: phases a → h handoff → b → r), tournament `#tour` (`tRoundOf`, `tPick`, `tUndo`, `tEnd`, `tApply`).
- `startMode(kind, keep, ok)` + `gatherCards()` — modes need cards back in the pool first.
- Home: NFS-style list carousel `#lcar` (`buildCar`, `carLayout`, `carGo`, `var CAR`), continue pill `.lccont` (✕ → `contDismiss` resets ranking).
- Sheets (bottom sheets/modals): `open(html, o)` + `sheetHead()` + `SICO` icon map; `close()`; swipe-to-close via `.grabber`.
- Lists: `listStack(id)`, `listState(id)`, `switchList`, `renameList`, export/import `.tierly` files (`exportList`, `importText`, `importAs`).
- Undo: per-list persistent history (`histSave`/`histLoad`); fly-back ghost animations (free: `.flyback`; one mode: ghost of `#flipMain` in body).
- Image export: canvas `renderBoard` / `renderChamp`, `imageSheet()`, `navigator.share`.
- Audio: Web Audio, `SFX.vol` / `MUS.vol`, `volPop()` slider popover (0 = mute).
- Perf: no `backdrop-filter` on big surfaces; `body.lite` auto-detected for weak devices; respect `calm` (reduced motion).
- `claude.use(...)` / `initSync()` code = sync for the old Claude-artifact version. In the PWA `claude` is undefined, so it's skipped (guarded). Safe to leave or delete.

## localStorage keys
- `yt-tier-v2` main list; `yt-tier-v2-<id>` other lists; suffixes `-upd`, `-hist` (undo), `-tour` (tournament progress)
- `yt-tier-lists` list index, `yt-tier-last`, `yt-tier-sfx`
- `tierly-intro`, `tierly-lang`, `tierly-lite`, `tierly-music`, `tierly-musvol`, `tierly-sfxvol`, `tierly-preset-rap`
- Never rename these: users' saved lists (with photos as data URLs) live there.

## Known open ideas
- Long names: auto-shrinking text + optional short name field (proposed, not built).
