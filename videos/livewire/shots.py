"""LiveWire's painted shot sequence for the Dirty Dollar documentary runner."""
import json
import math
from bisect import bisect_right
from collections import defaultdict
from functools import lru_cache
from pathlib import Path

import skia

from engine import widgets as wd
from engine.core import F_LABEL, F_TITLE, F_TYPE, GOLD, H, NAVY, ORANGE, PAPER, W, WHITE

VIDEO = Path(__file__).resolve().parent
REPO = VIDEO.parents[1]
PAINTED = REPO / "experiments/part3-painted-style/painted"
ASSETS = VIDEO / "assets"
DARK = "#0B1527"
MID = "#263959"
CREAM = "#FFF0D8"
SAMPLING = skia.SamplingOptions(skia.FilterMode.kLinear)
SPECS = json.loads((VIDEO / "shot_specs.json").read_text(encoding="utf-8"))
LINE_HOLDS = {"n057": 1.65}
ART = {
    entry["id"]: ASSETS / entry["path"]
    for entry in json.loads((ASSETS / "asset-manifest.json").read_text(encoding="utf-8"))
}
ART.update(D=PAINTED / "backgrounds/desk_clean.png",
           G=PAINTED / "backgrounds/framed-graphics-stage.png",
           C4=PAINTED / "characters/analyst.png",
           C5=PAINTED / "characters/clerk.png")
ROLES = {"C1": "The Customer", "C2": "The Dealer", "C3": "The Mechanic",
         "C4": "The Analyst", "C5": "The Clerk"}
ACTOR_CROPS = {"C4": (345, 124, 800, 1296), "C5": (320, 109, 813, 1278)}
ROLE_TAGS = {18: "C1", 25: "C2", 50: "C4", 51: "C5", 73: "C4", 74: "C5",
             100: "C1", 101: "C2", 104: "C5", 105: "C4", 113: "C3", 141: "C1"}
SPOKEN_BY = {"CUSTOMER": "C1", "DEALER": "C2", "ANALYST": "C4", "CLERK": "C5"}
SOURCE_LABELS = {"S1": "HARLEY-DAVIDSON · 2018", "S2": "REUTERS · OCTOBER 2019",
                 "S3": "LIVEWIRE INVESTOR PRESENTATION · DECEMBER 2021",
                 "S4": "LIVEWIRE FORM 10-K · FY2025", "S5": "HARLEY-DAVIDSON · JULY 2021",
                 "S6": "LIVEWIRE FORM 10-Q · Q3 2026", "S7": "HARLEY-DAVIDSON FORM 10-Q · Q3 2026",
                 "S8": "HARLEY-DAVIDSON FORM 10-K · FY2022",
                 "S9": "LIVEWIRE EARNINGS RELEASE · OCTOBER 2026", "S10": "LIVEWIRE · S4 HONCHO LAUNCH"}

