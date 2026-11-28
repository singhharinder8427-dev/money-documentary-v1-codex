"""Build a local before-and-after gallery and two layered scene proofs."""

from html import escape
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
import skia

ROOT = Path(__file__).resolve().parent
REVIEW = ROOT / 'review'
W, H = 1280, 720
ASSETS = json.loads((ROOT / 'assets.json').read_text(encoding='utf-8'))
BY_KEY = {asset['key']: asset for asset in ASSETS}
GROUPS = ('characters', 'backgrounds', 'props')
VIEWS = (('reference', 'Original'), ('painted', 'Painted'))

PROOFS = (
    ('executive-office', 'Nvidia executive office', 'nvidia_office', (
        ('nvidia-sign', .78, .27, .061),
        ('executive-chair', .57, .94, .46),
        ('jensen', .40, .94, .55),
    )),
    ('witness-table', 'Closing witness table', 'commerce_room', (
        ('executive-chair', .54, .92, .44),
        ('witness-desk', .50, .97, .22),
        ('witness-microphone', .55, .757, .13),
    )),
)


def validate():
    for asset in ASSETS:
        for side, _ in VIEWS:
            with Image.open(ROOT / asset[side]) as image:
                image.load()
                if image.format != 'PNG':
                    raise ValueError(f'Expected a PNG for {asset[side]}')
                if asset['group'] == 'backgrounds':
                    if abs(image.width / image.height - 16 / 9) > .012:
                        raise ValueError(f'Background framing differs from 16:9 in {asset[side]}')
                else:
                    alpha = image.getchannel('A')
                    if alpha.getextrema()[0] != 0 or alpha.getextrema()[1] < 250:
                        raise ValueError(f'Invalid alpha cutout in {asset[side]}')


def place_cutout(canvas, path, center_x, floor_y, height):
    with Image.open(path) as layer:
        alpha = layer.getchannel('A')
        left, top, right, bottom = alpha.point(lambda value: 255 if value > 48 else 0).getbbox()
        scale = H * height / (bottom - top)
        x = W * center_x - (left + right) * scale / 2
        y = H * floor_y - bottom * scale
        box = skia.Rect.MakeXYWH(x, y, layer.width * scale, layer.height * scale)
    canvas.drawImageRect(skia.Image.open(str(path)), box, skia.SamplingOptions(skia.FilterMode.kLinear))


def build_proofs():
    for slug, _, background, layers in PROOFS:
        for side, _ in VIEWS:
            surface = skia.Surface(W, H)
            canvas = surface.getCanvas()
            plate = skia.Image.open(str(ROOT / BY_KEY[background][side]))
            canvas.drawImageRect(plate, skia.Rect.MakeWH(W, H), skia.SamplingOptions(skia.FilterMode.kLinear))
            for key, x, floor, height in layers:
                place_cutout(canvas, ROOT / BY_KEY[key][side], x, floor, height)
            surface.makeImageSnapshot().save(str(REVIEW / f'{slug}-{side}.jpg'), skia.kJPEG, quality=94)


