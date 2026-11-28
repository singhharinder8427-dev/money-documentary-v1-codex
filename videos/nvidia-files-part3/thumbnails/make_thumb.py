"""Generate the three story-led thumbnails for The Nvidia Files, Part 3."""

from pathlib import Path
import sys

from PIL import Image
import skia

HERE = Path(__file__).resolve().parent
SKILLS = HERE.parents[2] / '.claude' / 'skills'
sys.path[:0] = [str(SKILLS / 'documentary-animator'), str(SKILLS / 'thumbnail-prompt')]

from engine import kit, paper_trail, props, props_nvidia_p3, widgets
from engine.cast import CAST
from engine.core import F_LABEL, GOLD, H, ORANGE, W, WHITE
from thumbnail_art import backdrop, export, headline, soft_light


def entity_notice(canvas, x, y, scale, rotation):
    """Illustrated Entity List notice with one readable subject and outcome."""
    canvas.save()
    canvas.translate(x, y)
    canvas.rotate(rotation)
    canvas.scale(scale, scale)
    paper_trail.document_base(canvas)
    widgets.text(canvas, 'U.S. ENTITY LIST', -163, -105, 34, '#253953')
    widgets.text(canvas, 'MEGASPEED', 0, -9, 70, '#14213D', align='center')

    for y, end in ((91, 154), (103, 108)):
        kit.line(canvas, -157, y, end, y, 2, '#B3A58E')

    canvas.save()
    canvas.translate(0, 52)
    canvas.rotate(-7)
    stamp_ink = '#A7351E'
    kit.rect(canvas, -169, -33, 169, 35, '#F8DEC3', 5, r=6, v=stamp_ink)
    widgets.text(canvas, 'BLACKLISTED', 0, 19, 61, stamp_ink, align='center')
    canvas.restore()
    canvas.restore()


def same_day(canvas):
    backdrop(canvas, 'night/nvidia_office', zoom=1.04, darkness=146)
    soft_light(canvas, 470, 535, 550, '#C5A072', 100)
    soft_light(canvas, 1485, 752, 510, '#E57C43', 105)
    props.nvidia_logo(canvas, 145, 127, .83)

    # The chair back is close enough for the existing front hand pose to grip it.
    props_nvidia_p3.executive_chair(canvas, 1111, 1453, 2.18)
    soft_light(canvas, 983, 626, 290, '#B3D3FA', 106)
    for y, tip in ((654, 810), (693, 774), (732, 809)):
        kit.poly(canvas, [(tip, y + 20), (tip + 68, y), (tip + 75, y + 9)], '#D4AA6E', 0)
    kit.draw_char(
        canvas, 440, 1635, 2.46, CAST['jensen'], face=.76, pupil=.78,
        eyes='wide', mouth='mid', brow=.41, brow_tilt=-.24, tilt=9,
        arms=('hip', 'present'), light=1, rim='#FFD191',
    )

    entity_notice(canvas, 1485, 692, 1.80, -9)
    for start, end in (((1127, 478), (1090, 419)), ((1718, 401), (1752, 353)), ((1813, 567), (1864, 539))):
        kit.line(canvas, *start, *end, 10, '#FFBD75')
    headline(canvas, [('SAME ', WHITE), ('DAY', GOLD)], 1805, 225, size=181, width=1000, align='right')


def cut_off(canvas):
    backdrop(canvas, 'night/datacenter', zoom=1.20, darkness=141)
    soft_light(canvas, 1320, 480, 700, '#8DAEDB', 116)

    # A severed circuit turns the supply cutoff into a visible action.
    kit.line(canvas, 734, 624, 989, 522, 36, '#12213D')
    kit.line(canvas, 734, 624, 989, 522, 15, '#C69043')
    kit.line(canvas, 1510, 370, 1852, 224, 36, '#17233A')
    kit.line(canvas, 1510, 370, 1852, 224, 15, '#CC9B58')
    props.chip(canvas, 1347, 423, 3.37, rot=-15, glow=.7, accent=props.BRAND['nvidia'])
    kit.poly(canvas, [(998, 432), (1107, 347), (1062, 451), (1126, 462), (1003, 570), (1039, 468)], '#FFA247', 9, '#53271E')

    entity_notice(canvas, 1356, 784, 1.45, -7)
    headline(canvas, [('CUT', WHITE)], 140, 425, size=300, width=630)
    headline(canvas, [('OFF', ORANGE)], 140, 665, size=300, width=630)


def market_jump(canvas):
    backdrop(canvas, 'night/nasdaq_studio', zoom=1.10, darkness=184)
    soft_light(canvas, 1424, 556, 740, '#4578AB', 155)

    # Two endpoints illustrate the close-to-close move shown in the film.
    for y in (543, 655, 767, 879):
        kit.line(canvas, 133, y, 1122, y, 3, '#426180', 130)
    start, end = (175, 880), (1039, 680)
    kit.line(canvas, *start, *end, 29, '#1B2637')
    kit.line(canvas, *start, *end, 15, GOLD)
    kit.circ(canvas, *start, 17, GOLD, 0)
    kit.circ(canvas, *end, 28, '#FFD985', 6, '#4E3626')
    soft_light(canvas, *end, 200, '#FFC569', 94)

    kit.draw_char(
        canvas, 1472, 1707, 2.76, CAST['jensen'], face=-.80, pupil=-.8,
        eyes='wide', mouth='open', brow=.81, brow_tilt=-.30, tilt=-11,
        arms=('gesture', 'hip'), light=-1, rim='#FFC878',
    )
    props.nvidia_logo(canvas, 182, 151, 1.04)
    headline(canvas, [('+31.5%', WHITE)], 124, 462, size=261, width=1000)
    widgets.text(canvas, 'AT THE CLOSE', 137, 968, 69, '#F0BC64', F_LABEL)


def main():
    destination = HERE / 'story-first'
    destination.mkdir(exist_ok=True)
    variants = (
        ('part3-v2-a-same-day', same_day),
        ('part3-v2-b-cut-off', cut_off),
        ('part3-v2-c-market-jump', market_jump),
    )
    preview = Image.new('RGB', (580, 123), '#26354A')
    for index, (name, draw) in enumerate(variants):
        surface = skia.Surface(W, H)
        draw(surface.getCanvas())
        upload = export(surface, destination / name)
        with Image.open(upload) as image:
            preview.paste(image.resize((180, 101), Image.Resampling.LANCZOS), (10 + index * 190, 11))
        print(upload)
    preview.save(destination / 'feed-preview.jpg', quality=95)


if __name__ == '__main__':
    main()
