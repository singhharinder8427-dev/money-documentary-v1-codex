"""Shared drawing and export helpers for Dirty Dollar thumbnails."""

from pathlib import Path

from PIL import Image
import skia

from engine import kit
from engine.core import F_TITLE, H, W
from engine.sets import get_set


def backdrop(canvas, name, *, zoom=1.0, focus=(W / 2, H / 2), darkness=125):
    """Use the video's set as subdued context for the foreground action."""
    canvas.clear(kit.hx('#0B1427'))
    canvas.save()
    canvas.translate(W / 2, H / 2)
    canvas.scale(zoom, zoom)
    canvas.translate(-focus[0], -focus[1])
    canvas.drawImage(get_set(name).base, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear))
    canvas.restore()
    canvas.drawColor(kit.hx('#0B1326', darkness), skia.BlendMode.kSrcOver)
    kit.vignette(canvas, .87, .31)


def soft_light(canvas, x, y, radius, color, opacity):
    shader = kit.radial(x, y, radius, [kit.hx(color, opacity), kit.hx(color, 0)])
    canvas.drawPaint(kit.sp(shader, blend=skia.BlendMode.kScreen))


def headline(canvas, words, x, baseline, *, size, width, align='left'):
    """Set one line of headline type and fit its allotted space."""
    font = skia.Font(F_TITLE, size)
    measured = sum(font.measureText(word) for word, _ in words)
    font.setSize(size * min(1, width / measured))
    advances = [font.measureText(word) for word, _ in words]
    offset = {'left': 0, 'center': sum(advances) / 2, 'right': sum(advances)}[align]
    cursor = x - offset
    for (word, color), advance in zip(words, advances):
        canvas.drawString(word, cursor + 7, baseline + 10, font, kit.fp('#000000', 185, blur=8))
        canvas.drawString(word, cursor, baseline, font, kit.ink(16, '#0B1427'))
        canvas.drawString(word, cursor, baseline, font, kit.fp(color))
        cursor += advance


def export(surface, stem):
    """Write an upload JPEG and a full-resolution master from one drawing."""
    stem = Path(stem)
    master = stem.with_suffix('.png')
    upload = stem.with_suffix('.jpg')
    surface.makeImageSnapshot().save(str(master), skia.kPNG)
    with Image.open(master) as image:
        image.convert('RGB').resize((1280, 720), Image.Resampling.LANCZOS).save(upload, quality=94, subsampling=0)
    return upload
