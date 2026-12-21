"""Regenerate catalog cards and game pages. Python 3, no dependencies."""
from pathlib import Path
import json
import re
from html import escape

ROOT = Path(__file__).resolve().parents[1]
games = json.loads((ROOT / 'games.json').read_text(encoding='utf-8'))
template = (ROOT / 'tools/game-template.html').read_text(encoding='utf-8')

def render_home_card(game, values):
    home = game.get('home')
    if home:
        icon_file = home['icon']
        if not re.fullmatch(r'[a-z0-9-]+\.(?:png|webp)', icon_file):
            raise ValueError(f'Unsafe app icon: {icon_file}')
        icon = f'<img class="app-icon" src="assets/home/{icon_file}" alt="" width="192" height="192">'
        screenshots = []
        for screen, css_class in zip(home['screens'], ('main-shot', 'second-shot')):
            filename = screen['file']
            if not re.fullmatch(r'[a-z0-9-]+\.webp', filename):
                raise ValueError(f'Unsafe homepage screenshot: {filename}')
            width, height = int(screen['width']), int(screen['height'])
            if width <= 0 or height <= 0:
                raise ValueError('Homepage screenshot dimensions must be positive')
            alt = escape(screen['alt'], quote=True)
            screenshots.append(f'<img class="{css_class}" src="assets/home/{filename}" alt="{alt}" width="{width}" height="{height}" decoding="async">')
    else:
        icon = f'<img class="app-icon" src="assets/games/{values["logo"]}.webp" alt="">'
        screenshots = [f'<img class="main-shot" src="assets/games/{values["screen"]}.webp" alt="{values["name"]} gameplay" decoding="async">']

    name = values['name']
    store_link = ''
    if game.get('storeUrl'):
        store_link = (
            f'<a class="button store" href="{values["storeUrl"]}" aria-label="{name} on Google Play">'
            'Google Play <span aria-hidden="true">↗</span></a>'
        )

    gallery = '\n              '.join(screenshots)
    return f'''        <article class="game {values['tone']}">
          <div class="info">
            {icon}
            <h3>{name}</h3>
            <p>{values['description']}</p>
            {store_link}
            <a class="game-detail" href="games/{values['id']}.html" aria-label="{name} game details">Game details <span aria-hidden="true">→</span></a>
          </div>
          <div class="preview">
            <div class="stills">
              {gallery}
            </div>
          </div>
        </article>'''



cards = []
for i, game in enumerate(games):
    for field in ('id', 'tone', 'logo', 'screen', 'prop'):
        if not re.fullmatch(r'[a-z0-9-]+', game[field]):
            raise ValueError(f'Unsafe {field}: {game[field]}')
    g = {k: escape(str(v), quote=True) for k, v in game.items()}
    def image_record(item, kind):
        if not re.fullmatch(r'[a-z0-9-]+', item['image']):
            raise ValueError('Unsafe gallery asset name')
        image = escape(item['image'])
        label = escape(item['label'])
        alt = escape(item['alt'], quote=True)
        width, height = int(item['width']), int(item['height'])
        if width <= 0 or height <= 0:
            raise ValueError('Gallery image dimensions must be positive')
        return f'<figure class="{kind}"><a href="../assets/games/{image}.webp" aria-label="View full image: {alt}"><img src="../assets/games/{image}.webp" alt="{alt}" width="{width}" height="{height}" loading="lazy" decoding="async"></a><figcaption>{label}</figcaption></figure>'
    following = games[(i + 1) % len(games)]
    art_mode = game.get('artMode', 'grid')
    if art_mode == 'dogs':
        portraits = ''.join(image_record(item, 'dog-portrait') for item in game['art'])
        art_html = f'''<div class="dog-gallery-toolbar"><span>{len(game['art']):02d} DOGS / VICTORY PORTRAITS</span><div class="gallery-controls" hidden><button type="button" data-gallery-step="-1" aria-controls="dog-gallery" aria-label="Previous dogs">←</button><button type="button" data-gallery-step="1" aria-controls="dog-gallery" aria-label="Next dogs">→</button></div></div><div id="dog-gallery" class="dog-rail" tabindex="0" role="region" aria-label="All Woof Box victory portraits, scroll horizontally">{portraits}</div><p class="art-footnote">Scroll sideways to meet everyone. Select a portrait to see the full artwork.</p>'''
    elif art_mode == 'themes':
        previews = []
        for index, item in enumerate(game['art'], start=1):
            if not re.fullmatch(r'[a-z0-9-]+', item['background']):
                raise ValueError('Unsafe theme background')
            image, background = item['image'], item['background']
            label, alt = escape(item['label']), escape(item['alt'], quote=True)
            previews.append(f'''<figure class="theme-card"><a class="theme-preview" href="../assets/games/{image}.webp" aria-label="View {alt}"><img class="theme-background" src="../assets/games/{background}.webp" alt="" loading="lazy"><img class="theme-crate" src="../assets/games/{image}.webp" alt="{alt}" width="{int(item['width'])}" height="{int(item['height'])}" loading="lazy"></a><figcaption><span>{index:02d}</span>{label}</figcaption></figure>''')
        art_html = '<div class="theme-grid">' + ''.join(previews) + '</div><p class="art-footnote">Theme artwork previews assembled from the game’s original backgrounds and crate assets; not gameplay screenshots.</p>'
    else:
        art_html = '<div class="art-grid">' + ''.join(image_record(item, 'art-piece') for item in game.get('art', [])) + '</div>'
    values = {**g,
        'gallery_count': str(len(game.get('gallery', []))),
        'gallery_html': ''.join(image_record(item, 'gallery-shot') for item in game.get('gallery', [])),
        'art_html': art_html,
        'features_html': ''.join('<li>' + escape(f) + '</li>' for f in game['features']),
        'next_id': following['id'], 'next_name': escape(following['name']),
        'release_html': '<p class="release-note">Preparing for Google Play.<br>A store link will be added when available.</p>'}
    if game.get('storeUrl'):
        if not game['storeUrl'].startswith('https://play.google.com/store/apps/details?id='):
            raise ValueError('Use a verified official Google Play URL')
        values['release_html'] = f'<a class="pill-link" href="{g["storeUrl"]}">Get it on Google Play ↗</a>'
    page = re.sub(r'\{\{(\w+)\}\}', lambda m: values[m[1]], template)
    (ROOT / 'games' / (game['id'] + '.html')).write_text(page, encoding='utf-8')
    cards.append(render_home_card(game, g))
index = ROOT / 'index.html'
html = index.read_text(encoding='utf-8')
catalog = '<!-- CATALOG START -->\n' + '\n'.join(cards) + '\n        <!-- CATALOG END -->'
html, count = re.subn(r'<!-- CATALOG START -->.*?<!-- CATALOG END -->', lambda _: catalog, html, flags=re.S)
if count != 1:
    raise ValueError('Expected one catalog marker pair')
index.write_text(html, encoding='utf-8')
urls = ['', 'privacy.html', 'support.html'] + ['games/' + g['id'] + '.html' for g in games]
(ROOT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join('  <url><loc>https://edenming.github.io/' + u + '</loc></url>\n' for u in urls) + '</urlset>\n', encoding='utf-8')
print(f'Built {len(games)} game pages, catalog and sitemap.')