def build_sheets():
    font_dir = Path('C:/Windows/Fonts')
    font = ImageFont.truetype(str(font_dir / 'segoeui.ttf'), 18) if font_dir.is_dir() else ImageFont.load_default(18)
    bold = ImageFont.truetype(str(font_dir / 'segoeuib.ttf'), 19) if font_dir.is_dir() else font
    for group in GROUPS:
        assets = [asset for asset in ASSETS if asset['group'] == group]
        columns = 3
        cell_width, cell_height = 470, 223
        rows = (len(assets) + columns - 1) // columns
        sheet = Image.new('RGB', (columns * cell_width, rows * cell_height), '#0D162A')
        draw = ImageDraw.Draw(sheet)
        for index, asset in enumerate(assets):
            x = index % columns * cell_width
            y = index // columns * cell_height
            draw.text((x + 12, y + 10), asset['label'], font=bold, fill='#F7EDD9')
            for column, (side, label) in enumerate(VIEWS):
                cell_x = x + 8 + column * 231
                draw.rounded_rectangle((cell_x, y + 41, cell_x + 221, y + 193), radius=7, fill='#182741')
                with Image.open(ROOT / asset[side]) as original:
                    image = original.convert('RGBA')
                    if group != 'backgrounds':
                        image = image.crop(image.getchannel('A').getbbox())
                    image.thumbnail((210, 141), Image.Resampling.LANCZOS)
                    sheet.paste(image, (cell_x + (221 - image.width) // 2, y + 41 + (152 - image.height) // 2), image)
                draw.text((cell_x + 6, y + 197), label, font=font, fill='#A9BDD7' if side == 'reference' else '#F4BB60')
        sheet.save(REVIEW / f'{group}-comparison.jpg', quality=92)


def image_pair(sources, label):
    figures = []
    for path, caption in zip(sources, ('Original', 'Painted')):
        path = escape(path, quote=True)
        figures.append(f'<figure><a href="{path}"><img src="{path}" loading="lazy" alt="{escape(label)} · {caption}"></a>'
                       f'<figcaption>{caption}</figcaption></figure>')
    return '<div class="pair">' + ''.join(figures) + '</div>'


def build_gallery():
    nav = ['<a href="#scenes">Scene previews</a>']
    sections = ['<section id="scenes"><h2>Scene previews</h2><div class="grid scenes">']
    for slug, title, _, _ in PROOFS:
        sources = [f'review/{slug}-{side}.jpg' for side, _ in VIEWS]
        sections.append(f'<article><h3>{escape(title)}</h3>{image_pair(sources, title)}</article>')
    sections.append('</div></section>')
    for group in GROUPS:
        assets = [asset for asset in ASSETS if asset['group'] == group]
        title = f'{group.title()} ({len(assets)})'
        nav.append(f'<a href="#{group}">{title}</a>')
        sections.append(f'<section id="{group}"><h2>{title}</h2><a href="review/{group}-comparison.jpg">Open comparison sheet</a><div class="grid">')
        for asset in assets:
            label = asset['label']
            sources = [asset[side] for side, _ in VIEWS]
            sections.append(f'<article><h3>{escape(label)}</h3>{image_pair(sources, label)}'
                            f'<p class="source">{escape(asset["source"])}</p></article>')
        sections.append('</div></section>')

    page = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Part 3 painted-style experiment</title>
<style>
:root{color-scheme:dark;font:16px/1.5 'Segoe UI',sans-serif;background:#0b1322;color:#eff1f6}
body{max-width:1260px;margin:0 auto;padding:32px clamp(14px,4vw,48px) 70px}
h1,h2,h3,p,figure{margin:0} h1{font-size:clamp(30px,5vw,48px);line-height:1.08;color:#fbefd6}
header p{margin-top:12px;color:#bfd0e5} nav{display:flex;flex-wrap:wrap;gap:12px 22px;margin-top:16px}
a{color:#ffc979;text-underline-offset:4px} section{margin-top:44px} h2{margin-bottom:12px;color:#fbefd6}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:14px;margin-top:12px}
.scenes{grid-template-columns:repeat(auto-fit,minmax(min(100%,500px),1fr))}
article{padding:13px;border:1px solid #30415a;border-radius:10px;background:#142035;min-width:0}
h3{font-size:17px;margin-bottom:9px} .pair{display:grid;grid-template-columns:1fr 1fr;gap:8px}
figure{min-width:0} img{display:block;width:100%;height:158px;object-fit:contain;background:#1d2c44;border-radius:5px}
#backgrounds img,.scenes img{aspect-ratio:16 / 9;height:auto;object-fit:cover}
figcaption,.source{color:#adbed5;font-size:13px;margin-top:5px;overflow-wrap:anywhere}
figure:nth-child(2) figcaption{color:#ffc979} footer{margin-top:28px;display:flex;gap:18px;flex-wrap:wrap}
</style>
</head>
<body>
<header><h1>Part 3 painted-style experiment</h1>
<p>47 still assets inspired by the approved painted SAME DAY thumbnail. Select any image to open its full-size file.</p>
<nav aria-label="Gallery sections">{nav}</nav></header>
<main>{sections}</main>
<footer><a href="assets.json">Asset inventory</a><a href="prompts.json">Generation prompts</a></footer>
</body>
</html>
'''
    # Substitute placeholders without interpreting the CSS braces.
    (ROOT / 'review.html').write_text(page.replace('{nav}', ''.join(nav)).replace('{sections}', ''.join(sections)),
                                     encoding='utf-8')


def main():
    REVIEW.mkdir(exist_ok=True)
    validate()
    build_proofs()
    build_sheets()
    build_gallery()
    print(f'Verified {len(ASSETS)} pairs and built the review gallery and {len(PROOFS)} scene proofs.')


if __name__ == '__main__':
    main()