# Documentary evidence is restaged in readable type. Titles and summaries are editable.
DOCUMENTS = {
    3: ("Management Forecast", ["Original merger presentation", "2025 projected motorcycle units", "LiveWire Group"], "S3"),
    13: ("Silicon Valley R&D", ["New technology facility", "Electric vehicle development", "September 2018"], "S1"),
    26: ("Early Dealer Reporting", ["Interviews with 40 U.S. dealers", "First LiveWire rollout", "October 2019"], "S2"),
    34: ("2019 Dealer Interviews", ["Initial retail reactions", "First shipments"], "S2"),
    45: ("LiveWire Investor Deck", ["Electric motorcycle business", "Merger proposal"], "S3"),
    46: ("Investment Presentation", ["LiveWire and Harley-Davidson", "December 2021"], "S3"),
    47: ("LiveWire", ["Electric motorcycle business", "Operating company"], "S8"),
    48: ("AEA-Bridges Impact Corp.", ["Listed merger partner", "Special purpose acquisition company"], "S8"),
    52: ("Business Combination", ["LiveWire / AEA-Bridges Impact Corp.", "September 26, 2022"], "S8"),
    53: ("Transaction Proceeds", ["Cash raised at closing", "Net of costs and redemptions"], "S8"),
    56: ("Closing Contributions", ["Harley-Davidson: about $180m net", "KYMCO: $100m", "Merger partner: about $14m net"], "S8"),
    59: ("Ownership at Closing", ["Harley-Davidson retained", "approximately 89.4% of LiveWire"], "S8"),
    63: ("LiveWire Closes Merger", ["September 2022", "Capital for the new company"], "S8"),
    66: ("2021 Investor Presentation", ["Planned motorcycle portfolio", "Management projection"], "S3"),
    68: ("Planned Model Range", ["Premium LiveWire ONE", "S2 middleweight / S3 lightweight"], "S3"),
    72: ("Projected Units", ["2025 management estimate", "53,341 units"], "S3"),
    75: ("The Original Forecast", ["2025 projected", "53,341 motorcycles"], "S3"),
    76: ("Forecast Date", ["December 2021 investor presentation", "Fiscal year 2025 estimate"], "S3"),
    79: ("Forecast and Actual", ["2025 management projection: 53,341", "2025 reported sales: 653"], "S3"),
    80: ("Harley Term Loan", ["Separate loan documents", "Original borrowing: December 2025"], "S6"),
    82: ("Original Draw", ["December 15, 2025", "Term loan from Harley-Davidson"], "S6"),
    83: ("Term Loan Tab", ["Original borrowing / maturity"], "S6"),
    88: ("Motorcycle Unit Sales", ["Full-year 2025: 653", "Jan–Sep 2026: 599"], "S6"),
    89: ("Harley’s Funding Position", ["October 29, 2026 disclosure", "Funding of LiveWire operations"], "S7"),
    90: ("Harley’s Funding Position", ["No plans for additional investment", "beyond the outstanding term loan."], "S7"),
    91: ("Owner and Lender", ["Harley-Davidson retained its stake", "and funded the term loan."], "S7"),
    92: ("Harley-Davidson", ["Controlling shareholder", "Term-loan lender"], "S7"),
    95: ("Two Different Measures", ["Motorcycle unit sales", "Operating cash flow"], "S6"),
    97: ("Shift in Product Mix", ["LiveWire cited the lower-priced", "S4 Honcho as a driver of growth."], "S6"),
    106: ("Electric Motorcycles", ["Q3 2026 segment statement", "Motorcycle revenue"], "S9"),
    117: ("Motorcycle Segment Loss", ["Q3 2025: $18.4 million", "Q3 2026: $17.0 million"], "S9"),
    120: ("Operating Statement", ["Revenue / operating result", "Quarter ended September 30, 2026"], "S6"),
    121: ("Statement of Cash Flows", ["Cash used in operating activities", "Nine months ended September 30"], "S6"),
    124: ("Operating Cash Flows", ["January through September 2026", "Nine-month reporting period"], "S6"),
    127: ("Cash and Equivalents", ["September 30, 2026 balance", "Separate from cash used in operations"], "S6"),
    128: ("Going-Concern Disclosure", ["Cash may fall short of planned needs", "over the following twelve months."], "S6"),
    129: ("Going-Concern Disclosure", ["Substantial doubt about the ability", "to continue as a going concern."], "S6"),
    130: ("Special Restructuring Committee", ["Formed October 22, 2026", "Review financing and strategic options"], "S9"),
    131: ("Strategic Alternatives", ["Sale or financing", "Restructuring or recapitalization"], "S9"),
    132: ("Financing Terms", ["Debt creates a repayment obligation.", "Equity adds owners."], None),
    133: ("Terms of Financing", ["Repayment / ownership", "Illustrative financing comparison"], None),
    135: ("Term-Loan Maturity", ["See maturity tab"], "S6"),
    136: ("Term-Loan Maturity", ["December 15, 2027"], "S6"),
    137: ("Possible Financing", ["Investor or other strategic option", "Illustrative only"], None),
    143: ("The 2025 Projection", ["53,341 motorcycles", "Original management projection"], "S3"),
}

# A story-card or counter plays once per flagged line. Each is assigned to the planned beat.
CARD_SHOTS = {10: "n007", 16: "n009", 52: "n034", 66: "n042", 85: "n054",
              86: "n055", 90: "n057", 92: "n058", 121: "n076", 129: "n081",
              141: "n087", 147: "n089"}
COUNTER_SHOTS = {4: "n003", 5: "n004", 23: "n014", 41: "n026", 54: "n035",
                 81: "n051", 107: "n068", 119: "n075", 125: "n079"}
PLACE_TAGS = {14: ("SILICON VALLEY", "2018 · illustrative"), 22: ("U.S. DEALERS", "2019"),
              40: ("LIVEWIRE ONE", "July 2021"), 49: ("NEW YORK STOCK EXCHANGE", "September 2022")}

def color(value, alpha=255):
    return skia.ColorSetA(int("FF" + value.lstrip("#"), 16), max(0, min(255, int(alpha))))


def paint(value, alpha=255):
    return skia.Paint(Color=color(value, alpha), AntiAlias=True)


def panel(canvas, x, y, w, h, fill=DARK, alpha=236, radius=20, outline=None):
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), radius, radius)
    canvas.drawRRect(rr, paint(fill, alpha))
    if outline:
        border = paint(outline)
        border.setStyle(skia.Paint.kStroke_Style)
        border.setStrokeWidth(3)
        canvas.drawRRect(rr, border)


def progress(t, duration):
    return min(1, max(0, t / max(duration, 1e-5)))


def ease(t):
    return t * t * (3 - 2 * t)


@lru_cache(maxsize=None)
def load_image(path):
    image = skia.Image.open(str(path))
    if image is None:
        raise FileNotFoundError(path)
    return image


def draw_image(canvas, path, x, y, w, h):
    image = load_image(path)
    canvas.drawImageRect(image, skia.Rect.MakeXYWH(x, y, w, h), SAMPLING)


