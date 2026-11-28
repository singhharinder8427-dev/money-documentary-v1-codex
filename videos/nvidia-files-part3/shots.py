"""The Nvidia Files Part 3 visual beats and shot construction."""

import difflib
import json
import math
from pathlib import Path
import re

import skia

from engine import ambience, kit, props, props_dc, props_nvidia_p3, shots, widgets
from engine.actor import Actor
from engine.cast import NAMES
from engine.core import F_LABEL, F_TITLE, GOLD, NAVY, WHITE
from engine.sets import get_set

# Each entry starts on its quoted speech cue. The first picture starts with its clip.
def view(kind, label, cue=None, **options):
    return dict(kind=kind, label=label, cue=cue, **options)


def scene(place, label, cue=None, **options):
    return view("scene", label, cue, place=place, **options)


def person(key, label, cue=None, place="office", **options):
    return scene(place, label, cue, cast=key, **options)


def paper(label, detail, source, cue=None, **options):
    return view("paper", label, cue, detail=detail, source=source, **options)


PLAN = {
    "n001": [view("chair", "Jensen Huang returns")],
    "n002": [paper("Entity List", ("Megaspeed International", "Effective November 23, 2026"), "U.S. Commerce Department"),
             scene("servers", "Nvidia chips", "a company that bought", detail="MEGASPEED CUSTOMER")],
    "n003": [scene("market", "Closing bell"), view("market", "Nvidia closes up 31.5%", "stock is up")],
    "n004": [paper("November 17 earnings call", ("Harvey C. Jones", "Nvidia board chair"), "Nvidia earnings transcript"),
             person("harvey_jones", "Board’s earlier position", "had told investors"),
             paper("CEO succession", ("No intention to reinstate",), "Nvidia earnings transcript", "no intention")],
    "n005": [view("dates", "November 17 to November 23", dates=("NOV 17", "NOV 23")),
             person("colette_kress", "The interim CEO", "Start with", role="Interim CEO and CFO, Nvidia")],
    "n006": [scene("hq", "Nvidia headquarters", place_tag=("SANTA CLARA", "NOVEMBER 17, 2026")),
             person("colette_kress", "Earnings call", "earnings call", mic=True)],
    "n007": [person("colette_kress", "Quarterly results", mic=True, graph="revenue"),
             view("revenue", "Quarterly revenue reaches $115.8B", "almost a hundred", headline=True),
             view("comparison", "About twice last year’s revenue", "About twice", detail=("YEAR AGO", "LATEST QUARTER"),
                  units="revenue")],
    "n008": [person("colette_kress", "Colette Kress at the earnings call", mic=True),
             view("dates", "Finance chief since 2013", "since 2013", dates=("2013", "NOV 2026")),
             person("colette_kress", "Finance chief and interim CEO", "Now she has", role="Interim CEO and CFO, Nvidia")],
    "n009": [paper("CEO transition", ("Jensen Huang resigns", "Public announcement: November 12"), "Nvidia SEC filing"),
             person("jensen", "Huang steps down", "Huang’s resignation", place="hq", role="Nvidia co-founder"),
             paper("Board’s stated reason", ("Personal conduct", "Company code of conduct"), "Nvidia earnings transcript", "after he disclosed")],
    "n010": [person("colette_kress", "Kress takes the seat", role="Interim CEO and CFO, Nvidia"),
             view("positions", "Two jobs", "kept her job", detail=("INTERIM CEO", "CHIEF FINANCIAL OFFICER"))],
    "n011": [person("harvey_jones", "Jones briefs investors", mic=True),
             paper("Permanent CEO search", ("Heidrick & Struggles retained",), "Nvidia earnings transcript", "hired a search firm")],
    "n012": [person("analyst", "Who runs Nvidia?", place="markets", side="left")],
    "n013": [person("investor", "The colleague names Kress", place="markets", role="The colleague · dramatized", side="right")],
    "n014": [person("analyst", "The analyst asks about the search", place="markets", side="left")],
    "n015": [person("investor", "The colleague answers", place="markets", role="The colleague · dramatized", side="right")],
    "n016": [view("revenue", "A strong quarter"), paper("Succession plan", ("Interim CEO: Colette Kress", "Permanent search underway"), "Nvidia earnings transcript", "and a plan")],
    "n017": [scene("office", "Another board announcement"),
             paper("Board committee", ("National security", "Export control oversight"), "Nvidia earnings transcript", "set up a committee"),
             scene("servers", "Hardware under scrutiny", "export controls", detail="EXPORT OVERSIGHT")],
    "n018": [paper("Permanent CEO search", ("Leadership succession",), "Nvidia earnings transcript"),
             view("trade", "Follow the hardware", "The committee", focus="destination"),
             scene("servers", "Who uses the equipment?", "where Nvidia’s chips", detail="END USER")],
    "n019": [scene("singapore", "Singapore", place_tag=("SINGAPORE", "MEGASPEED"))],
    "n020": [scene("commerce", "Commerce and Justice issue a timeline", place_tag=("WASHINGTON", "NOVEMBER 17, 2026")),
             paper("Megaspeed investigation", ("Joint statement", "Commerce and Justice departments"), "U.S. Department of Justice", "released their timeline")],
    "n021": [view("dates", "2024 investigation begins", dates=("2024", "MAY 2025")),
             scene("mega", "Megaspeed office", "opened an investigation"),
             paper("Scope of investigation", ("Possible export violations",), "Commerce and Justice joint statement", "possible export violations")],
    "n022": [view("dates", "Commerce requests Nvidia records", dates=("MAY 2025", "JUNE 2025")),
             paper("Records request", ("Direct and indirect sales", "Megaspeed"), "Commerce and Justice joint statement", "investigators asked"),
             view("trade", "Buyer and destination", "direct or indirect sales", focus="both"),
             paper("Nvidia no-sell list", ("Megaspeed added in June 2025",), "Commerce and Justice joint statement", "In June")],
    "n023": [person("clerk", "Clerk asks about the request", place="mega", side="left")],
    "n024": [person("intel", "Compliance officer answers", place="mega", role="Compliance officer · dramatized", side="right")],
    "n025": [view("trade", "Two fields answer different questions", focus="none"),
             view("trade", "Buyer field", "An invoice", focus="buyer"),
             view("trade", "Receiving site", "Investigators also want", focus="destination")],
    "n026": [scene("singapore", "Singaporean and U.S. officials"),
             person("inspector", "On-site check", "checked a Megaspeed site", place="servers", role="Inspector · dramatized"),
             person("alice", "Alice Huang interview reference", "Alice Huang", place="mega", role="Megaspeed CEO at the time", silent=True)],
    "n027": [paper("Justice Department", ("Took the lead on the criminal investigation",), "Commerce and Justice joint statement"),
             scene("mega", "Company responds", "Megaspeed has denied"),
             paper("Megaspeed response", ("Denied evidence of illicit transfers",), "Reuters", "evidence of illicit")],
    "n028": [paper("CEO search and sales cutoff", ("Nvidia search underway", "Megaspeed already on no-sell list"), "Nvidia earnings transcript / DOJ"),
             scene("servers", "Orders cut off", "cut Megaspeed off", detail="NVIDIA NO-SELL LIST"),
             view("folder", "Federal investigation still open", "federal investigation", folder=("FEDERAL INQUIRY", "MEGASPEED INVESTIGATION REMAINS OPEN"))],
    "n029": [view("dates", "The weekend before the announcement", dates=("NOV 22", "NOV 23")),
             scene("whitehouse", "The leadership question reaches the president", "reached the president", place_tag=("WASHINGTON", "THE WEEKEND"))],
    "n030": [paper("November 17 transcript", ("Harvey C. Jones", "Opening remarks"), "Nvidia earnings transcript"),
             person("harvey_jones", "Jones’s public position", "Jones said", mic=True),
             view("quote", "No intention to reinstate", "does not intend")],
    "n031": [scene("whitehouse", "President Trump gets involved"),
             person("trump", "Trump’s CNBC phone interview", "He told CNBC", place="washington", role="President of the United States", phone=True),
             paper("Trump’s account", ("Says he spoke with the board", "Says he persuaded them"), "CBS News reporting on CNBC", "persuaded it")],
    "n032": [paper("Nvidia’s account", ("Input from senior U.S. officials",), "Nvidia, November 23 statement"),
             scene("office", "Government input reaches the board", "senior United States officials"),
             paper("Board discussions and meetings", ("Directors met with Jensen Huang",), "Nvidia, November 23 statement", "directors held"),
             person("jensen", "Huang was part of those meetings", "with Huang", role="Nvidia co-founder")],
    "n033": [scene("news", "What did the administration review?", detail="THE ADMINISTRATION’S REVIEW")],
    "n034": [scene("news", "Reuters reporting", detail="SOURCES FAMILIAR WITH THE MATTER"),
             paper("Review of Huang", ("No formal DOJ probe of Huang",), "Reuters, citing people familiar", "no formal investigation"),
             scene("whitehouse", "Before Trump pushed for the return", "before the president")],
    "n035": [paper("Attorney General Todd Blanche", ("Sources describe his assessment",), "Reuters"),
             view("folder", "Ongoing investigations into customers", "ongoing investigations", folder=("CUSTOMER CASES", "ONGOING CUSTOMER INVESTIGATIONS · REUTERS")),
             scene("servers", "Customer investigations", "Nvidia customers"),
             paper("Sources’ account", ("No evidence Huang broke the law",), "Reuters, citing people familiar", "no evidence")],
    "n036": [person("reporter2", "Reporter checks the decision", place="news", side="left")],
    "n037": [person("manager", "Editor asks for the filing", place="news", role="The editor · dramatized", side="right")],
    "n038": [view("dates", "From announcement back to filing date", dates=("NOV 23", "NOV 22"),
                  date_labels=("ANNOUNCED", "BOARD DECISION")),
             paper("SEC filing", ("Decision date: November 22",), "Nvidia Form 8-K", "date on the filing")],
    "n039": [paper("Nvidia Form 8-K", ("Sunday, November 22, 2026",), "SEC filing"),
             view("dates", "From refusal to return", "Five days after", dates=("NOV 17", "NOV 22")),
             view("positions", "Huang reinstated", "board reinstated", detail=("PRESIDENT AND CEO", "BOARD DIRECTOR"))],
    "n040": [view("vote", "The vote was unanimous")],
    "n041": [paper("Monday announcement", ("Board says reinstatement poses", "no national security risk"), "Nvidia, November 23 statement"),
             person("jensen", "Nvidia’s position on the return", "confident", role="President and CEO, Nvidia")],
    "n042": [view("folder", "Independent board investigation"),
             paper("Board investigation continues", ("Reports of a foreign intelligence effort",), "Nvidia, November 23 statement", "into reports"),
             view("folder", "The investigation would continue", "would continue", tight=True)],
    "n043": [view("chair", "Huang returns", occupied=True),
             view("folder", "Investigation still open", "investigation")],
    "n044": [scene("commerce", "Washington’s separate action", place_tag=("WASHINGTON", "NOVEMBER 23, 2026")),
             paper("Commerce filing", ("Entity List additions",), "Federal Register", "a filing of its own")],
    "n045": [scene("hq", "Employees welcome Huang", crowd=True),
             person("jensen", "Huang returns to Nvidia HQ", "Huang returned", place="hq", role="President and CEO, Nvidia", crowd=True)],
    "n046": [scene("commerce", "Commerce Department in Washington"),
             paper("Additions to the Entity List", ("Seven entities added",), "Federal Register", "added seven entities"),
             scene("mega", "Megaspeed Singapore listed", "Megaspeed’s Singapore company", place_tag=("SINGAPORE", "MEGASPEED")),
             view("positions", "Other listed locations", "Malaysia and Thailand", detail=("MALAYSIA", "THAILAND"))],
    "n047": [paper("Commerce finding", ("Significant diversion risk",), "Federal Register"),
             scene("servers", "Advanced computing equipment", "advanced computing equipment", detail="CONTROLLED EQUIPMENT"),
             view("trade", "End use and end user", "unauthorized users", focus="destination")],
    "n048": [scene("servers", "Items under U.S. export rules", detail="COVERED ITEMS"),
             view("trade", "Transaction involving a listed entity", "transactions involving", focus="buyer"),
             paper("Export license", ("Required for covered transactions",), "Federal Register", "required a license")],
    "n049": [paper("License review policy", ("Presumption of denial",), "Federal Register"),
             view("positions", "License review starts with denial", "presumption of denial", detail=("APPLICATION", "PRESUMPTION OF DENIAL"))],
    "n050": [person("trader", "Sales rep asks about release", place="mega", role="Sales rep · dramatized", side="left")],
    "n051": [person("intel", "Compliance agent says license required", place="mega", role="Compliance officer · dramatized", side="right")],
    "n052": [person("trader", "Sales rep asks for the odds", place="mega", role="Sales rep · dramatized", side="left")],
    "n053": [person("intel", "The default is denial", place="mega", role="Compliance officer · dramatized", side="right")],
    "n054": [paper("Nvidia sales decision", ("One supplier stops sales",), "Commerce and Justice joint statement"),
             scene("commerce", "Federal rule expands the impact", "Now a federal rule"),
             view("trade", "License applies to covered items", "other suppliers", focus="both")],
    "n055": [view("positions", "Two Monday announcements", detail=("NVIDIA BOARD", "U.S. COMMERCE DEPT.")),
             view("chair", "Who runs Nvidia?", "Nvidia’s board decided", occupied=True),
             paper("Department of Commerce", ("Who may receive covered technology?",), "Federal Register", "Commerce decided")],
    "n056": [scene("market", "Closing bell on Wall Street", detail="MONDAY CLOSE"),
             view("market", "NVDA closes up 31.5%", "shares were up")],
    "n057": [view("value", "Nearly $1 trillion in market value"),
             view("comparison", "Rebound still below pre-departure close", "Even that rebound",
                  detail=("BEFORE DEPARTURE", "NOVEMBER 23 CLOSE"), units="direction"),
             scene("market", "Return to the trading desk", "before Huang’s departure")],
    "n058": [person("trader", "Trader asks about the gain", place="markets", side="left", graph="market")],
    "n059": [person("trader2", "Market value answer", place="markets", side="right", graph="market")],
    "n060": [person("trader", "Trader asks if it was cash", place="markets", side="left")],
    "n061": [person("trader2", "The gain was on the ticker", place="markets", side="right", graph="market")],
    "n062": [view("investment", "Illustrative prior-close investment", detail="START"),
             view("investment", "Position adds $315", "three hundred and fifteen", detail="GAIN"),
             view("investment", "Value of the investor’s position", "value of your position", detail="TOTAL")],
    "n063": [scene("market", "Shares trade at the new price"), view("market", "Price at the close", "shares that day")],
    "n064": [scene("washington", "Senate oversight", place_tag=("WASHINGTON", "NOVEMBER 25, 2026")),
             paper("Cory Booker’s letter", ("Preserve records", "Related to Huang’s return"), "Senate Judiciary Committee", "asked Nvidia to preserve")],
    "n065": [paper("Who spoke to the board?", ("Identify government officials involved",), "Senator Cory Booker"),
             paper("Which rules came up?", ("Export licensing", "Export enforcement"), "Senator Cory Booker", "export licensing"),
             view("folder", "Preservation request", "those conversations", folder=("RECORDS REQUEST", "PRESERVE RECORDS · SENATOR CORY BOOKER"))],
    "n066": [view("dates", "The public sequence", dates=("NOV 22", "NOV 23", "NOV 25")),
             view("folder", "Questions about private discussions", "The content", folder=("PRIVATE TALKS", "WHAT WAS DISCUSSED REMAINS AN OPEN QUESTION"), tight=True)],
    "n067": [view("chair", "The opening chair, now occupied", occupied=True),
             view("folder", "Investigation folder still open", "fill that chair", tight=True)],
    "n068": [view("dates", "Sunday board vote", dates=("NOV 17", "NOV 22")),
             view("chair", "Jensen’s seat", "give it back", occupied=True, tight=True)],
    "n069": [view("witness", "A different chair in Washington"),
             paper("Senate Banking Committee", ("December 3, 2026", "Witness: Jensen Huang"), "Senate Banking Committee", "has listed Huang"),
             view("witness", "Hearing on export controls", "hearing on export controls", tight=True)],
    "n070": [view("chair", "The board answered who runs Nvidia", occupied=True)],
    "n071": [view("witness", "Hold on the witness microphone", tight=True)],
}

