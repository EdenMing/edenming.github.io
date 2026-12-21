# EDM Games — studio design system

## Studio homepage

- The homepage introduces EDEN as a solo developer, followed by the published games, Project Wayfarer, and direct contact.
- `assets/home/woof-icon.png` is the original borderless launcher icon from `WoofBox/woofbox-game/assets/launcher/icon_192.png`. The Crate Escape icon and both games' homepage screenshots come from the public Google Play listings. The EDM Games mark comes from `WoofBox/branding/edm-games-icon-512.png`.
- `wayfarer-aqueduct.webp` comes from `wayfarer/art/concepts/level-02/mistwheel-v1/05-forked-aqueduct.png`. The two path overlays illustrate the equipment choice on that concept artwork.
- Bricolage Grotesque and DM Sans are self-hosted. License files are in `assets/fonts/`.

## Game galleries and support

- Ink `#151716`, paper `#f3f0e7`, orange `#ff6b35`, pale green `#c9e79a`.
- Arial/Helvetica system stack; oversized tight headlines, small editorial labels.
- Identity: `assets/brand/mark.svg`, EDM / GAMES text lockup. Game logos are authentic exported artwork.
- Spacious editorial composition; cream capsule navigation; actual game screens, no fabricated device renderings.
- Native scroll with bounded, requestAnimationFrame-driven screen translation/rotation; no scroll hijacking. Reduced-motion mode removes scroll effects. No continuous autoplay.
- All content remains accessible without JavaScript. Static GitHub Pages deployment, no tracking or third-party requests.

## Asset provenance

Optimized local WebP exports, not AI-generated gameplay:

| Website asset | Source |
|---|---|
| woof-home | WoofBox/woofbox-game/layout_export/home3.png |
| woof-logo | WoofBox/woofbox-game/assets/homepage_assets/woofbox_logo_v3.png |
| woof-dog | WoofBox/woofbox-game/assets/new_dogs/golden_retriever/both_open.png |
| crate-home | CrateEscape/artifacts/banner-layouts/home-540x1170.png |
| crate-board | CrateEscape/artifacts/ingame-polish-review-v1/app/05_game.png |
| crate-logo | CrateEscape/assets/ui/shared/home-v1/title-logo-v1.png |
| crate-prop | CrateEscape/assets/ui/shared/home-v1/corner-crate-v1.png |

Sources are under `E:/codexapps/`. Development captures are labeled; replace with final release screenshots before launch. Some original captures include development UI / ad placeholders.

## Expanded game pages

- `woof-map.webp`: WoofBox/woofbox-game/layout_export/book3.png (First Steps map).
- `woof-corgi.webp`: WoofBox/woofbox-game/assets/new_dogs/corgi/win_dog.png.
- `woof-collie.webp`: WoofBox/woofbox-game/assets/new_dogs/border_collie/both_open.png.
- `crate-levels.webp`: CrateEscape/artifacts/home-win-integration/04-level-select.png.
- `crate-play.webp`: CrateEscape/artifacts/home-win-integration/05-game.png.
- `crate-tile.webp`, `crate-stone.webp`: CrateEscape/assets/themes/normal/crate.png and stone.png.
- `crate-arrow.webp`: CrateEscape/assets/ui/shared/home-v1/portal-pointer-v1.png.

Game pages retain the existing type/color system and add staggered screenshot galleries, a gameplay introduction, and an original-art display. Each image links to its full-size export. Image dimensions are included to reserve layout space before lazy loading.

Brand voice: one independent developer, first-person singular. EDM Games is a label, not a claimed multi-person studio.

## Complete dog / theme collections

- `woof-win-*.webp`: all 11 skin-specific `assets/new_dogs/<id>/win_dog.png` files plus the default husky from `assets/win_lose_screen_assets/win_dog.png`. Twelve distinct victory portraits in total.
- `crate-theme-*.webp`: 10 unique themes from `data/campaign_v2.json`, deduplicated by `theme_id`. Use each theme's `background-v1.png` and `crate-v2.png`; normal / Cozy Cargo uses `crate.png`, matching `theme_catalog.gd`.
- `tools/export_showcases.py` records exact source mapping and creates optimized copies only inside this website. It requires Pillow as an optional authoring dependency; the website/build do not.
- Dog collection: native horizontally scrollable region, visible scrollbar, snap points, progressive-enhancement previous/next controls. No autoplay or forced vertical-to-horizontal scroll.
- Theme collection: responsive grid with authentic backgrounds and crates, labeled as art previews rather than gameplay captures.