def image_cover(canvas, path, x, y, w, h):
    image = load_image(path)
    scale = max(w / image.width(), h / image.height())
    iw, ih = image.width() * scale, image.height() * scale
    canvas.save()
    canvas.clipRect(skia.Rect.MakeXYWH(x, y, w, h))
    draw_image(canvas, path, x + (w - iw) / 2, y + (h - ih) / 2, iw, ih)
    canvas.restore()


def asset(canvas, key, x, y, w, h, *, bottom=False, silhouette=False):
    image = load_image(ART[key])
    crop = ACTOR_CROPS.get(key, (0, 0, image.width(), image.height()))
    source = skia.Rect(*crop)
    scale = min(w / source.width(), h / source.height())
    iw, ih = source.width() * scale, source.height() * scale
    left = x - iw / 2
    top = y - ih if bottom else y - ih / 2
    target = skia.Rect.MakeXYWH(left, top, iw, ih)
    layer = None
    if silhouette:
        layer = skia.Paint(ColorFilter=skia.ColorFilters.Blend(color(MID), skia.BlendMode.kSrcIn))
    canvas.drawImageRect(image, source, target, SAMPLING, layer)
    return left, top, iw, ih


def headline(canvas, text, n, y=255, size=78, color_=WHITE, width=1500, tf=F_TITLE):
    length = skia.Font(tf, size).measureText(text)
    if length > width:
        size *= width / length
    wd.text(canvas, text, n, y, size, color_, tf, "center")


def note(canvas, text, y=826, tint=CREAM):
    headline(canvas, text, W / 2, y, 36, tint, 1440, F_LABEL)


def place_plate(canvas, key, number, u):
    canvas.clear(color(DARK))
    if key is None:
        canvas.drawRect(skia.Rect.MakeWH(W, H), paint(DARK))
        return
    # Separately grade the plate and move foreground layers independently.
    scale = 1.015 + .035 * u
    pan = (((number * 17) % 9) - 4) * 8
    w, h = W * scale, H * scale
    x = max(W - w, min(0, (W - w) / 2 + pan * u))
    image_cover(canvas, ART[key], x, (H - h) / 2, w, h)
    dim = 72 if key == "G" else 30 if key == "D" else 12
    canvas.drawRect(skia.Rect.MakeWH(W, H), paint(DARK, dim))


def physical_shadow(canvas, x, y, w):
    canvas.drawOval(skia.Rect.MakeXYWH(x - w / 2, y - 11, w, 17), paint(DARK, 126))


def painted_actor(canvas, key, x, feet, height, line, tl, mouths, clock, move):
    # Reused painted figures have generous source margins, so their registered
    # crop is read from the PNG's alpha before any foreground animation.
    x += 8 * math.sin(move * math.pi)
    left, top, w, h = asset(canvas, key, x, feet, height, height, bottom=True)
    if not line or SPOKEN_BY.get(line["speaker"]) != key:
        return
    mouth = tl.mouth_at(mouths, line["id"], clock)
    if mouth in ("open", "mid"):
        pos = {"C1": (.50, .245), "C2": (.50, .248), "C4": (.51, .247), "C5": (.50, .245)}
        px, py = pos[key]
        height_px = max(2.0, h * (.012 if mouth == "open" else .006))
        canvas.drawOval(skia.Rect.MakeXYWH(left + w * px - h * .010, top + h * py,
                        h * .020, height_px), paint("#443026", 210))


def show_document(canvas, number, u):
    title, detail, source = DOCUMENTS[number]
    x = 885 if number % 2 else 1035
    if number in (3, 13, 26, 52, 89, 90, 128, 129, 136):
        x = W / 2
    if number == 97:
        x = 670
    width = 970 if number not in (97, 143) else 820
    slide = 45 * (1 - ease(u))
    y, height = (535, 520) if number in CARD_SHOTS else (485, 615)
    wd.document(canvas, x + slide, y, title, detail, 1, w=width,
                h=height, rot=(-2 if number % 2 else 2))
    if source:
        note(canvas, SOURCE_LABELS[source], y=860)
    if number == 52:
        wd.stamp(canvas, "DEAL CLOSED", 1220, 675, u - .20, size=65)