SETS = {
    "office": "night/nvidia_office", "mega": "night/megaspeed", "news": "night/newsroom",
    "hq": "night/nvidia_hq", "servers": "night/datacenter", "singapore": "night/sg_street",
    "commerce": "night/commerce_hq", "whitehouse": "night/white_house",
    "washington": "night/commerce_room", "market": "night/nasdaq_tower",
    "markets": "night/nasdaq_studio", "desk": "night/desk_clean",
}
AMBIENT = {
    "office": [
        ("silhouettes", dict(y=640, x0=220, x1=930, n=3, s=.62, a=150, clip=(215, 323, 930, 655), glass=.36)),
        ("screen", dict(rect=(666, 136, 1254, 494), kind="chart", v="#59799C", bg="#152645")),
        ("window_lights", dict(rects=[(270, 384, 290, 409), (651, 389, 684, 416)], period=7)),
    ],
    "mega": [
        ("silhouettes", dict(y=660, x0=1150, x1=1750, n=3, s=.55, clip=(1130, 303, 1760, 661), glass=.3)),
        ("leds", dict(rect=(1460, 398, 1502, 518), cols=2, rows=6)),
        ("screen", dict(rect=(706, 157, 1214, 323), kind="chart", v="#59799C", bg="#152645")),
    ],
    "news": [("screen", dict(rect=(474, 126, 714, 228), kind="mail", bg="#182948")),
             ("silhouettes", dict(y=810, x0=180, x1=625, n=2, s=.42, clip=(150, 528, 637, 820), glass=.25))],
    "hq": [("silhouettes", dict(y=718, x0=320, x1=1630, n=8, s=.4, clip=(320, 430, 1650, 720), glass=.38)),
           ("cars", dict(y=1010, n=2, s=.8, period=8)), ("flashes", dict(region=(450, 470, 1430, 703), rate=1))],
    "servers": [("leds", dict(rect=(377, 325, 412, 579), cols=2, rows=10)), ("leds", dict(rect=(1507, 355, 1539, 605), cols=2, rows=10))],
    "singapore": [("silhouettes", dict(y=837, n=5, s=.42, speed=58)), ("cars", dict(y=1003, n=3, s=.8)),
                  ("window_lights", dict(rects=[(313, 314, 346, 327), (1593, 314, 1626, 327)], period=7.1))],
    "commerce": [("silhouettes", dict(y=846, n=5, s=.44, speed=50)), ("cars", dict(y=1000, n=2, s=.8))],
    "whitehouse": [("clouds", dict(y=115, n=2)), ("silhouettes", dict(y=830, n=4, s=.43, speed=45))],
    "washington": [("dust", dict(rect=(230, 250, 1530, 640), n=20)), ("clock", dict(x=1510, y=320, r=27))],
    "market": [("silhouettes", dict(y=875, n=7, s=.50)), ("cars", dict(y=1010, n=3, s=.85)),
               ("flashes", dict(region=(250, 490, 1640, 800), rate=.8))],
    "markets": [("ticker", dict(rect=(65, 565, 1855, 624), items=(("NVDA", "NOVEMBER 23 CLOSE"),))),
                ("silhouettes", dict(y=740, n=4, s=.55, clip=(195, 626, 1700, 744), glass=.20))],
    "desk": [("dust", dict(rect=(190, 185, 1690, 840), n=21))],
    "chair": [("dust", dict(rect=(195, 235, 1710, 720), n=26))],
}
ROLES = {
    "jensen": "President and CEO, Nvidia", "colette_kress": "Interim CEO and CFO, Nvidia",
    "harvey_jones": "Nvidia board chair", "trump": "President of the United States",
    "alice": "Megaspeed CEO at the time",
}
SHOT_BREAKS = ()
LINE_HOLDS = {"n040": 1.1}
QUOTE = "NO INTENTION TO REINSTATE"
QUOTE_DURATION = 1.42
COUNTER_DURATION = 1.0
REVENUE_COUNTER_DURATION = 1.6


