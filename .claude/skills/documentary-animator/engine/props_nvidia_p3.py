"""Close-up props for The Nvidia Files Part 3."""

from engine import kit, paper_trail
from engine.core import GOLD, NAVY


def executive_chair(canvas, x, y, s=1.0):
    """Front-facing swivel chair, with its floor contact centered at (x, y)."""
    canvas.save()
    canvas.translate(x, y)
    canvas.scale(s, s)

    kit.oval(canvas, -162, -17, 162, 8, '#121A28', 0)
    kit.rect(canvas, -17, -155, 17, -31, '#768093', 5, r=8)
    kit.rect(canvas, -9, -146, -2, -40, '#B3BBC6', 0, r=3)
    for wheel_x, wheel_y in ((-123, -12), (-82, -36), (82, -36), (123, -12), (0, -8)):
        kit.line(canvas, 0, -35, wheel_x, wheel_y - 4, 18)
        kit.line(canvas, 0, -35, wheel_x, wheel_y - 4, 10, '#768093')
        kit.circ(canvas, wheel_x, wheel_y, 8, '#262D38', 4)

    kit.rect(canvas, -117, -452, 117, -164, '#596376', 5, r=32)
    kit.rect(canvas, -106, -451, 106, -168, '#262D38', 4, r=25)
    for top, bottom, fill in ((-440, -355, '#414A58'), (-350, -267, '#333D4B'),
                              (-262, -183, '#293543')):
        kit.rect(canvas, -95, top, 95, bottom, fill, 3, r=16)
        kit.line(canvas, -77, top + 10, 58, top + 10, 2, '#697484')

    kit.poly(canvas, [(-104, -201), (104, -201), (126, -166), (-126, -166)],
             '#414A58', 4)
    kit.rect(canvas, -126, -167, 126, -137, '#263140', 5, r=12)
    for side in (-1, 1):
        kit.line(canvas, 111 * side, -150, 131 * side, -234, 15)
        kit.line(canvas, 111 * side, -150, 131 * side, -234, 8, '#8D98A7')
        kit.rect(canvas, min(83 * side, 145 * side), -249,
                 max(83 * side, 145 * side), -231, '#333D4B', 4, r=8)
    canvas.restore()


def _trade_document(canvas, title, field, value, detail_field, detail, focus):
    paper_trail.document_base(canvas)
    paper_trail.label(canvas, title, -163, -102, 37)
    paper_trail.label(canvas, field, -161, -44, 24)
    paper_trail.data_text(canvas, value, -161, -6, 24)
    canvas.drawLine(-161, 7, 157, 7, kit.ink(2, paper_trail.LINE))
    if focus > 0:
        highlight = kit.skia.RRect.MakeRectXY(kit.skia.Rect(-171, -75, 167, 16), 6, 6)
        canvas.drawRRect(highlight, kit.ink(5, GOLD, int(255 * min(focus, 1))))
    paper_trail.label(canvas, detail_field, -161, 47, 22)
    paper_trail.data_text(canvas, detail, -161, 77, 21)
    canvas.drawLine(-161, 93, 157, 93, kit.ink(2, paper_trail.LINE))
    paper_trail.label(canvas, 'ILLUSTRATIVE RECORD', 0, 129, 22, NAVY, align='center')


def trade_documents(canvas, x, y, s=1.0, buyer_focus=0.0, destination_focus=0.0):
    """Matched example records centered at (x, y), with independent 0–1 highlight amounts."""
    canvas.save()
    canvas.translate(x, y)
    canvas.scale(s, s)
    canvas.save()
    canvas.translate(-228, 0)
    _trade_document(canvas, 'PURCHASE ORDER', 'BUYER', 'Purchasing company',
                    'ITEM', 'Computing equipment', buyer_focus)
    canvas.restore()
    canvas.save()
    canvas.translate(228, 0)
    _trade_document(canvas, 'SHIPPING RECORD', 'DESTINATION', 'Receiving site',
                    'SHIPMENT', 'Computing equipment', destination_focus)
    canvas.restore()
    canvas.restore()


def witness_microphone(canvas, x, y, s=1.0):
    """Tabletop gooseneck microphone, with its base centered at tabletop point (x, y)."""
    canvas.save()
    canvas.translate(x, y)
    canvas.scale(s, s)

    kit.oval(canvas, -93, -9, 93, 14, '#141C2A', 0)
    kit.rect(canvas, -82, -23, 82, 0, '#272F3C', 4, r=8)
    kit.oval(canvas, -82, -39, 82, -12, '#414C5D', 4)
    kit.line(canvas, -63, -15, 64, -15, 2, '#68778B')
    kit.circ(canvas, 55, -24, 4, GOLD, 0)
    kit.rect(canvas, -10, -48, 10, -27, '#657286', 3, r=4)

    neck = kit.skia.Path()
    neck.moveTo(0, -45)
    neck.cubicTo(4, -92, 12, -128, -22, -145)
    neck.cubicTo(-38, -154, -56, -151, -73, -151)
    canvas.drawPath(neck, kit.ink(13))
    canvas.drawPath(neck, kit.ink(7, '#69778A'))
    kit.rect(canvas, -122, -164, -67, -139, '#252D39', 4, r=11)
    for grille_x in (-113, -106, -99, -92):
        kit.line(canvas, grille_x, -156, grille_x, -146, 2, '#647084')
    canvas.restore()