def vehicle_layout(canvas, ids, plate, number, u):
    multi = len(ids) > 1
    footprints = {"B1": 725, "B2": 718, "B3": 865, "B4": 768, "B5": 784,
                  "B6": 807, "D": 790, "G": 768}
    ground = footprints.get(plate, 765)
    if number in (1, 2, 6, 9, 10, 11, 36, 139, 142, 149):
        ground = 730
    if number == 100:
        ground = 630
    for i, key in enumerate(ids):
        if multi:
            x = W * (i + 1) / (len(ids) + 1)
            width = 555 if len(ids) == 3 else 680
        else:
            x = 670 if plate == "B1" else 960
            width = 720
        if number in (19, 22, 39, 40, 99):
            width = 890
        if number == 20:
            x, width = 1030, 1060
        if number == 97:
            x, width = 1370, 570
        if number == 100:
            x, width = 735, 560
        if key == "M3" and multi:
            width *= .71
        height = width * .67
        riding = number in (29, 30)
        if riding:
            x = 650 + (530 if number == 29 else 275) * ease(u)
            width, height = 810, 495
            canvas.save()
            canvas.translate(x - 48, ground - 375)
            canvas.rotate(22)
            panel(canvas, -85, -75, 154, 217, "#403C36", radius=38)
            seam = paint("#776751", 190)
            seam.setStrokeWidth(6)
            canvas.drawLine(-56, -48, -67, 80, seam)
            canvas.restore()
            arm = paint("#514B41")
            arm.setStrokeWidth(37)
            arm.setStrokeCap(skia.Paint.kRound_Cap)
            canvas.drawLine(x - 15, ground - 428, x + 96, ground - 390, arm)
            canvas.drawLine(x + 96, ground - 390, x + 111, ground - 408, arm)
            asset(canvas, "P06", x + 9, ground - 480, 145, 130)
        physical_shadow(canvas, x, ground, width * .84)
        asset(canvas, key, x, ground, width, height, bottom=True)
        if riding:
            # The near leg overlaps the side of the bike, with the boot on the peg.
            near_leg = skia.Path()
            near_leg.moveTo(x - 101, ground - 324)
            near_leg.quadTo(x - 54, ground - 299, x - 22, ground - 258)
            near_leg.quadTo(x - 55, ground - 210, x - 101, ground - 178)
            trousers = paint("#28313B")
            trousers.setStyle(skia.Paint.kStroke_Style)
            trousers.setStrokeWidth(61)
            trousers.setStrokeJoin(skia.Paint.kRound_Join)
            trousers.setStrokeCap(skia.Paint.kRound_Cap)
            canvas.drawPath(near_leg, trousers)
            seam = paint("#7B7567", 210)
            seam.setStyle(skia.Paint.kStroke_Style)
            seam.setStrokeWidth(8)
            seam.setStrokeCap(skia.Paint.kRound_Cap)
            canvas.save()
            canvas.translate(-13, -14)
            canvas.drawPath(near_leg, seam)
            canvas.restore()
            panel(canvas, x - 132, ground - 184, 88, 27, "#25251F", radius=12)
        if number in (19, 22, 39, 40, 60, 67, 96, 99):
            labels = {"M1": "2019 LIVEWIRE", "M2": "LIVEWIRE ONE", "M3": "S4 HONCHO TRAIL",
                      "M4": "2014 PROTOTYPE", "M5": "PLANNED MIDDLEWEIGHT", "M6": "PLANNED LIGHTWEIGHT"}
            headline(canvas, labels[key], x, min(ground + 65, 853), 31, CREAM, width, F_LABEL)


def handle_props(canvas, spec, plate, parts, u, acting):
    number = spec["id"]
    props = [key for key in parts if key.startswith("P") and key != "P09"]
    if number in (29, 30, 60):
        props = [key for key in props if key not in ("P06", "P03")]
    if number in DOCUMENTS or (number in COUNTER_SHOTS and plate != "B2"):
        props = [key for key in props if key not in ("P01", "P18")]
    if number in (43, 101):
        props = props * 2
    if not props:
        return
    for index, key in enumerate(props):
        x = 960 + 250 * (index - (len(props) - 1) / 2)
        if acting:
            x += 315 if number % 2 else -315
        if number in (1, 9, 10, 139, 140, 141):
            x = 1120 if index == 0 else 1450
        if number in (5, 23, 41, 98):
            x = 1470
        if plate == "B2":
            w, h = {"P01": (215, 174), "P02": (245, 130), "P03": (132, 124),
                    "P04": (257, 140), "P05": (205, 164), "P06": (210, 172)}[key]
            y = 634 - h / 2
            if key == "P04":
                x, y = 1330, 425
            if number == 141:
                y -= 55 * ease(u)
        elif key == "P01" and plate == "B1":
            y, w, h = 695, 405, 330
        elif key in ("P02", "P08") and plate == "B1":
            y, w, h = 793, 335, 153
        elif plate == "D":
            y, w, h = 675, 390, 265
        else:
            y, w, h = 710, 335, 260
        if number in (15, 16, 17, 21, 109, 114):
            y, w, h = 610, 650, 460
        x += 45 * (1 - ease(progress(u, .42)))
        if number in (31, 33, 78, 141):
            x += (index + 1) * 68 * ease(u)
        if number == 113 and key == "P13":
            x, y, w, h = 976, 809 - 30 * ease(u), 220, 170
        if number in (36, 37, 64) and key in ("P01", "P02"):
            x += (125 if index else -125) * ease(u)
        if key == "P01" and plate in ("B1", "B2"):
            # Register the holder to the showroom floor or counter surface.
            base = 880 if plate == "B1" else y + h / 2 + 12
            if number == 141:
                physical_shadow(canvas, x, 634, w * .55)
                asset(canvas, key, x, y, w, h)
                continue
            physical_shadow(canvas, x, base, w * .72)
            panel(canvas, x - 12, y + h * .31, 24, base - y - h * .31, "#4C382D", radius=4)
            panel(canvas, x - w * .27, base - 14, w * .54, 14, "#644A35", radius=4)
        elif plate == "B2" and key != "P04":
            physical_shadow(canvas, x, 634, w * .48)
        elif plate == "B1" and key in ("P02", "P08"):
            physical_shadow(canvas, x, y + h / 2, w * .55)
        elif key not in ("P04", "P13"):
            physical_shadow(canvas, x, min(y + h * .22, 848), w * .48)
        asset(canvas, key, x, y, w, h)
    if number == 43:
        note(canvas, "$29,799 → $21,999  ·  ORIGINAL US LAUNCH PRICES", y=846)
    if number == 98:
        headline(canvas, "$4,999", 960, 533, 110, GOLD)
        note(canvas, "S4 HONCHO TRAIL · LAUNCH MSRP")


