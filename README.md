# EDM Games · Woof Box - Dog Logic Puzzle & Crate Escape

Static studio website for GitHub Pages. Fonts and images are hosted locally. `home.js` adds the Wayfarer route preview, and `studio.js` enhances the existing game galleries. Game and contact links work without JavaScript. Legal pages retain their original stylesheet.

## Local preview

```sh
python -m http.server 8765 --bind 127.0.0.1
```

Open http://127.0.0.1:8765. Never use this development server as a public production server.

## Project structure

- `index.html`, `home.css`, and `home.js`: homepage, game catalog, Wayfarer preview, and contact.
- `studio.css` and `studio.js`: styling and interaction for the game and support pages.
- `games.json`: source of truth for catalog records.
- `games/*.html`: generated static detail pages.
- `tools/game-template.html`: editable game-page template.
- `support.html`: contact and native, keyboard-accessible FAQ.
- `privacy.html`, `styles.css`, `app-ads.txt`: retained legal / publisher files.
- `brand-spec.md`: design decisions and source asset inventory.

## Add a game / change a store link

1. Add a record in `games.json`; keep `id` unique, lowercase, hyphen-separated. Use `tone` of `woof` or `crate` for existing art treatments, or add a new treatment in CSS.
2. Put optimized WebP logo, screen and prop images in `assets/games/`; use their filenames without extension in the JSON.
3. Add `gallery` screenshots and `art` asset records with `image` (WebP basename), `label`, descriptive `alt`, `width`, and `height`. Add `galleryTitle`, `galleryIntro`, `artTitle`, `artIntro`, `playTitle`, and `playCopy` for the expanded detail-page sections. Full-image links work without JavaScript.
4. Keep `storeUrl: null` until the public listing is verified. Then use the real `https://play.google.com/store/apps/details?id=...` URL. To feature an app icon and up to two screenshots on the homepage, supply a `home` record pointing to files in `assets/home/`.
5. Run `python tools/build.py`. This regenerates game pages, homepage catalog and sitemap. Other homepage sections are hand-curated.
6. Run `python tools/check.py`, `node --check home.js`, `node --check studio.js`, and `git diff --check`.
7. Review desktop, mobile, keyboard navigation and reduced-motion behavior before publishing.

Do not hand-edit generated game pages: edit the JSON or template instead. The site is committed as plain files so GitHub Pages needs no build service.

### Developer identity

EDM Games is one independent developer's label, not a team. Public marketing/support copy uses first-person singular. The About section explicitly covers design, code, visuals, testing, publishing, and support. Existing legal disclosures remain unchanged by the visual redesign.

### Dog portraits and theme collection

`artMode: "dogs"` creates the horizontally scrolling victory-portrait gallery. `artMode: "themes"` creates the theme grid and uses the `background` WebP basename in each art record. Other games default to the original art grid. The sections are directly linkable with `#collection`.

To refresh these source assets locally, run `python tools/export_showcases.py` (optional Pillow dependency and local game source paths required), then `python tools/build.py`. The exporter does not edit either game project. No source-game access or Pillow is needed to build, browse, or publish the already exported site.

## Remaining launch work

- Replace development captures with approved final release imagery / optional gameplay clips.
- Verify game descriptions and release status, then add confirmed store links.
- Review studio copy and branding with the owner.
- Test on physical Android and iOS browsers, including reduced motion and keyboard navigation.
- Re-check live links after a user-approved deployment. Local development does not publish anything.

## Publish with GitHub Pages

Repository Settings → Pages → Build and deployment → Source: Deploy from a branch → main → / (root) → Save.

After deployment, verify:

- https://edenming.github.io/
- https://edenming.github.io/privacy.html
- https://edenming.github.io/app-ads.txt

Use the privacy URL in Play Console and add an accessible privacy-policy link inside the game. Use the homepage as the developer website in the Play store listing. Then verify the app-ads.txt entry in AdMob against the personalized snippet from the account. Publishing this file alone does not link or approve an AdMob app.

## Release checks

- Confirm the actual AdMob/UMP SDK versions, consent implementation, teen protections, and Google Play Data Safety answers match the privacy policy. Publishing this policy does not implement consent or age handling.
- Check whether Android backup is enabled in the final merged manifest. The policy distinguishes system backups from developer-operated cloud saves.
- Reconfirm the publisher ID and app-ads.txt snippet in AdMob.
- There is no account, own level telemetry, or BigQuery integration at present. Update disclosures and obtain any required consent BEFORE introducing new processing.
- The public contact address is edenming.1007@gmail.com. Do not commit identity documents, banking information, signing keys, credentials, or player data.
- Review policy wording when game behavior changes. This is a factual disclosure draft, not legal certification.

Last content review: 2026-12-03.

## Crate Escape release checklist

- Both games use the same public privacy URL: https://edenming.github.io/privacy.html.
- Crate Escape was added based on the developer confirming local-only gameplay saves and the same advertising practices as Woof Box. Its AdMob integration is in progress; the public policy distinguishes ad-supported releases from offline development builds.
- Confirm Crate Escape target audience / age treatment, production package name, actual ad formats, SDK versions, UMP choices and privacy-options entry before submission. Do not use the prototype package as an assumed production identifier. The policy only attributes the previously declared 13+ audience to Woof Box.
- Add the shared privacy-policy URL inside Crate Escape and to its Play listing. This website update does not change the app or implement consent.
- app-ads.txt is unchanged. Its existing publisher entry can cover both apps only if both use this AdMob publisher account and list this developer website. Check the personalized snippet for each account in AdMob; app IDs and ad unit IDs are not app-ads.txt entries.
- Data Safety must include AdMob collection / sharing, not a blanket claim of no data collection. Verify against the final release SDK configuration, including any mediation adapters.