def words(text):
    return re.findall(r"[a-z]+(?:'[a-z]+)?|\d+", text.lower().replace("’", "'"))


def cue_offsets(line, entries, duration, timings):
    expected = words(line["text"])
    observed = [(word, start) for text, start, _ in timings for word in words(text)]
    matcher = difflib.SequenceMatcher(a=expected, b=[word for word, _ in observed], autojunk=False)
    alignment = {a + i: b + i for a, b, size in matcher.get_matching_blocks() for i in range(size)}
    offsets = [0.0]
    for entry in entries[1:]:
        cue = words(entry["cue"])
        matches = [i for i in range(len(expected)) if expected[i:i + len(cue)] == cue]
        if not matches:
            raise ValueError(f"{line['id']} cue absent from script: {entry['cue']}")
        index = matches[0]
        # Interpolate only when the recognizer collapsed an abbreviation or a date.
        nearest = min(alignment, key=lambda i: abs(i - index), default=None)
        estimate = duration * index / len(expected)
        if nearest is not None and abs(nearest - index) <= 2:
            estimate = observed[alignment[nearest]][1] + (index - nearest) * duration / len(expected)
        offsets.append(min(duration - .24, max(offsets[-1] + .24, estimate)))
    return offsets


def slate(canvas, title, detail=None, x=960, y=575):
    width = min(1460, max(420, kit.text_w(title.upper(), 68, F_LABEL) + 102))
    kit.rect(canvas, x - width / 2, y - 115, x + width / 2, y + (91 if detail else 32), "#101A31", 5, r=16)
    kit.line(canvas, x - width / 2 + 34, y - 84, x - width / 2 + 105, y - 84, 4, GOLD)
    widgets.text(canvas, title.upper(), x, y, 68, WHITE, F_LABEL, "center")
    if detail:
        widgets.text(canvas, detail, x, y + 61, 37, GOLD, F_LABEL, "center")


