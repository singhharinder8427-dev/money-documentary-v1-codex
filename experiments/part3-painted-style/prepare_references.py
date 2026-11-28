"""Export isolated references from the shipped Part 3 inventory for the painted study."""

import json
from pathlib import Path
import runpy
import sys

import skia

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PART = ROOT / 'videos' / 'nvidia-files-part3'
sys.path.insert(0, str(ROOT / '.claude' / 'skills' / 'documentary-animator'))

from engine import ambience, kit, props, props_dc, props_nvidia_p3, widgets
from engine.cast import CAST, NAMES
from engine.core import F_LABEL, NAVY, WHITE
from engine.sets import get_set

SCENE_LABELS = {
    'office': 'Nvidia executive office', 'mega': 'Megaspeed office', 'news': 'Newsroom',
    'hq': 'Nvidia headquarters entrance', 'servers': 'Data-center aisle',
    'singapore': 'Singapore shophouse street', 'commerce': 'U.S. Commerce building',
    'whitehouse': 'White House at night', 'washington': 'Washington hearing-room background',
    'market': 'Nasdaq MarketSite exterior', 'markets': 'Nasdaq studio', 'desk': 'Evidence desk',
}

ROLE_LABELS = {
    'intel': 'Compliance officer', 'investor': 'The colleague', 'manager': 'The editor',
    'worker': 'Employee in crowd', 'director2': 'Director in crowd', 'agent': 'Staff member in crowd',
    'trader2': 'Second trader', 'reporter2': 'The reporter',
}


def save_reference(group, slug, label, source, draw, size, note=''):
    reference = Path('reference') / group / f'{slug}.png'
    target = Path('painted') / group / f'{slug}.png'
    (HERE / reference).parent.mkdir(parents=True, exist_ok=True)
    (HERE / target).parent.mkdir(parents=True, exist_ok=True)
    surface = skia.Surface(*size)
    canvas = surface.getCanvas()
    canvas.clear(skia.ColorTRANSPARENT)
    draw(canvas)
    surface.makeImageSnapshot().save(str(HERE / reference), skia.kPNG)
    return {
        'group': group, 'key': slug, 'label': label, 'source': source, 'note': note,
        'reference': reference.as_posix(), 'painted': target.as_posix(),
    }


def cast_view(canvas, key):
    kit.draw_char(canvas, 420, 928, 1.46, CAST[key], face=.23, light=-1, rim='#A2B9DF',
                  eyes='dot', mouth='smile' if key == 'jensen' else 'flat', arms=('down', 'down'))


def set_view(canvas, key):
    get_set(key).draw(canvas)
    if key == 'night/nasdaq_tower':
        # Part 3 covers the original reusable set's unrelated billboard with this screen.
        kit.rect(canvas, 686, 214, 1244, 622, '#141C47', 5, r=28)
        widgets.text(canvas, 'MARKET CLOSE', 965, 329, 66, WHITE, F_LABEL, 'center')
        props.nvidia_logo(canvas, 965, 424, 1.17, word=True)


def trade_record(canvas, title, field, value, detail_field, detail):
    canvas.translate(520, 374)
    canvas.scale(2.23, 2.23)
    props_nvidia_p3._trade_document(canvas, title, field, value, detail_field, detail, 1.0)


def chair(canvas):
    props_nvidia_p3.executive_chair(canvas, 520, 671, 1.28)


def witness_mic(canvas):
    props_nvidia_p3.witness_microphone(canvas, 558, 610, 3.35)


def interviewer_phone(canvas):
    canvas.translate(520, 360)
    canvas.scale(5.5, 5.5)
    canvas.rotate(-12)
    kit.rect(canvas, -15, -46, 15, 40, '#1B1D26', 3, r=7)
    kit.rect(canvas, -10, -38, 10, 30, '#2B4A7A', 0, r=2)


def table(canvas, front, top, width):
    left = (1040 - width) / 2
    kit.rect(canvas, left, 330, left + width, 626, front, 7, r=18)
    kit.rect(canvas, left - 13, 302, left + width + 13, 359, top, 5, r=12)


def street_car(canvas):
    canvas.translate(39, 87)
    canvas.scale(.48, .65)
    centered_time = 8 * (.5 - ambience._r(0))
    ambience.cars(canvas, centered_time, 670, n=1, s=2.3)


def street_pedestrian(canvas):
    ambience.silhouettes(canvas, 1.25, 620, x0=480, x1=776, n=1, s=2.75, v='#61789C', a=255)