@lru_cache(maxsize=1)
def contiguous_us():
    points = json.loads((ASSETS / "contiguous-us.json").read_text(encoding="utf-8"))
    path = skia.Path()
    for i, (lon, lat) in enumerate(points):
        x = 425 + (lon + 125) * 18
        y = 750 - (lat - 25) * 18
        (path.moveTo if i == 0 else path.lineTo)(x, y)
    path.close()
    return path


def chart(canvas, number, u):
    if number == 7:
        for j in range(82):
            x, y = 525 + (j % 14) * 63, 378 + (j // 14) * 57
            panel(canvas, x, y, 45, 37, GOLD if j == 0 else MID,
                  255 if j == 0 else 151, radius=5)
        headline(canvas, "ABOUT 82 PROJECTED FOR ONE SOLD", W/2, 279, 58)
        note(canvas, "2025 forecast-to-actual ratio")
    elif number == 27:
        headline(canvas, "U.S. DEALER INTERVIEWS", W/2, 232, 58)
        canvas.drawPath(contiguous_us(), paint(MID))
        for idx, x in enumerate((568, 840, 1198)):
            canvas.drawCircle(x, (553, 473, 455)[idx], 10 + 3 * math.sin(u * math.pi), paint(GOLD))
        note(canvas, "Reuters interviewed 40 dealers · region markers are illustrative")
    elif number == 49:
        for x, label in ((590, "LIVEWIRE BUSINESS"), (1310, "LISTED PARTNER")):
            panel(canvas, x - 235, 385, 470, 165, NAVY, outline=GOLD)
            headline(canvas, label, x, 487, 45, WHITE, 410, F_LABEL)
        wd.arrow(canvas, 840, 470, 1060, 470, u, wdt=22)
        note(canvas, "The two companies merge  ·  NYSE: LVWR")
    elif number == 55:
        headline(canvas, "NET PROCEEDS AT CLOSING", W/2, 231, 56)
        labels = [("HARLEY-DAVIDSON", "ABOUT $180M NET"),
                  ("KYMCO", "$100M"), ("LISTED PARTNER", "ABOUT $14M NET")]
        for i, (name, amount) in enumerate(labels):
            x = 365 + i * 600
            panel(canvas, x-235, 381, 470, 225, NAVY, outline=GOLD)
            headline(canvas, name, x, 470, 38, CREAM, 420, F_LABEL)
            headline(canvas, amount, x, 552, 53, GOLD, 418, F_LABEL)
        note(canvas, "Harley-Davidson Form 10-K · 2022")
    elif number == 60:
        headline(canvas, "HARLEY REMAINED THE CONTROLLING OWNER", W/2, 236, 54)
        for i in range(10):
            x = 570 + (i % 5) * 195
            y = 445 + (i // 5) * 175
            panel(canvas, x - 80, y - 77, 160, 140, NAVY if i < 9 else MID,
                  outline=GOLD if i < 9 else None)
            asset(canvas, "P03", x, y-6, 97, 111)
        note(canvas, "Approximately 89.4% of LiveWire at closing")
    elif number in (64, 71):
        headline(canvas, "THE 2021 MANAGEMENT FORECAST", W/2, 238, 56)
        wd.line_chart(canvas, 385, 355, 1550, 745, (957, 7236, 15736, 53341, 100961),
                      u, labels=("2022E", "2023E", "2024E", "2025E", "2026E"))
        note(canvas, "Original projected motorcycle units · full years", y=882)
    elif number == 70:
        for i, name in enumerate(("PREMIUM", "MIDDLEWEIGHT", "LIGHTWEIGHT")):
            x = 408 + 550 * i
            panel(canvas, x - 210, 320, 420, 382, NAVY)
            asset(canvas, ("C1", "C2", "C3")[i], x, 575, 180, (265, 235, 245)[i], bottom=True, silhouette=True)
            headline(canvas, name, x, 645, 42, CREAM, 350, F_LABEL)
        note(canvas, "Illustrative market segments")
    elif number in (77, 78):
        wd.bar_chart(canvas, 430, 300, 1490, 760, (612, 653),
                     ("2024", "2025"), u, colors=(MID, GOLD),
                     fmt=lambda value: f"{value:,.0f}", title="REPORTED MOTORCYCLE UNIT SALES")
        note(canvas, "LiveWire Form 10-K · full-year actuals", y=882)
    elif number == 87:
        headline(canvas, "JANUARY–SEPTEMBER 2026", W/2, 291, 62)
        wd.counter(canvas, 960, 525, 0, 599, u, unit="", label="MOTORCYCLES SOLD")
        note(canvas, "Nine-month actual · LiveWire Form 10-Q")
    elif number == 103:
        headline(canvas, "SAME UNIT COUNT, DIFFERENT REVENUE", W/2, 224, 52)
        for i, x in enumerate((650, 1270)):
            for j in range(3):
                xx = x - 145 + j * 120
                asset(canvas, "P15", xx, 500 - j * (20 if i == 0 else 6), 120, 178)
            headline(canvas, ("HIGHER-PRICE MIX", "LOWER-PRICE MIX")[i], x, 690, 43)
        note(canvas, "Illustrative comparison")
    elif number == 118:
        headline(canvas, "THE RESULT IMPROVED", W/2, 280, 66)
        wd.arrow(canvas, 620, 498, 1295, 498, u, wdt=56)
        headline(canvas, "THE SEGMENT STILL OPERATED AT A LOSS", W/2, 700, 56, ORANGE)
    elif number == 126:
        wd.bar_chart(canvas, 310, 292, 1605, 745, (38.3, 39.9),
                     ("CASH USED · JAN–SEP", "CASH BALANCE · SEP 30"), u,
                     colors=(ORANGE, GOLD), fmt=lambda value: f"${value:.1f}M",
                     title="OPERATING CASH USE AND PERIOD-END BALANCE")
        note(canvas, "Two separate measures · LiveWire Form 10-Q", y=882)
    elif number == 134:
        for x, label in ((575, "REPAYMENT"), (1345, "OWNERSHIP")):
            panel(canvas, x - 280, 365, 560, 230, NAVY, outline=GOLD)
            headline(canvas, label, x, 510, 62, CREAM, 465, F_LABEL)
        note(canvas, "Illustrative alternatives under consideration")


def dashboard(canvas, number, u):
    # Art supplies the surround. Editable needles and ticks sit on top of the glass.
    offset = 64 if number in CARD_SHOTS else 0
    left, top, width, height = asset(canvas, "P09", 960, 530 + offset, 1400, 770)
    centers = (left + width * .299, left + width * .713)
    cy = top + height * .468
    radius = height * .245
    for i, cx in enumerate(centers):
        for j in range(11):
            angle = math.radians(155 + 23 * j)
            x, y = cx + radius * math.cos(angle), cy + radius * math.sin(angle)
            canvas.drawCircle(x, y, 4, paint(CREAM, 165))
        if i == 0:
            fill = GOLD
            ratio = .32 + (.47 * ease(u) if number in (8, 86, 145, 146) else .47)
        else:
            fill = "#D6A561"
            ratio = .20
        angle = math.radians(156 + 226 * ratio)
        pen = paint(fill)
        pen.setStrokeWidth(8)
        pen.setStrokeCap(skia.Paint.kRound_Cap)
        if i == 0 or number not in (8, 86, 145):
            canvas.drawLine(cx, cy, cx + 130*math.cos(angle), cy + 130*math.sin(angle), pen)
            canvas.drawCircle(cx, cy, 12, paint(fill))
        headline(canvas, ("SALES", "CASH")[i], cx, 709 + offset, 45, CREAM, 320, F_LABEL)
    if number in (94, 146, 148, 150):
        canvas.drawCircle(centers[1], cy + 100, 23, paint(GOLD, 62))
        canvas.drawCircle(centers[1], cy + 100, 12, paint(GOLD))
        if number in (148, 150):
            note(canvas, "CASH WARNING", y=835, tint=GOLD)


def case_file(canvas):
    old = REPO / "videos/nvidia-files-part3/assets/end_screen_case_file.png"
    feature = REPO / "videos/nvidia-files-part3/thumbnails/painted/part3-painted-a-same-day-crown.jpg"
    draw_image(canvas, old, 0, 0, W, H)
    clip = skia.RRect.MakeRectXY(skia.Rect(206, 307, 982, 748), 13, 13)
    canvas.save()
    canvas.clipRRect(clip, doAntiAlias=True)
    image_cover(canvas, feature, 206, 307, 776, 441)
    canvas.restore()
    canvas.drawRect(skia.Rect(195, 757, 1175, 898), paint("#F3ECDE"))
    wd.text(canvas, "Nvidia Brought Back Jensen Huang", 210, 811, 43, DARK, F_LABEL)
    wd.text(canvas, "THE NVIDIA FILES  •  PART 3", 210, 855, 28, DARK, F_LABEL)


def scene(spec, tl, line, start, seconds, mouths):
    number, parts = spec["id"], spec["art"]
    visual = spec["visual"].lower()
    backdrop = next((key for key in parts if key in ("D", "G") or key.startswith("B")), None)
    vehicles = [key for key in parts if key.startswith("M")]
    actors = [key for key in parts if key.startswith("C") and key != "Case File"]
    if number in (29, 30):
        actors = []
    if number in (9, 140):
        vehicles = ["M1"]

    def draw(canvas, t):
        u = progress(t, seconds)
        if number == 151:
            case_file(canvas)
            return
        place_plate(canvas, backdrop, number, u)
        if number in DOCUMENTS:
            show_document(canvas, number, u)
        if backdrop == "G":
            chart(canvas, number, ease(u))
        if "P09" in parts or number == 147:
            dashboard(canvas, number, u)
        if vehicles:
            vehicle_layout(canvas, vehicles, backdrop, number, u)
        for i, key in enumerate(actors):
            close = any(word in visual for word in ("close", "medium", "reverse", "shoulder"))
            height = 845 if close else 600
            feet = 1125 if close else 910
            x = 790 + 360 * i if number % 2 else 1130 - 360 * i
            painted_actor(canvas, key, x, feet, height, line, tl, mouths, start + t, u)
        handle_props(canvas, spec, backdrop, parts, u, bool(actors))
    if number != 151:
        draw.vignette = .27
        draw.vignette_inner = .60
    return draw


def title_overlay(canvas, t, seconds):
    a = 140 + int(47 * ease(progress(t, seconds / 3)))
    panel(canvas, 242, 256, 1436, 480, DARK, a, outline=GOLD)
    headline(canvas, "HARLEY’S ELECTRIC", 960, 426, 95, WHITE)
    headline(canvas, "MOTORCYCLE BET", 960, 553, 95, GOLD)
    headline(canvas, "53,000 PROJECTED     /     653 SOLD", 960, 643, 45, CREAM, 1340, F_LABEL)


def timed_card(canvas, card, t, seconds):
    revealed = bisect_right(wd.type_times(card, seconds), t)
    panel(canvas, 247, 118, 1426, 116, DARK, 231, outline=GOLD)
    headline(canvas, card[:revealed], 960, 194, 53, CREAM, 1310, F_TYPE)


def sound_events(spec, seconds):
    number = spec["id"]
    audio = spec["audio"].lower()
    cues = []
    settle = min(.20, seconds * .16)
    for words, name in (
        (("paper", "folder", "invoice", "envelope", "brochure", "placard"), "paper"),
        (("click", "tick", "key hook", "relay", "tool"), "tick"),
        (("page flip", "tab flip", "calendar flip"), "page"),
        (("footsteps",), "footstep"),
        (("contact", "set-down", "thump"), "pickup"),
    ):
        if any(word in audio for word in words):
            cues.append((settle + min(seconds*.06, .075)*len(cues), name))
    if number == 52:
        cues.append((seconds*.20, "stamp"))
    if number in (29, 30, 102):
        cues.append((0, "amb:rumble", seconds))
    elif number not in (89, 90, 147, 151) and ("hum" in audio or "tone" in audio or "bed" in audio):
        background = "murmur" if any(key in ("B1", "B2", "B3") for key in spec["art"]) else "hum"
        cues.append((0, f"amb:{background}", seconds))
    return cues


def shot_record(spec, tl, line, start, end, mouths):
    number = spec["id"]
    seconds = end - start
    description = spec["visual"]
    close = any(word in description.lower() for word in ("macro", "insert", "close", "punch"))
    obscures_center = number in DOCUMENTS or number in COUNTER_SHOTS or "G" in spec["art"]
    zoom = (1.01, 1.065) if obscures_center else (1.06, 1.13) if close else (1, 1.055)
    if number == 151 or spec["event"]:
        zoom = (1, 1)
    record = dict(name=f"{number:03d}", dur=seconds, zoom=zoom,
                  draw=scene(spec, tl, line, start, seconds, mouths), description=description,
                  source_line=line["id"] if line else None, sfx=sound_events(spec, seconds))
    if number == 90:
        record["music_drop"] = min(2.0, seconds * .49)
    if number in (29, 57, 108):
        record["whip_in"] = True

    card_cue = CARD_SHOTS.get(number)
    card = tl.by_id[card_cue]["card_text"] if card_cue else None
    counter_cue = COUNTER_SHOTS.get(number)
    counter = tl.by_id[counter_cue]["counter"] if counter_cue else None

    if card:
        record["typing"] = (card, seconds)
        record["source_line"] = card_cue
    if counter:
        ramp = min(1.2, max(seconds * .22, seconds - .67), seconds * .8)
        record["source_line"] = counter_cue
        record["sfx"] += [(0, "counter_ticks", ramp),
                          (ramp, "low_tone" if counter["colour"] == "orange" else "ding")]
    chapter = spec["event"] and spec["event"].startswith("chapter:")

    def hud(canvas, t):
        u = progress(t, seconds)
        if spec["event"] == "title":
            title_overlay(canvas, t, seconds)
        if chapter:
            n = int(spec["event"].split(":")[1])
            title = next(e["title"] for e in tl.events if e["kind"] == "chapter" and e["n"] == n)
            a = int(255 * ease(progress(u, .16)) * ease(progress(1-u, .17)))
            canvas.drawRect(skia.Rect.MakeWH(W, H), paint(NAVY, a*.65))
            wd.text(canvas, f"CHAPTER {n}", W/2, 420, 47, GOLD, F_LABEL, "center", alpha=a)
            wd.text(canvas, title.upper(), W/2, 555, 104, WHITE, F_TITLE, "center", alpha=a)
        if number in PLACE_TAGS:
            name, sub = PLACE_TAGS[number]
            wd.place_tag(canvas, name, u*2, sub, y=126)
        if number in ROLE_TAGS:
            wd.lower_third(canvas, ROLES[ROLE_TAGS[number]], "DRAMATIZED", min(1, .3+u*3))
        if card:
            timed_card(canvas, card, t, seconds)
        if counter:
            count = counter["to"]
            decimals = 0
            suffix = ""
            if count >= 1_000_000:
                count /= 1_000_000
                decimals = int(count % 1 != 0)
                suffix = "M"
            caption = tl.by_id[counter_cue]["card_text"]
            wd.counter(canvas, W/2, 514, counter["from"], count, progress(t, ramp),
                       unit=counter["unit"] if counter["unit"] != "units" else "",
                       loss=counter["colour"] == "orange", size=123,
                       label=caption, suffix=suffix, decimals=decimals)
    record["hud"] = hud
    return record


def group_plan():
    groups = defaultdict(list)
    events = {}
    for spec in SPECS[5:]:
        marker = spec["event"]
        if marker:
            events[marker] = spec
        else:
            groups[spec["cue"]].append(spec)
    return groups, events


def build(tl):
    """Tile the measured timeline, preserving the 151-shot plan and the eight-second end card."""
    tl.caption_cards = {line["id"] for line in tl.lines if line.get("card")}
    tl.min_caption_seconds = .95
    if tl.clips and len(tl.clips) != len(tl.lines):
        raise ValueError("Generate all 90 voice clips before building the measured shot list.")
    if tl.clips and tl.total > 480:
        raise ValueError(f"Measured runtime {tl.total:.2f}s exceeds 8:00. Shorten voice holds before rendering.")
    mouths = tl.mouths()
    groups, special = group_plan()
    events = []
    for event in tl.events:
        kind = event["kind"]
        if kind == "outro":
            continue  # The documentary dashboard is the closing hold.
        marker = f'chapter:{event["n"]}' if kind == "chapter" else kind
        events.append((event["t0"], marker))
    marker_times = dict((marker, at) for at, marker in events)
    opener_end = tl.start("n005")
    early = [0.0, tl.start("n001") + tl.cues["n001"][1]*.60,
             tl.start("n002") + tl.cues["n002"][1]*.55,
             tl.start("n003") + tl.cues["n003"][1]*.44, tl.start("n004"), opener_end]
    assert all(a < b for a, b in zip(early, early[1:]))
    out = []
    for spec, begin, end in zip(SPECS[:5], early, early[1:]):
        cue = spec["cue"].split("–")[-1]
        out.append(shot_record(spec, tl, tl.by_id[cue], begin, end, mouths))

    ordered = [(tl.start(line["id"]), line["id"]) for line in tl.lines[4:]] + events
    ordered.sort()
    for (start, marker), (end, _) in zip(ordered, [*ordered[1:], (tl.total, "end")]):
        if marker in special:
            out.append(shot_record(special[marker], tl, None, start, end, mouths))
            continue
        line = tl.by_id[marker]
        rows = groups[marker]
        voiced = tl.cues[marker][1]
        cuts = [start]
        for idx in range(1, len(rows)):
            # Allow later shots to hold on natural narration clauses. The last
            # image keeps the standard inter-line gap or the programmed reveal pause.
            frac = idx / len(rows)
            if marker == "n057":
                frac = .72
            cuts.append(start + voiced * frac)
        cuts.append(end)
        for spec, lo, hi in zip(rows, cuts, cuts[1:]):
            out.append(shot_record(spec, tl, line, lo, hi, mouths))
    if [x["name"] for x in out] != [f"{s['id']:03d}" for s in SPECS]:
        raise ValueError("The shot plan and measured event order diverged.")
    if any(record["dur"] <= 0 for record in out) or not math.isclose(sum(s["dur"] for s in out), tl.total, abs_tol=.001):
        raise ValueError("The shot list does not fill the measured timeline.")
    if not math.isclose(tl.total - marker_times["endscreen"], 8, abs_tol=.001):
        raise ValueError("The Case File end screen must hold for exactly eight seconds.")
    return out