def tag(canvas, name, role, row_y=781, x=80):
    widgets.lower_third(canvas, name, role, .5, x=x, y=row_y)


def panel(canvas, x, y, width, height, title):
    kit.rect(canvas, x, y, x + width, y + height, "#111D32", 6, r=18)
    widgets.text(canvas, title, x + 38, y + 63, 52, WHITE, F_LABEL)
    kit.line(canvas, x + 39, y + 86, x + width - 39, y + 86, 4, GOLD)


def graph(canvas, t, kind, bounds=(506, 236, 1500, 752)):
    left, top, right, bottom = bounds
    ww, hh = right - left, bottom - top
    small = ww < 760
    kit.rect(canvas, left, top, right, bottom, "#101B33", 5, r=16)
    widgets.text(canvas, "NVIDIA QUARTERLY REVENUE" if kind == "revenue" else "NVDA CLOSE TO CLOSE",
                 left + 28, top + 51, 32 if small else 46, WHITE, F_LABEL)
    labels = ("YEAR AGO", "LATEST QUARTER") if kind == "revenue" else ("PREVIOUS CLOSE", "NOV 23 CLOSE")
    values = ("ABOUT HALF", "$115.8B") if kind == "revenue" else ("100", "131.5")
    start_y = bottom - 72
    x0, x1 = left + ww * .20, right - ww * .20
    y0 = top + hh * .59
    y1 = top + hh * .35
    progress = kit.ease_out(min(max(t / 1.08, .16), 1.0))
    kit.line(canvas, left + 28, start_y, right - 28, start_y, 3, "#5B74A3")
    kit.line(canvas, x0, y0, kit.lerp(x0, x1, progress), kit.lerp(y0, y1, progress), 7, GOLD)
    kit.circ(canvas, x0, y0, 9, GOLD, 0)
    kit.circ(canvas, kit.lerp(x0, x1, progress), kit.lerp(y0, y1, progress), 11, GOLD, 0)
    for i, (x, y) in enumerate(((x0, y0), (x1, y1))):
        widgets.text(canvas, labels[i], x, bottom - 25, 24 if small else 36, WHITE, F_LABEL, "center")
        if i == 0 or progress > .58:
            widgets.text(canvas, values[i], x, y - 20, 31 if small else 50, GOLD, F_LABEL, "center")
    if kind == "market":
        widgets.text(canvas, "INDEXED TO 100", right - 27, top + 52, 23 if small else 30, GOLD, F_LABEL, "right")