PROPS = (
    ('executive-chair', 'Executive swivel chair', 'props_nvidia_p3.executive_chair', chair,
     'Preserve the blue-charcoal padded swivel chair, casters and perspective.'),
    ('witness-microphone', 'Witness microphone', 'props_nvidia_p3.witness_microphone', witness_mic,
     'Keep the grille, gooseneck and grounded tabletop base.'),
    ('purchase-order', 'Illustrative purchase order', 'props_nvidia_p3.trade_documents / buyer',
     lambda c: trade_record(c, 'PURCHASE ORDER', 'BUYER', 'Purchasing company', 'ITEM', 'Computing equipment'),
     'Keep the title PURCHASE ORDER and highlighted BUYER field readable. Keep the ILLUSTRATIVE RECORD label.'),
    ('shipping-record', 'Illustrative shipping record', 'props_nvidia_p3.trade_documents / destination',
     lambda c: trade_record(c, 'SHIPPING RECORD', 'DESTINATION', 'Receiving site', 'SHIPMENT', 'Computing equipment'),
     'Keep the title SHIPPING RECORD and highlighted DESTINATION field readable. Keep the ILLUSTRATIVE RECORD label.'),
    ('investigation-folder', 'Investigation folder', 'props_dc.memo_folder',
     lambda c: props_dc.memo_folder(c, 515, 410, 1.65, rot=-6, open_k=.74, label_text='INVESTIGATION'),
     'Show cream pages inside the opening manila folder. The tab reads INVESTIGATION.'),
    ('entity-list-notice', 'Entity List document template', 'widgets.document / Part 3 Entity List',
     lambda c: widgets.document(c, 520, 370, 'ENTITY LIST', ('Megaspeed International', 'Effective November 23, 2026'),
                                1.0, w=880, h=485, rot=-2),
     'Preserve ENTITY LIST, Megaspeed International, and Effective November 23, 2026. This represents the shared filing template.'),
    ('nvidia-chip', 'Nvidia AI chip', 'props.chip',
     lambda c: props.chip(c, 520, 364, 2.87, accent=props.BRAND['nvidia']),
     'Use the painted chip reference for navy ceramic casing, Nvidia-green die and metallic contacts.'),
    ('nvidia-sign', 'Nvidia sign', 'props.nvidia_logo',
     lambda c: props.nvidia_logo(c, 270, 361, 1.74, word=True),
     'Retain the source eye mark and exact word NVIDIA.'),
    ('megaspeed-sign', 'Megaspeed office wordmark', 'Part 3 office overlay',
     lambda c: widgets.text(c, 'MEGASPEED', 520, 410, 134, WHITE, align='center', stroke=10),
     'Use the exact text MEGASPEED on a readable sign with the source letter proportions.'),
    ('interview-phone', 'Interview phone', 'kit.draw_char / phone pose', interviewer_phone,
     'Paint the simple dark smartphone with its blue screen. Show the phone without a hand.'),
    ('server-crate', 'Sealed server crate', 'props.crate / data-center dressing',
     lambda c: props.crate(c, 520, 455, 1.96, label_text='SERVERS'),
     'Retain the sealed case, folded edges, cross-tape and exact SERVERS stencil.'),
    ('server-rack', 'Server rack', 'props.server_rack / data-center dressing',
     lambda c: props.server_rack(c, 520, 630, 1.64, lit=.9),
     'Retain the vertical data-center rack and small gold status lights.'),
    ('executive-desk', 'Executive desk', 'Part 3 make_hero / occupied chair',
     lambda c: table(c, '#493B38', '#6B5547', 755),
     'Preserve the dark walnut panel and broad wooden top at the original front-facing angle.'),
    ('witness-desk', 'Senate witness table', 'Part 3 make_hero / witness',
     lambda c: table(c, '#43362E', '#685045', 920),
     'Keep a broad witness-table surface where a separate gooseneck microphone can sit.'),
    ('earnings-lectern', 'Earnings-call lectern', 'Part 3 make_scene / microphone shot',
     lambda c: table(c, '#332D32', '#5E4840', 620),
     'Keep the original compact lectern with a clean tabletop for the separate microphone.'),
    ('passing-car', 'Background street car', 'ambience.cars', street_car,
     'Isolate the source side-view navy car, two grounded wheels and a warm headlight.'),
    ('street-pedestrian', 'Background walking silhouette', 'ambience.silhouettes', street_pedestrian,
     'Paint the same distant walking silhouette. Keep it simple, with a restrained cool rim light.'),
)


def main():
    shot_module = runpy.run_path(str(PART / 'shots.py'))
    cast = {item['cast'] for items in shot_module['PLAN'].values() for item in items if 'cast' in item}
    cast.update(('worker', 'analyst', 'director2', 'agent'))
    assets = []
    for key in sorted(cast):
        title = ROLE_LABELS.get(key, NAMES.get(key, key).title())
        assets.append(save_reference('characters', key, title, f'CAST[{key!r}]',
                                     lambda canvas: cast_view(canvas, key), (840, 1000)))
    for location, key in shot_module['SETS'].items():
        assets.append(save_reference('backgrounds', key.split('/')[-1], SCENE_LABELS[location], key,
                                     lambda canvas: set_view(canvas, key), (1920, 1080)))
    assets.append(save_reference('backgrounds', 'framed-graphics-stage', 'Framed graphics stage',
                                 'widgets.framed_bg / Part 3 plain shots', widgets.framed_bg, (1920, 1080)))
    for key, label, source, draw, note in PROPS:
        assets.append(save_reference('props', key, label, source, draw, (1040, 744), note))

    (HERE / 'assets.json').write_text(json.dumps(assets, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'{len(cast)} characters, {len(shot_module["SETS"]) + 1} backgrounds, {len(PROPS)} props')


if __name__ == '__main__':
    main()
