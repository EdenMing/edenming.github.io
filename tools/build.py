"""Regenerate catalog cards and game pages. Python 3, no dependencies."""
from pathlib import Path
import json
import re
from html import escape

ROOT = Path(__file__).resolve().parents[1]
games = json.loads((ROOT / 'games.json').read_text(encoding='utf-8'))
template = (ROOT / 'tools/game-template.html').read_text(encoding='utf-8')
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
    cards.append(f'''<a class="game-card {g['tone']}" href="games/{g['id']}.html"><div class="card-art"><span class="card-number">{g['number']} / EDM GAMES</span><img class="card-logo" src="assets/games/{g['logo']}.webp" alt="{g['name']}" loading="lazy"><img class="card-prop" src="assets/games/{g['prop']}.webp" alt="" loading="lazy"><span class="card-open" aria-hidden="true">↗</span></div><div class="card-caption"><div><h3>{g['name']}</h3><p>{g['description']}</p></div><span class="card-genre">PUZZLE / ANDROID</span></div></a>''')
index = ROOT / 'index.html'
html = index.read_text(encoding='utf-8')
html, count = re.subn(r'<!-- CATALOG START -->.*?<!-- CATALOG END -->', '<!-- CATALOG START -->\n' + '\n'.join(cards) + '\n<!-- CATALOG END -->', html, flags=re.S)
if count != 1:
    raise ValueError('Expected one catalog marker pair')
index.write_text(html, encoding='utf-8')
urls = ['', 'privacy.html', 'support.html'] + ['games/' + g['id'] + '.html' for g in games]
(ROOT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join('  <url><loc>https://edenming.github.io/' + u + '</loc></url>\n' for u in urls) + '</urlset>\n', encoding='utf-8')
print(f'Built {len(games)} game pages, catalog and sitemap.')