def document(canvas, t, item):
    detail = item["detail"]
    # The illustrated cards paraphrase public sources. The text is on the paper before readers see the shot.
    widgets.document(canvas, 960, 518, item["label"], detail, 1.0, w=1180, h=554, rot=-1)
    widgets.text(canvas, f"SOURCE  {item['source'].upper()}", 960, 710, 32, NAVY, F_LABEL, "center")
    blink = .7 + .3 * math.sin(t * 2.8)
    kit.line(canvas, 650, 662, 1270, 662, 4, GOLD, int(150 + 85 * blink))


def desk_visual(item):
    kind = item["kind"]
    def draw(canvas, t):
        if kind == "paper":
            document(canvas, t, item)
        elif kind == "trade":
            focus = item["focus"]
            pulse = .72 + .28 * kit.ease_out(min(t / .6, 1))
            props_nvidia_p3.trade_documents(canvas, 960, 539, 1.38,
                buyer_focus=pulse if focus in ("buyer", "both") else 0,
                destination_focus=pulse if focus in ("destination", "both") else 0)
        elif kind == "folder":
            tab, message = item.get("folder", ("BOARD INQUIRY", "BOARD INVESTIGATION REMAINS OPEN"))
            props_dc.memo_folder(canvas, 968, 530, 2.05, rot=-3,
                                  open_k=.59 + .28 * kit.ease_out(min(t / .65, 1)), label_text=tab)
            widgets.text(canvas, message, 960, 794, 52, WHITE, F_LABEL, "center", stroke=6)
        else:
            dates = item["dates"]
            gap = 400
            x0 = 960 - gap * (len(dates) - 1) / 2
            for i, date in enumerate(dates):
                x = x0 + i * gap
                kit.rect(canvas, x - 147, 412, x + 147, 650, "#F6EFE2", 7, r=17)
                kit.rect(canvas, x - 146, 413, x + 146, 474, NAVY, 2, r=13)
                heading = item["date_labels"][i] if "date_labels" in item else "TIMELINE"
                widgets.text(canvas, heading, x, 457, 36, WHITE, F_LABEL, "center")
                widgets.text(canvas, date, x, 572, 63, NAVY, F_LABEL, "center")
                if i + 1 < len(dates):
                    widgets.arrow(canvas, x + 160, 532, x + gap - 155, 532, min(1, .38 + t), wdt=19)
    return draw


