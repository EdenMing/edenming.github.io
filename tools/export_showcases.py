"""Refresh optimized showcase assets and JSON from the developer's local projects.

Optional authoring tool (requires Pillow). Site build / deployment do not use it.
Only writes inside this website; never changes the game projects.
"""
from pathlib import Path
import json
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
WOOF = Path('E:/codexapps/WoofBox/woofbox-game')
CRATE = Path('E:/codexapps/CrateEscape')
OUT = ROOT / 'assets/games'
games = json.loads((ROOT / 'games.json').read_text(encoding='utf-8'))

def export(source, name, size):
    with Image.open(source) as original:
        image = original.convert('RGBA')
        image.thumbnail(size)
        image.save(OUT / (name + '.webp'), quality=87, method=6)
        return {'image': name, 'width': image.width, 'height': image.height}

names = [
    ('husky', 'Husky'), ('golden_retriever', 'Golden retriever'),
    ('border_collie', 'Border collie'), ('corgi', 'Corgi'),
    ('samoyed', 'Samoyed'), ('springer', 'Springer spaniel'),
    ('bulldog', 'Bulldog'), ('german_shepherd', 'German shepherd'),
    ('chihuahua', 'Chihuahua'), ('afghan_hound', 'Afghan hound'),
    ('pomeranian_cat_hat', 'Pomeranian'), ('wolfdog', 'Czech wolfdog'),
]
dogs = []
for dog_id, name in names:
    source = WOOF / 'assets/new_dogs' / dog_id / 'win_dog.png'
    if dog_id == 'husky':
        # Stock husky uses the default win-screen illustration, not a skin override.
        source = WOOF / 'assets/win_lose_screen_assets/win_dog.png'
    record = export(source, 'woof-win-' + dog_id.replace('_', '-'), (800, 900))
    dogs.append({**record, 'label': name, 'alt': name + ' victory illustration from Woof Box'})

games[0].update({
    'artMode': 'dogs', 'artTitle': 'Every dog has its day.',
    'artIntro': 'Meet the whole pack. All 12 dogs, in their victory-screen portraits. Swipe or use the arrows to find your favourite.',
    'art': dogs,
})

campaign = json.loads((CRATE / 'data/campaign_v2.json').read_text(encoding='utf-8'))
themes = []
seen = set()
for chapter in campaign['chapters']:
    theme_id = chapter['theme_id']
    if theme_id in seen:
        continue
    seen.add(theme_id)
    source = CRATE / 'assets/themes' / theme_id
    name = 'crate-theme-' + theme_id.replace('_', '-')
    background = export(source / 'background-v1.png', name + '-bg', (480, 800))
    crate = export(source / ('crate.png' if theme_id == 'normal' else 'crate-v2.png'), name, (512, 512))
    themes.append({**crate, 'background': background['image'],
        'label': chapter['name'], 'alt': chapter['name'] + ' themed crate artwork'})
games[1].update({
    'artMode': 'themes', 'artTitle': 'One puzzle. Different worlds.',
    'artIntro': 'Explore the 10 visual themes of Crate Escape, from Cozy Cargo to Moonlit Market.',
    'art': themes,
})
(ROOT / 'games.json').write_text(json.dumps(games, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
print(f'Exported {len(dogs)} victory portraits and {len(themes)} theme previews.')