def graphic_visual(item):
    kind = item["kind"]
    def draw(canvas, t):
        if item.get("headline"):
            panel(canvas, 390, 289, 1140, 450, "NVIDIA QUARTERLY REVENUE")
            widgets.counter(canvas, 960, 582, 0, 115.8, min(1, t / REVENUE_COUNTER_DURATION),
                            unit="$", suffix="B", size=130, decimals=1, label="LATEST QUARTER")
        elif kind in ("market", "revenue"):
            graph(canvas, t, kind)
            if kind == "market":
                widgets.counter(canvas, 960, 817, 0, 31.5, min(1, t / COUNTER_DURATION),
                                unit="", suffix="%", size=82, decimals=1, label="NOVEMBER 23 CLOSE")
        elif kind == "positions":
            panel(canvas, 260, 322, 1400, 382, item["label"].upper())
            for i, text in enumerate(item["detail"]):
                x = 610 + 700 * i
                kit.rect(canvas, x - 316, 482, x + 316, 626, "#243A62", 4, r=10)
                widgets.text(canvas, text, x, 573, 42, WHITE, F_LABEL, "center")
        elif kind == "comparison":
            panel(canvas, 350, 217, 1220, 612,
                  "NVIDIA QUARTERLY REVENUE" if item["units"] == "revenue" else "NVIDIA SHARE PRICE")
            if item["units"] == "direction":
                widgets.text(canvas, "NOVEMBER 23 CLOSE", 960, 472, 64, WHITE, F_LABEL, "center")
                widgets.text(canvas, "STILL BELOW THE PRE-DEPARTURE PRICE", 960, 595, 49, GOLD, F_LABEL, "center")
                widgets.text(canvas, "SOURCE  REUTERS", 960, 694, 34, WHITE, F_LABEL, "center")
            else:
                widgets.bar_chart(canvas, 560, 351, 1380, 730, (0.5, 1.0),
                                  item["detail"], min(1, .28 + t), fmt={0.5: "ABOUT HALF", 1.0: "$115.8B"}.get)
        elif kind == "investment":
            panel(canvas, 390, 308, 1140, 422, "ILLUSTRATIVE NVIDIA POSITION")
            values = {"START": ("$1,000", "AT THE PREVIOUS CLOSE"), "GAIN": ("+$315", "31.5% CHANGE"),
                      "TOTAL": ("$1,315", "AT THE NOVEMBER 23 CLOSE")}
            value, label = values[item["detail"]]
            widgets.text(canvas, value, 960, 580, 130, GOLD, F_TITLE, "center")
            widgets.text(canvas, label, 960, 659, 43, WHITE, F_LABEL, "center")
        elif kind == "value":
            slate(canvas, "NEARLY $1 TRILLION", "GAIN IN MARKET VALUE · REUTERS")
        elif kind == "quote":
            widgets.text_card(canvas, QUOTE, t, ("REINSTATE",), dur=QUOTE_DURATION, size=83)
            widgets.text(canvas, "HARVEY C. JONES · NOVEMBER 17 EARNINGS CALL", 960, 796, 41, WHITE, F_LABEL, "center")
        elif kind == "vote":
            slate(canvas, "UNANIMOUS", "NVIDIA BOARD · NOVEMBER 22")
    return draw


def make_hero(item, start):
    occupied = item.get("occupied", False)
    witness = item["kind"] == "witness"
    base = get_set(SETS["washington"] if witness else SETS["office"])
    figure = Actor("jensen", 965, 874, 1.04, face=0, mouth="flat")
    silhouette = skia.Paint(ColorFilter=skia.ColorFilters.Blend(kit.hx("#0A1120"), skia.BlendMode.kSrcIn))
    def draw(canvas, t):
        canvas.drawImage(base.base, 0, 0)
        layers = AMBIENT["chair"] if witness else AMBIENT["office"]
        ambience.draw(canvas, start + t, extra=layers)
        if witness:
            props_nvidia_p3.executive_chair(canvas, 1060, 960, 1.13)
            kit.rect(canvas, 315, 775, 1645, 1060, "#43362E", 6, r=18)
            kit.rect(canvas, 304, 752, 1655, 801, "#685045", 5, r=11)
            props_nvidia_p3.witness_microphone(canvas, 1022, 779, 2.24)
        else:
            kit.rect(canvas, 625, 934, 1310, 1080, "#1A2235", 0)
            props_nvidia_p3.executive_chair(canvas, 965, 962, 1.30)
            if occupied:
                canvas.saveLayer(None, silhouette)
                figure.draw(canvas, t, start + t)
                canvas.restore()
                kit.rect(canvas, 620, 782, 1316, 1060, "#493B38", 6, r=8)
                kit.rect(canvas, 606, 770, 1330, 806, "#6B5547", 5, r=9)
                props_dc.memo_folder(canvas, 1160, 786, .37, rot=-6, open_k=.72, label_text="INVESTIGATION")
        if not occupied and not witness:
            props.nvidia_logo(canvas, 1220, 318, .40, word=True)
    draw.vignette = .34
    if not witness:
        draw.amb_sound = (SETS["office"], AMBIENT["office"], start)
    return draw


def make_scene(item, tl, line, start, mouths):
    place, character = item["place"], item.get("cast")
    set_key = SETS[place]
    extra = AMBIENT.get(place, ())
    actor = None
    side = item.get("side")
    if character:
        scale = 1.24 if item.get("mic") else 1.56
        x = 590 if item.get("graph") else (830 if side == "left" else 1085 if side == "right" else 960)
        y = 979 if item.get("mic") else 1260 if scale > 1.4 else 1030
        face = .17 if side != "right" else -.17
        actor = Actor(character, x, y, scale, face=face, mouth="flat", brow=.07)
        if item.get("phone"):
            # The cut starts during the interview, with the phone already at his ear.
            actor.poses[0] = (0, ("phone", "down"))
        elif character == "jensen" and item.get("crowd"):
            actor.pose(0, ("present", "down"))
        if line.get("dramatised"):
            actor.say(tl, line["id"], mouths)

    crowd = []
    if item.get("crowd"):
        for i, who in enumerate(("worker", "analyst", "director2", "agent")):
            extra_actor = Actor(who, 500 + 255 * i, 810 + (i % 2) * 25, .62,
                                face=.18, mouth="smile")
            extra_actor.pose(0, ("cheer", "down")).pose(.9 + i * .14, ("down", "wave"))
            crowd.append(extra_actor)

    def overlay(canvas, t):
        if place == "servers" and item["label"] == "Nvidia chips":
            props.chip(canvas, 936, 545, 1.6, glow=.45, accent=props.BRAND["nvidia"])
        if place == "office" and not item.get("graph"):
            props.nvidia_logo(canvas, 1430, 242, .39, word=True)
        if place == "market":
            kit.rect(canvas, 686, 214, 1244, 622, "#141C47", 5, r=28)
            widgets.text(canvas, "MARKET CLOSE", 965, 329, 66, WHITE, F_LABEL, "center")
            props.nvidia_logo(canvas, 965, 424, 1.17, word=True)
            ambience.ticker(canvas, start + t, (732, 517, 1198, 576),
                            items=(("NVDA", "NOVEMBER 23"),), speed=117)
        if place == "mega":
            widgets.text(canvas, "MEGASPEED", 1465, 229, 51, WHITE, F_LABEL, "center", stroke=5)
        if item.get("detail"):
            slate(canvas, item["detail"], x=960, y=715 if place == "servers" else 586)
        if item.get("mic") and actor:
            # The stand sits on the tabletop and the head points at the actor’s mouth.
            kit.rect(canvas, actor.x - 270, 728, actor.x + 330, 1023, "#332D32", 6, r=13)
            kit.rect(canvas, actor.x - 280, 705, actor.x + 340, 748, "#5E4840", 4, r=7)
            props_nvidia_p3.witness_microphone(canvas, actor.x + 185, 723, 1.45)
        if character and (not item.get("graph") or item.get("mic")):
            name = NAMES.get(character, character)
            if item.get("role", "").endswith("· dramatized"):
                name = item["role"].split(" · ")[0]
            role = item.get("role") or ROLES.get(character, "DRAMATIZED")
            if role.endswith("· dramatized"):
                role = "DRAMATIZED"
            if character == "alice":
                name = "ALICE HUANG"
            tag(canvas, name, role, row_y=758 if item.get("mic") else 786)
        if item.get("place_tag"):
            location, date = item["place_tag"]
            canvas.save()
            canvas.translate(46, 0)
            widgets.place_tag(canvas, location, .5, date, y=164)
            canvas.restore()

    if item.get("graph"):
        # Draw the evidence screen behind the actor. Its curve carries sourced endpoints only.
        def draw(canvas, t):
            canvas.drawImage(get_set(set_key).base, 0, 0)
            ambience.draw(canvas, start + t, set_key, extra)
            graph(canvas, t, item["graph"], bounds=(925, 236, 1695, 738))
            actor.draw(canvas, t, start + t)
            overlay(canvas, t)
            if not item.get("mic"):
                tag(canvas, NAMES.get(character, character), "DRAMATIZED", row_y=802, x=997)
        draw.amb_sound = (set_key, extra, start)
        draw.vignette = .35
        return draw
    if actor and not (item.get("mic") or item.get("crowd")):
        return shots.closeup(set_key, actor, focus=(960, 540), overlay=overlay, t0=start, blur=7, zoom=1.17, amb=extra)
    return shots.wide(set_key, crowd, (actor,) if actor else (), overlay=overlay, t0=start, amb=extra)


def make_draw(item, tl, line, start, mouths):
    kind = item["kind"]
    if kind == "scene":
        return make_scene(item, tl, line, start, mouths)
    if kind in {"chair", "witness"}:
        return make_hero(item, start)
    if kind in {"paper", "trade", "folder", "dates"}:
        return shots.wide(SETS["desk"], overlay=desk_visual(item), t0=start, amb=AMBIENT["desk"])
    overlay = graphic_visual(item)
    if kind in {"market", "revenue", "comparison", "investment", "value"}:
        place = "markets" if kind in {"market", "value", "investment"} else "office"
        return shots.wide(SETS[place], overlay=overlay, t0=start, amb=AMBIENT[place])
    if kind == "positions":
        return shots.wide(SETS["office"], overlay=overlay, t0=start, amb=AMBIENT["office"])
    return shots.plain(overlay)


def shot_record(item, name, draw, start, end, line_id=None):
    kind = item["kind"]
    if kind == "scene":
        zoom = (1.0, 1.035) if item.get("cast") else (1.01, 1.09)
    elif kind in {"chair", "witness"}:
        zoom = (1.16, 1.26) if item.get("tight") else (1.01, 1.07)
    elif kind in {"paper", "trade", "folder", "dates"}:
        zoom = (1.11, 1.15) if item.get("tight") else (1.0, 1.055)
    else:
        zoom = (1.0, 1.018)
    effect = {"folder": "paper", "paper": "paper", "dates": "pop"}.get(kind)
    audio_cues = [(0.05, effect)] if effect else []
    if kind == "market" or item.get("headline"):
        duration = COUNTER_DURATION if kind == "market" else REVENUE_COUNTER_DURATION
        audio_cues.extend(((0, "counter_ticks", duration), (duration, "ding")))
    record = dict(name=name, draw=draw, dur=end - start, zoom=zoom,
                  focus=(960, 540), description=item["label"], source_line=line_id, sfx=audio_cues)
    if kind == "quote" and line_id:
        record["typing"] = (QUOTE, QUOTE_DURATION)
    if kind == "vote":
        record["music_drop"] = LINE_HOLDS[line_id]
    return record


def build(tl):
    assert list(PLAN) == [line["id"] for line in tl.lines]
    tl.caption_cards = {"n030"}
    tl.min_caption_seconds = .9
    ambience.enable()
    timing_path = Path(__file__).with_name("voices") / "word-cues.json"
    words_by_line = json.loads(timing_path.read_text()) if timing_path.exists() else {}
    mouths = tl.mouths()
    result = []
    cursor = 0.0
    events = iter(tl.events)
    event = next(events, None)

    def add_event(e, next_line):
        kind = e["kind"]
        start, end = e["t0"], e["t1"]
        if kind == "chapter":
            prep = dict(kind="scene", place="office" if e["n"] < 3 else "news", label=e["title"])
            background = make_draw(prep, tl, next_line, start, mouths)
            def draw(canvas, t):
                background(canvas, t)
                widgets.chapter_fade(canvas, e["n"], e["title"], t / (end - start))
            draw.amb_sound = getattr(background, "amb_sound", None)
            result.append(shot_record(prep, f"chapter{e['n']}", draw, start, end + .3))
        elif kind == "title":
            show = shots.card("title", end - start, title="THE NVIDIA FILES", gold_word="NVIDIA", sub="PART 3")
            result.append(shot_record(dict(kind="quote", label="The Nvidia Files · Part 3"), "title", show, start, end + .3))
        elif kind == "outro" and end > start:
            prep = dict(kind="witness", tight=True, label="Closing microphone hold")
            record = shot_record(prep, kind, make_draw(prep, tl, next_line, start, mouths), start, end)
            # Match the last framing of n071 so the hold continues without a jump.
            closing_zoom = result[-1]["zoom"][1]
            record["zoom"] = (closing_zoom, closing_zoom)
            result.append(record)
        elif kind == "endscreen" and end > start:
            artwork = Path(__file__).with_name("assets") / "end_screen_case_file.png"
            case_file = skia.Image.open(str(artwork))

            def draw(canvas, t):
                canvas.drawImage(case_file, 0, 0)

            result.append(dict(name=kind, draw=draw, dur=end - start, zoom=(1, 1),
                               description="Case File · Part 2 and Dirty Dollar subscribe",
                               source_line=None, sfx=[]))

    for idx, line in enumerate(tl.lines):
        lid = line["id"]
        line_start = tl.start(lid)
        while event and event["t0"] < line_start:
            add_event(event, line)
            cursor = event["t1"] + (.3 if event["kind"] in {"title", "chapter"} else 0)
            event = next(events, None)
        next_start = tl.start(tl.lines[idx + 1]["id"]) if idx + 1 < len(tl.lines) else tl.total
        if event:
            next_start = min(next_start, event["t0"])
        entries = PLAN[lid]
        offsets = cue_offsets(line, entries, tl.cues[lid][1], words_by_line.get(lid, []))
        boundaries = [cursor] + [line_start + offset for offset in offsets[1:]] + [next_start]
        for i, (item, a, b) in enumerate(zip(entries, boundaries, boundaries[1:])):
            name = lid if i == 0 else f"{lid}{chr(97 + i)}"
            draw = make_draw(item, tl, line, a, mouths)
            record = shot_record(item, name, draw, a, b, lid)
            if record["dur"] <= 0:
                raise ValueError(f"Non-positive shot duration for {name}")
            result.append(record)
        cursor = next_start
    while event:
        add_event(event, tl.lines[-1])
        event = next(events, None)
    if not math.isclose(sum(item["dur"] for item in result), tl.total, abs_tol=.001):
        raise ValueError("Shot timing does not cover the full timeline")
    return result
