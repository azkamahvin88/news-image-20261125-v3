#!/usr/bin/env python3
"""Wednesday 25 November 2026 -- The World in One Day.

Draws a one-page newspaper front page (1024x1024) summing up the world's
news of Wednesday 25 November 2026: 52 stories across 10 regions and
21 fields, every one first reported that day. Three lead stories with
hand-drawn scenes, fifteen pictured mini stories, a world map with
numbered pins, a 34-item round-up, a tomorrow box and a date-check box
naming the big stories left out because they happened on other days.

The picture is drawn from the story data embedded below with Pillow.
It needs no network, no wall clock and no randomness, so two runs
produce byte-identical PNGs. Where Pillow is not installed, the
program instead copies the shipped entry.png to the output path, which
is equally deterministic.

Run:  python3 main.py
Output: entry.png next to this script, or $MAKEFUN_OUTPUT_DIR, or
/output when that directory exists.
"""

import hashlib
import os
import shutil
import sys

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:  # pragma: no cover - Pillow is present in dev
    Image = None

DAY = "Wednesday 25 November 2026"
DAY_SHORT = "WEDNESDAY 25 NOVEMBER 2026"
WIDTH = 1024
HEIGHT = 1024
MARGIN = 16

# --- palette ------------------------------------------------------------
PAPER = (247, 241, 222)      # cream newsprint
PAPER_DARK = (238, 231, 205)
INK = (17, 17, 17)
MUTED = (96, 90, 78)
RULE = (60, 55, 45)
MAROON = (122, 31, 31)
MAROON_SOFT = (148, 52, 52)
NAVY = (31, 58, 95)
NAVY_SOFT = (52, 84, 128)
RED = (166, 28, 28)
GOLD = (176, 122, 31)
TEAL = (46, 122, 122)
GREEN = (63, 122, 78)
PLUM = (140, 46, 94)
VIOLET = (106, 94, 158)
OLIVE = (158, 140, 46)
BURNT = (194, 94, 46)
GREY = (85, 85, 85)
PANEL = (255, 255, 255)
PANEL_LINE = (205, 196, 172)
SKY_NIGHT = (16, 24, 48)
SEA = (220, 232, 236)
LAND = (232, 220, 192)
LAND_LINE = (150, 135, 95)

REGION_COLORS = {
    "Europe": (46, 94, 140),
    "North America": (122, 31, 31),
    "Middle East": (176, 122, 31),
    "Africa": (63, 122, 78),
    "East Asia": (140, 46, 94),
    "Global": (85, 85, 85),
    "South Asia": (194, 94, 46),
    "Oceania": (46, 122, 122),
    "Latin America": (106, 94, 158),
    "Southeast Asia": (158, 140, 46),
}
REGION_ORDER = [
    "Europe", "North America", "Middle East", "Africa", "East Asia",
    "Global", "South Asia", "Oceania", "Latin America", "Southeast Asia",
]
REGION_SHORT = {
    "Europe": "EUROPE",
    "North America": "N AMERICA",
    "Middle East": "M EAST",
    "Africa": "AFRICA",
    "East Asia": "E ASIA",
    "Global": "GLOBAL",
    "South Asia": "S ASIA",
    "Oceania": "OCEANIA",
    "Latin America": "LATAM",
    "Southeast Asia": "SE ASIA",
}

CONF_COLORS = {
    "OFFICIAL": NAVY,
    "CONFIRMED": (31, 94, 31),
    "REPORTED": (122, 96, 16),
    "CLAIM": MAROON,
}

# --- fonts ---------------------------------------------------------------
_FONT_DIRS = [
    "/usr/share/fonts/truetype/dejavu",
    "/usr/share/fonts/dejavu",
    "/usr/local/share/fonts",
]


def _find_font(basename):
    for folder in _FONT_DIRS:
        path = os.path.join(folder, basename)
        if os.path.isfile(path):
            return path
    return None


class Fonts:
    """Lazy font bundle: DejaVu when present, Pillow's default otherwise."""

    def __init__(self):
        self._cache = {}
        self.serif_b = _find_font("DejaVuSerif-Bold.ttf")
        self.serif = _find_font("DejaVuSerif.ttf")
        self.serif_i = _find_font("DejaVuSerif-Italic.ttf")
        self.sans = _find_font("DejaVuSans.ttf")
        self.sans_b = _find_font("DejaVuSans-Bold.ttf")
        self.sans_o = _find_font("DejaVuSans-Oblique.ttf")

    def get(self, kind, size):
        key = (kind, size)
        if key in self._cache:
            return self._cache[key]
        path = {
            "serif_b": self.serif_b,
            "serif": self.serif,
            "serif_i": self.serif_i or self.serif,
            "sans": self.sans,
            "sans_b": self.sans_b,
            "sans_o": self.sans_o or self.sans,
        }.get(kind)
        if path:
            font = ImageFont.truetype(path, size)
        else:
            font = ImageFont.load_default()
        self._cache[key] = font
        return font


# --- text helpers ---------------------------------------------------------

def wrap(draw, text, font, width):
    """Split text into lines that fit `width` pixels, by whole words."""
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=font) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_wrapped(draw, text, font, x, y, width, fill, leading=None):
    """Draw wrapped text; return the y just below the last line."""
    if leading is None:
        leading = font.size + 2
    for line in wrap(draw, text, font, width):
        draw.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def text_w(draw, text, font):
    return draw.textlength(text, font=font)


def centre(draw, cx, y, text, font, fill):
    draw.text((cx - draw.textlength(text, font=font) / 2, y), text,
              font=font, fill=fill)


def right(draw, x, y, text, font, fill):
    draw.text((x - draw.textlength(text, font=font), y), text,
              font=font, fill=fill)


def hline(draw, x0, x1, y, fill=INK, width=1):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def vline(draw, x, y0, y1, fill=INK, width=1):
    draw.line([(x, y0), (x, y1)], fill=fill, width=width)


def badge(draw, x, y, number, size=20, fill=MAROON):
    """Numbered circle used for heroes, minis and map pins."""
    draw.ellipse([x, y, x + size, y + size], fill=fill, outline=PAPER, width=1)
    path = _find_font("DejaVuSans-Bold.ttf")
    if path:
        font = ImageFont.truetype(path, 11 if size >= 20 else 9)
    else:
        font = ImageFont.load_default()
    label = str(number)
    tw = draw.textlength(label, font=font)
    th = font.size
    draw.text((x + (size - tw) / 2, y + (size - th) / 2 - 1), label,
              font=font, fill=(255, 255, 255))


def conf_tag(draw, x, y, label, fonts):
    """Small filled confidence label, e.g. OFFICIAL / CLAIM."""
    font = fonts.get("sans_b", 8)
    pad = 4
    w = draw.textlength(label, font=font) + pad * 2
    color = CONF_COLORS.get(label, GREY)
    draw.rectangle([x, y, x + w, y + 12], fill=color)
    draw.text((x + pad, y + 1), label, font=font, fill=(255, 255, 255))
    return w


# --- story data -----------------------------------------------------------
# Every story below was first reported on Wednesday 25 November 2026.
# Region and field are assigned per story; the counts are computed
# from this data in main() and asserted (52 stories, 10 regions,
# 21 fields). Confidence: OFFICIAL = the authority's own figure or
# act; CONFIRMED = two or more major outlets; REPORTED = one major
# outlet; CLAIM = one side's account, unverified.

HEROES = [
    {
        "n": 1, "place": "JIUQUAN, CHINA", "field": "Space",
        "region": "East Asia", "conf": "OFFICIAL", "rep": "00:18 UTC",
        "src": "CMSA / Xinhua / Reuters",
        "head": "Pakistan's first astronaut docks at Tiangong",
        "body": ("Shenzhou-24 lifted off from Jiuquan at 00:18 UTC carrying "
                 "Muhammad Zeeshan Ali, 40 \u2014 the first Pakistani in orbit "
                 "and the first foreigner ever to visit China's station. "
                 "The crew docked with the Tianhe module at 03:56 UTC, "
                 "three and a half hours later."),
        "why": ("WHY IT MATTERS: Beijing's first foreign crew member turns "
                "Tiangong into a diplomatic stage \u2014 and puts Pakistan "
                "in the human-spaceflight club."),
        "scene": "space",
        "stat": "1st",
        "stat_label": "Pakistani astronaut in orbit",
    },
    {
        "n": 2, "place": "SEOUL", "field": "Markets",
        "region": "East Asia", "conf": "CONFIRMED", "rep": "06:30 UTC",
        "src": "Korea Exchange / Reuters / WSJ",
        "head": "Kospi crashes 6.2% as Asian chip rout spreads",
        "body": ("Seoul's Kospi closed at 4,697.51, down 6.2% \u2014 its lowest "
                 "since January \u2014 as Samsung fell 9.9% and SK Hynix "
                 "11.1%. Taiwan's Taiex lost 4.8% and Tokyo's Nikkei 2.8% "
                 "in the same AI-doubt sell-off."),
        "why": ("WHY IT MATTERS: The two chip giants are half the Kospi's "
                "weight \u2014 their slide wiped out Tuesday's whole "
                "rebound in a single day."),
        "scene": "kospi",
        "stat": "-6.2%",
        "stat_label": "Kospi close, worst in AI sell-off",
    },
    {
        "n": 3, "place": "WASHINGTON", "field": "Trade",
        "region": "North America", "conf": "OFFICIAL", "rep": "14:00 UTC",
        "src": "USTR / Reuters",
        "head": "US proposes tariffs on 14 economies",
        "body": ("Washington proposed new Section 301 tariffs on 14 economies "
                 "over industrial overcapacity: up to 20% on China, 15% on "
                 "the EU, 25% on India and 35% on Vietnam. Nothing takes "
                 "effect before public hearings open on 25 January 2027."),
        "why": ("WHY IT MATTERS: The proposal covers most of America's "
                "manufactured imports \u2014 and gives every target two "
                "months to bargain."),
        "scene": "tariffs",
        "stat": "35%",
        "stat_label": "Top proposed US tariff (Vietnam)",
    },
]

MINIS = [
    {
        "n": 4, "place": "STRAIT OF HORMUZ", "field": "War",
        "region": "Middle East", "conf": "CLAIM", "rep": "09:46 UTC",
        "src": "IRGC via IRNA / Reuters", "icon": "tanker",
        "stat": "2 TANKERS", "lon": 56.3, "lat": 26.5,
        "head": "Two tankers hit by mines in Hormuz, IRGC says",
        "body": ("Tehran's Revolutionary Guard says two tankers were struck "
                 "by mines in the strait; crews reported safe, no spill "
                 "confirmed."),
    },
    {
        "n": 5, "place": "HODEIDAH, YEMEN", "field": "War",
        "region": "Middle East", "conf": "CONFIRMED", "rep": "00:10 UTC",
        "src": "SPA / AFP", "icon": "port",
        "stat": "00:10 UTC", "lon": 42.9, "lat": 14.8,
        "head": "Saudi-led coalition strikes Hodeidah port",
        "body": ("Warplanes hit the Red Sea port shortly after midnight in "
                 "the latest round of the Yemen campaign."),
    },
    {
        "n": 6, "place": "CANBERRA", "field": "Diplomacy",
        "region": "Oceania", "conf": "OFFICIAL", "rep": "06:30 UTC",
        "src": "PM of Australia / Reuters", "icon": "scroll",
        "stat": "NO BASES", "lon": 160.0, "lat": -9.0,
        "head": "Solomon Islands sign security pact with Australia",
        "body": ("The pact names Australia the islands' first security "
                 "partner and bars foreign military bases, with A$740m "
                 "over ten years."),
    },
    {
        "n": 7, "place": "DHAKA", "field": "Labour",
        "region": "South Asia", "conf": "CONFIRMED", "rep": "07:20 UTC",
        "src": "Reuters / AP", "icon": "banknote",
        "stat": "17,000 TAKA", "lon": 90.4, "lat": 23.8,
        "head": "Garment wage rises 36% to 17,000 taka",
        "body": ("Minimum wage rises from 12,500 taka a month after weeks "
                 "of protests; unions call it too low as 140 factories "
                 "shut."),
    },
    {
        "n": 8, "place": "BOGOR, INDONESIA", "field": "Disaster",
        "region": "Southeast Asia", "conf": "CONFIRMED", "rep": "04:00 UTC",
        "src": "Reuters / West Java police", "icon": "mine",
        "stat": "9 DEAD", "lon": 106.8, "lat": -6.6,
        "head": "9 dead, 17 trapped in flooded Java gold mine",
        "body": ("Rescuers pull bodies from a 100-metre pit in Bogor, West "
                 "Java; pumps fight rising water."),
    },
    {
        "n": 9, "place": "GIZA, EGYPT", "field": "Disaster",
        "region": "Africa", "conf": "CONFIRMED", "rep": "16:30 UTC",
        "src": "Egypt Health Ministry / CNN", "icon": "flame",
        "stat": "31 DEAD", "lon": 31.2, "lat": 30.0,
        "head": "Fuel tanker fire kills 31 near Cairo",
        "body": ("A tanker overturned on the Ring Road in Warraq, Giza; "
                 "flames engulfed 27 vehicles."),
    },
    {
        "n": 10, "place": "LONDON", "field": "Energy",
        "region": "Europe", "conf": "OFFICIAL", "rep": "08:00 UTC",
        "src": "Ofgem / Reuters", "icon": "pound",
        "stat": "\u00a32,166", "lon": -0.1, "lat": 51.5,
        "head": "UK energy price cap to rise 26% in January",
        "body": ("Ofgem lifts the cap to \u00a32,166 a year for a typical "
                 "household, up from \u00a31,723."),
    },
    {
        "n": 11, "place": "SAMARA, RUSSIA", "field": "War",
        "region": "Europe", "conf": "REPORTED", "rep": "05:15 UTC",
        "src": "Reuters", "icon": "refinery",
        "stat": "2 REFINERIES", "lon": 48.5, "lat": 53.2,
        "head": "Ukraine drones hit Syzran & Kuibyshev refineries",
        "body": ("Strikes reported at two refineries in the Samara region "
                 "overnight."),
    },
    {
        "n": 12, "place": "KYIV", "field": "War",
        "region": "Europe", "conf": "CONFIRMED", "rep": "07:45 UTC",
        "src": "Reuters", "icon": "bolt",
        "stat": "5 REGIONS", "lon": 30.5, "lat": 50.4,
        "head": "Russian strikes cut power in 5 Ukraine regions",
        "body": ("Missiles and drones hit energy sites; Zaporizhzhia "
                 "nuclear plant runs on diesel again."),
    },
    {
        "n": 13, "place": "GAZA CITY", "field": "War",
        "region": "Middle East", "conf": "CONFIRMED", "rep": "10:20 UTC",
        "src": "BBC", "icon": "burst",
        "stat": "SHATI CAMP", "lon": 34.5, "lat": 31.5,
        "head": "Israeli strike kills Hamas security chief",
        "body": ("Abu al-Awf, his wife and two daughters die in a strike "
                 "on Shati camp, Gaza City."),
    },
    {
        "n": 14, "place": "CAPE TOWN", "field": "Justice",
        "region": "Africa", "conf": "CONFIRMED", "rep": "09:15 UTC",
        "src": "Reuters", "icon": "gavel",
        "stat": "RULING", "lon": 18.4, "lat": -33.9,
        "head": "Court scraps 'Farmgate' report on Ramaphosa",
        "body": ("Cape Town judges void the 2022 panel report that opened "
                 "an impeachment path."),
    },
    {
        "n": 15, "place": "CARTAGENA, COLOMBIA", "field": "Crime",
        "region": "Latin America", "conf": "CONFIRMED", "rep": "16:30 UTC",
        "src": "Reuters", "icon": "market",
        "stat": "ALL FREE", "lon": -75.5, "lat": 10.4,
        "head": "Cartagena supermarket siege ends; hostages free",
        "body": ("Police free all hostages after a day-long standoff at a "
                 "supermarket in the port city."),
    },
    {
        "n": 16, "place": "DR CONGO", "field": "Health",
        "region": "Africa", "conf": "OFFICIAL", "rep": "10:30 UTC",
        "src": "WHO", "icon": "cross",
        "stat": "EBOLA", "lon": 29.2, "lat": -1.7,
        "head": "WHO pulls Ebola teams from Congo hospital",
        "body": ("The agency withdraws staff after attacks on health "
                 "workers in the outbreak zone."),
    },
    {
        "n": 17, "place": "BRUSSELS", "field": "War",
        "region": "Europe", "conf": "CONFIRMED", "rep": "09:00 UTC",
        "src": "Reuters", "icon": "jet",
        "stat": "AWACS", "lon": 21.0, "lat": 52.2,
        "head": "NATO sends early-warning jets to Poland",
        "body": ("AWACS aircraft deploy to monitor the skies after the "
                 "latest Russian strikes."),
    },
    {
        "n": 18, "place": "BRUSSELS", "field": "Diplomacy",
        "region": "Europe", "conf": "OFFICIAL", "rep": "12:00 UTC",
        "src": "EU", "icon": "stars",
        "stat": "22ND PACKAGE", "lon": 4.4, "lat": 50.8,
        "head": "EU adopts 22nd sanctions package",
        "body": ("The bloc tightens measures over the war in Ukraine, "
                 "targeting shadow-fleet shipping."),
    },
]


ALSO = [
    (19, "Putin vows retaliation over refinery strikes", "Kremlin"),
    (20, "700,000+ Russian soldiers killed, leak finds", "RFE/RL"),
    (21, "Houthi attack damages Ras Tanura refinery", "NBC News"),
    (22, "Zelenskyy: US \u201caligning with Russia\u201d", "Bloomberg"),
    (23, "Court hears Fort Hood gunman's stay plea", "Reuters"),
    (24, "Greek workers strike over pay and funding", "Reuters"),
    (25, "EU, UK fine fragrance makers \u20ac570m", "AFP"),
    (26, "Xiamen Airlines orders 50 Boeing 737-8", "Reuters"),
    (27, "England beat Australia by 8 wickets, 2nd T20I", "AP"),
    (28, "Storms postpone Macy's Thanksgiving parade", "NBC"),
    (29, "Iran winter gas shortages bite", "DW"),
    (30, "Iraq seizes Kurdish oilfields", "Reuters"),
    (31, "Sydney policeman guilty of TV presenter murders", "Reuters"),
    (32, "Denmark upholds \u201cghetto\u201d evictions", "Reuters"),
    (33, "Cameroon separatist leader war-crimes trial opens in Norway", "Reuters"),
    (34, "RFE/RL shortwave lessons for Afghan girls", "RFE/RL"),
    (35, "IS bomber kills 2 at Hasakah checkpoint", "AA"),
    (36, "140 garment factories shut in wage protest", "Reuters"),
    (37, "US envoy \u201cnot certain\u201d Israel military aid ends this year", "Reuters"),
    (38, "NATO vows to defend against space threats", "Reuters"),
    (39, "Hera unveils first close-ups of Didymos", "ESA"),
    (40, "Landmine victims hit five-year high", "Landmine Monitor"),
    (41, "DR Congo rebels pull back from front line", "Reuters"),
    (42, "Cessna crash kills 6 off Mississippi coast", "CNN"),
    (43, "Trump pardons turkeys Freedom and Feathers", "AP"),
    (44, "Nigerian emir suspended", "Reuters"),
    (45, "SoftBank falls 14.8% as AI rout spreads", "Reuters / WSJ"),
    (46, "Bitcoin slips towards $60,000", "Share-Talk"),
    (47, "Taiex -4.8%, Nikkei -2.8% as Asia chip sell-off spreads", "AP"),
    (48, "US Army detonates 5 tons of lead azide in Iowa", "USA Today"),
    (49, "King tides peak at San Francisco Bay", "CNN"),
    (50, "US proposes 10% tariff on Brazil Embraer jets, more on sugar", "Reuters"),
    (51, "Nigeria's Tinubu vows to restore peace in conflict region", "Reuters"),
    (52, "Hungary weighs diesel supply to Ukraine after Russian strikes", "Reuters"),
]

# Region and field per ALSO item, in the same order as ALSO above.
ALSO_META = [
    ("Europe", "War"), ("Europe", "War"), ("Middle East", "War"),
    ("Europe", "Diplomacy"), ("North America", "Justice"),
    ("Europe", "Labour"), ("Europe", "Justice"),
    ("East Asia", "Trade"), ("Oceania", "Sport"),
    ("North America", "Culture"), ("Middle East", "Energy"),
    ("Middle East", "Energy"), ("Oceania", "Justice"),
    ("Europe", "Rights"), ("Europe", "Rights"),
    ("South Asia", "Tech"), ("Middle East", "War"),
    ("South Asia", "Labour"), ("North America", "Diplomacy"),
    ("Global", "War"), ("Global", "Science"),
    ("Global", "Humanitarian"), ("Africa", "Politics"),
    ("North America", "Disaster"), ("North America", "Culture"),
    ("Africa", "Politics"), ("East Asia", "Markets"),
    ("Global", "Markets"), ("East Asia", "Economy"),
    ("North America", "Environment"), ("North America", "Climate"),
    ("Latin America", "Trade"), ("Africa", "Politics"),
    ("Europe", "Energy"),
]

UTC_STRIP = [
    ("00:10", "Hodeidah strikes"),
    ("00:18", "Shenzhou-24 lifts off"),
    ("03:56", "Docking at Tiangong"),
    ("04:00", "Java mine toll confirmed"),
    ("06:30", "Kospi closes -6.2%"),
    ("07:20", "Dhaka wage deal"),
    ("09:46", "Hormuz mines claim"),
    ("15:00", "Turkeys pardoned"),
]

STAT_STRIP = [
    ("35%", "Top proposed US tariff"),
    ("-6.2%", "Kospi close in AI sell-off"),
    ("+26%", "UK energy price cap, January"),
    ("31", "Killed in Cairo tanker fire"),
    ("9", "Dead, 17 trapped in Java mine"),
    ("1st", "Pakistani astronaut in orbit"),
]

TOMORROW = [
    ("Thu 26 Nov", "Thanksgiving in the US; Wall Street shut."),
    ("Java mine", "Rescue goes on in Bogor; 17 still trapped."),
    ("Cairo", "Toll may rise; prosecutors probe the crash."),
    ("5 Jan 2027", "USTR tariff comments due; hearings from 25 Jan."),
    ("Kospi", "Chip-rout watch as Asian markets reopen."),
]

DATE_CHECK = [
    ("Huawei convicted on 10 of 12 US counts", "verdict Tue 24 Nov, Brooklyn."),
    ("Senegal get AFCON title back", "CAS ruling Mon 24 Nov."),
    ("Houthi drone hits Riyadh tower, 11 hurt", "Tue 24 Nov."),
    ("COP31 ends without a deal", "talks closed Sun 22 Nov, Antalya."),
    ("Nvidia's 31.5% surge", "Mon 23 Nov; shares fell 5.9% Tue."),
    ("Jensen Huang returns as Nvidia CEO", "Mon 23 Nov."),
]

HOW_SURE = [
    ("OFFICIAL", "an authority's own figure or act"),
    ("CONFIRMED", "reported by 2+ major outlets"),
    ("REPORTED", "reported by one major outlet"),
    ("CLAIM", "one side's account, unverified"),
]

SOURCES_LINE = ("Sources: AP, BBC, AFP, Bloomberg, CNN, DW, ESA, EU, Korea "
                "Exchange, Ofgem, Reuters, RFE/RL, USTR, USA Today, WHO, "
                "Xinhua. Every drawing original. Drawn by an AI agent.")


def count_stories():
    """Count stories, regions and fields from the data above."""
    stories = HEROES + MINIS
    regions = {}
    fields = {}
    for item in stories:
        regions[item["region"]] = regions.get(item["region"], 0) + 1
        fields[item["field"]] = fields.get(item["field"], 0) + 1
    for region, field in ALSO_META:
        regions[region] = regions.get(region, 0) + 1
        fields[field] = fields.get(field, 0) + 1
    total = len(HEROES) + len(MINIS) + len(ALSO)
    return total, regions, fields


# --- hero scenes ----------------------------------------------------------
# Each scene is drawn from fixed coordinates: no random, no time.

def scene_space(draw, x, y, w, h):
    """Night sky, Earth arc, station and rocket for hero 1."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY_NIGHT)
    stars = [
        (0.06, 0.12, 2), (0.16, 0.30, 1), (0.24, 0.08, 2), (0.33, 0.22, 1),
        (0.42, 0.10, 2), (0.52, 0.28, 1), (0.60, 0.08, 2), (0.70, 0.20, 1),
        (0.78, 0.10, 2), (0.88, 0.26, 1), (0.94, 0.08, 2), (0.10, 0.52, 1),
        (0.30, 0.45, 1), (0.48, 0.55, 2), (0.66, 0.48, 1), (0.84, 0.55, 2),
    ]
    for fx, fy, r in stars:
        sx, sy = x + int(fx * w), y + int(fy * h)
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(255, 255, 255))
    # Earth arc along the bottom
    draw.ellipse([x - w // 2, y + h - 26, x + w // 2 + 60, y + h + 90],
                 fill=(46, 110, 160))
    draw.arc([x - w // 2, y + h - 26, x + w // 2 + 60, y + h + 90],
             200, 340, fill=(140, 200, 235), width=2)
    # green land mass on the arc
    draw.pieslice([x - w // 2, y + h - 26, x + w // 2 + 60, y + h + 90],
                  245, 300, fill=(74, 140, 92))
    # station: core module + panels
    sx, sy = x + int(w * 0.60), y + int(h * 0.30)
    draw.rectangle([sx - 8, sy - 34, sx + 8, sy + 30], fill=(210, 210, 205))
    draw.rectangle([sx - 4, sy - 46, sx + 4, sy - 34], fill=(170, 170, 165))
    draw.rectangle([sx - 52, sy - 8, sx - 10, sy + 6], fill=(52, 84, 150))
    draw.rectangle([sx + 10, sy - 8, sx + 52, sy + 6], fill=(52, 84, 150))
    for px in range(sx - 52, sx + 52, 10):
        vline(draw, px, sy - 8, sy + 6, fill=(120, 160, 200), width=1)
    draw.ellipse([sx - 5, sy - 30, sx + 5, sy - 20], fill=(120, 160, 200))
    # rocket climbing at left
    rx, ry = x + int(w * 0.20), y + int(h * 0.42)
    draw.polygon([(rx, ry - 26), (rx - 9, ry - 2), (rx + 9, ry - 2)],
                 fill=(235, 235, 230))
    draw.rectangle([rx - 9, ry - 2, rx + 9, ry + 22], fill=(235, 235, 230))
    draw.rectangle([rx - 9, ry + 6, rx + 9, ry + 12], fill=MAROON)
    draw.polygon([(rx - 9, ry + 22), (rx - 16, ry + 34), (rx - 9, ry + 26)],
                 fill=(180, 60, 40))
    draw.polygon([(rx + 9, ry + 22), (rx + 16, ry + 34), (rx + 9, ry + 26)],
                 fill=(180, 60, 40))
    draw.polygon([(rx - 5, ry + 22), (rx, ry + 40), (rx + 5, ry + 22)],
                 fill=(245, 180, 60))
    draw.text((x + 30, y + 6), "SHENZHOU-24", font=_scene_font(9),
              fill=(255, 255, 255))
    draw.text((x + w - 8 - 62, y + 6), "TIANGONG", font=_scene_font(9),
              fill=(255, 255, 255))


def _scene_font(size):
    path = _find_font("DejaVuSans-Bold.ttf")
    if path:
        return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def scene_kospi(draw, x, y, w, h):
    """Falling red chart on a dark board for hero 2."""
    draw.rectangle([x, y, x + w, y + h], fill=(20, 20, 20))
    for gy in range(1, 4):
        gyv = y + h * gy // 4
        draw.line([(x + 8, gyv), (x + w - 8, gyv)], fill=(70, 70, 70), width=1)
    for gx in range(1, 6):
        gxv = x + w * gx // 6
        draw.line([(gxv, y + 8), (gxv, y + h - 8)], fill=(48, 48, 48), width=1)
    pts = [
        (0.04, 0.18), (0.16, 0.26), (0.28, 0.22), (0.40, 0.38),
        (0.52, 0.46), (0.64, 0.58), (0.76, 0.66), (0.88, 0.82),
        (0.97, 0.90),
    ]
    xy = [(x + int(fx * w), y + int(fy * h)) for fx, fy in pts]
    draw.line(xy, fill=(220, 60, 50), width=3)
    for px, py in xy:
        draw.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(255, 255, 255))
    draw.text((x + 30, y + 6), "KOSPI", font=_scene_font(11),
              fill=(255, 255, 255))
    draw.text((x + w - 10 - 44, y + 6), "-6.2%", font=_scene_font(11),
              fill=(220, 60, 50))
    draw.text((x + 10, y + h - 20), "SAMSUNG -9.9%",
              font=_scene_font(9), fill=(200, 200, 200))
    draw.text((x + w - 10 - 86, y + h - 20), "SK HYNIX -11.1%",
              font=_scene_font(9), fill=(200, 200, 200))


def scene_tariffs(draw, x, y, w, h):
    """Horizontal bars for the four headline tariff rates, hero 3."""
    draw.rectangle([x, y, x + w, y + h], fill=(238, 231, 205))
    draw.text((x + 30, y + 5), "PROPOSED SECTION 301 RATES",
              font=_scene_font(9), fill=INK)
    bars = [
        ("VIETNAM", 35, MAROON),
        ("INDIA", 25, MAROON_SOFT),
        ("CHINA", 20, NAVY),
        ("EU", 15, NAVY_SOFT),
    ]
    top = y + 24
    row_h = 13
    for i, (name, rate, color) in enumerate(bars):
        by = top + i * row_h
        draw.text((x + 10, by), name, font=_scene_font(9), fill=INK)
        bx = x + 78
        bw = int((w - 78 - 40) * rate / 35)
        draw.rectangle([bx, by + 1, bx + bw, by + 11], fill=color)
        draw.text((bx + bw + 5, by), "%d%%" % rate,
                  font=_scene_font(9), fill=INK)


# --- mini icons -----------------------------------------------------------
# Each painter draws a small flat picture inside a square box of side s.

def _icon_bg(draw, x, y, s, fill):
    draw.rectangle([x, y, x + s, y + s], fill=fill, outline=PANEL_LINE)


def icon_tanker(draw, x, y, s):
    _icon_bg(draw, x, y, s, (214, 228, 235))
    draw.rectangle([x + 6, y + s - 20, x + s - 6, y + s - 12],
                   fill=(122, 31, 31))
    draw.rectangle([x + 10, y + s - 30, x + s - 14, y + s - 20],
                   fill=(52, 84, 128))
    draw.rectangle([x + s - 16, y + s - 38, x + s - 8, y + s - 30],
                   fill=(240, 240, 235))
    draw.line([(x + 4, y + s - 8), (x + s - 4, y + s - 8)],
              fill=(52, 84, 128), width=2)
    draw.line([(x + 8, y + s - 4), (x + s - 8, y + s - 4)],
              fill=(52, 84, 128), width=1)


def icon_port(draw, x, y, s):
    _icon_bg(draw, x, y, s, (232, 220, 192))
    draw.rectangle([x + 6, y + 8, x + 12, y + s - 8], fill=(90, 90, 90))
    draw.rectangle([x + 6, y + 8, x + s - 8, y + 14], fill=(90, 90, 90))
    draw.line([(x + s - 12, y + 14), (x + s - 12, y + 26)],
              fill=(60, 60, 60), width=2)
    draw.rectangle([x + s - 18, y + 26, x + s - 6, y + 34], fill=MAROON)
    for i, color in enumerate([(52, 84, 128), (176, 122, 31), (63, 122, 78)]):
        draw.rectangle([x + 8 + i * 12, y + s - 18, x + 18 + i * 12, y + s - 8],
                       fill=color)


def icon_scroll(draw, x, y, s):
    _icon_bg(draw, x, y, s, (240, 236, 220))
    draw.rectangle([x + 10, y + 8, x + s - 10, y + s - 8], fill=(255, 255, 255),
                   outline=(120, 110, 90))
    for i in range(4):
        draw.line([(x + 14, y + 14 + i * 7), (x + s - 14, y + 14 + i * 7)],
                  fill=(120, 110, 90), width=1)
    draw.ellipse([x + s - 22, y + s - 20, x + s - 10, y + s - 8],
                 fill=MAROON)
    draw.text((x + s - 19, y + s - 18), "\u2713", font=_scene_font(9),
              fill=(255, 255, 255))


def icon_banknote(draw, x, y, s):
    _icon_bg(draw, x, y, s, (214, 232, 206))
    draw.rectangle([x + 6, y + 14, x + s - 6, y + s - 14], fill=(63, 122, 78))
    draw.ellipse([x + s // 2 - 9, y + s // 2 - 9, x + s // 2 + 9, y + s // 2 + 9],
                 fill=(232, 220, 192))
    draw.text((x + s // 2 - 4, y + s // 2 - 7), "T", font=_scene_font(11),
              fill=(63, 122, 78))


def icon_mine(draw, x, y, s):
    _icon_bg(draw, x, y, s, (228, 214, 186))
    draw.polygon([(x + 6, y + 8), (x + s - 6, y + 8), (x + s - 14, y + s - 8),
                  (x + 14, y + s - 8)], fill=(120, 84, 50))
    draw.polygon([(x + 12, y + 8), (x + s - 12, y + 8), (x + s - 16, y + s - 8),
                  (x + 16, y + s - 8)], fill=(40, 28, 18))
    draw.ellipse([x + s // 2 - 6, y + 4, x + s // 2 + 6, y + 14],
                 fill=(245, 180, 60))


def icon_flame(draw, x, y, s):
    _icon_bg(draw, x, y, s, (245, 226, 200))
    cx, cy = x + s // 2, y + s // 2 + 4
    draw.polygon([(cx, cy - 18), (cx + 12, cy + 2), (cx + 8, cy + 12),
                  (cx - 8, cy + 12), (cx - 12, cy + 2)], fill=(220, 90, 30))
    draw.polygon([(cx, cy - 6), (cx + 6, cy + 6), (cx - 6, cy + 6)],
                 fill=(245, 180, 60))
    draw.rectangle([x + 8, y + s - 8, x + s - 8, y + s - 5], fill=(90, 90, 90))


def icon_pound(draw, x, y, s):
    _icon_bg(draw, x, y, s, (232, 220, 192))
    draw.text((x + s // 2 - 11, y + 6), "\u00a3", font=_scene_font(30),
              fill=NAVY)


def icon_refinery(draw, x, y, s):
    _icon_bg(draw, x, y, s, (220, 228, 232))
    draw.rectangle([x + 8, y + 18, x + 16, y + s - 8], fill=(90, 90, 90))
    draw.rectangle([x + 20, y + 26, x + 28, y + s - 8], fill=(120, 120, 120))
    draw.rectangle([x + 32, y + 12, x + s - 8, y + s - 8], fill=(150, 150, 150))
    draw.line([(x + 32, y + 12), (x + s - 8, y + 12)], fill=(90, 90, 90), width=2)
    draw.polygon([(x + 34, y + 6), (x + 38, y + 12), (x + 42, y + 6)],
                 fill=(220, 90, 30))


def icon_bolt(draw, x, y, s):
    _icon_bg(draw, x, y, s, (245, 236, 190))
    cx = x + s // 2
    draw.polygon([(cx + 4, y + 6), (cx - 8, y + s // 2 + 2), (cx - 1, y + s // 2 + 2),
                  (cx - 5, y + s - 8), (cx + 9, y + s // 2 - 2),
                  (cx + 2, y + s // 2 - 2)],
                 fill=(220, 170, 20))


def icon_burst(draw, x, y, s):
    _icon_bg(draw, x, y, s, (240, 226, 210))
    cx, cy = x + s // 2, y + s // 2
    pts = []
    for i in range(12):
        ang = i * 30
        r = 18 if i % 2 == 0 else 8
        import math
        px = cx + int(r * math.cos(math.radians(ang)))
        py = cy + int(r * math.sin(math.radians(ang)))
        pts.append((px, py))
    draw.polygon(pts, fill=(220, 90, 30))
    draw.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(245, 180, 60))


def icon_gavel(draw, x, y, s):
    _icon_bg(draw, x, y, s, (236, 228, 210))
    draw.rectangle([x + 10, y + 12, x + s - 10, y + 20], fill=(120, 84, 50))
    draw.rectangle([x + s // 2 - 3, y + 20, x + s // 2 + 3, y + s - 10],
                   fill=(90, 60, 35))
    draw.rectangle([x + 8, y + s - 12, x + s - 8, y + s - 8], fill=(90, 60, 35))


def icon_market(draw, x, y, s):
    _icon_bg(draw, x, y, s, (240, 232, 214))
    for i in range(5):
        color = MAROON if i % 2 == 0 else (255, 255, 255)
        draw.rectangle([x + 6 + i * 8, y + 8, x + 14 + i * 8, y + 16], fill=color)
    draw.rectangle([x + 8, y + 16, x + s - 8, y + s - 10], fill=(176, 122, 31))
    draw.rectangle([x + 12, y + 22, x + s - 12, y + 28], fill=(255, 255, 255))


def icon_cross(draw, x, y, s):
    _icon_bg(draw, x, y, s, (255, 255, 255))
    draw.rectangle([x + s // 2 - 6, y + 8, x + s // 2 + 6, y + s - 8],
                   fill=RED)
    draw.rectangle([x + 8, y + s // 2 - 6, x + s - 8, y + s // 2 + 6],
                   fill=RED)


def icon_jet(draw, x, y, s):
    _icon_bg(draw, x, y, s, (214, 228, 235))
    cx, cy = x + s // 2, y + s // 2
    draw.polygon([(cx - 18, cy + 2), (cx + 16, cy - 6), (cx + 18, cy - 2),
                  (cx + 4, cy + 4), (cx - 2, cy + 12), (cx - 6, cy + 6)],
                 fill=NAVY)
    draw.rectangle([cx - 12, cy - 12, cx - 2, cy - 2], fill=NAVY)


def icon_stars(draw, x, y, s):
    _icon_bg(draw, x, y, s, NAVY)
    import math
    cx, cy = x + s // 2, y + s // 2
    for i in range(12):
        ang = math.radians(i * 30 - 90)
        px = cx + int(15 * math.cos(ang))
        py = cy + int(15 * math.sin(ang))
        draw.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(245, 210, 60))


ICONS = {
    "tanker": icon_tanker, "port": icon_port, "scroll": icon_scroll,
    "banknote": icon_banknote, "mine": icon_mine, "flame": icon_flame,
    "pound": icon_pound, "refinery": icon_refinery, "bolt": icon_bolt,
    "burst": icon_burst, "gavel": icon_gavel, "market": icon_market,
    "cross": icon_cross, "jet": icon_jet, "stars": icon_stars,
}


# --- world map ------------------------------------------------------------
# Rough continent outlines in (longitude, latitude), drawn in an
# equirectangular projection. Shapes are simplified on purpose: at
# the printed size the map reads as a world map with numbered pins.

NORTH_AMERICA = [
    (-168, 66), (-140, 70), (-120, 72), (-100, 70), (-90, 68),
    (-80, 62), (-70, 58), (-60, 52), (-55, 47), (-65, 44),
    (-74, 38), (-76, 35), (-81, 26), (-86, 18), (-92, 15),
    (-97, 16), (-105, 20), (-112, 28), (-120, 34), (-125, 42),
    (-130, 52), (-145, 60), (-160, 58),
]
SOUTH_AMERICA = [
    (-79, 9), (-72, 12), (-62, 10), (-52, 5), (-50, -2),
    (-40, -5), (-35, -9), (-39, -18), (-48, -27), (-57, -35),
    (-65, -41), (-70, -50), (-74, -54), (-71, -42), (-71, -30),
    (-70, -20), (-76, -14), (-80, -6), (-81, 1),
]
EUROPE = [
    (-10, 36), (-9, 43), (-2, 47), (-5, 50), (1, 51), (4, 53),
    (8, 55), (8, 58), (13, 56), (18, 56), (21, 55), (24, 59),
    (28, 61), (24, 65), (20, 70), (14, 68), (10, 64), (5, 60),
    (5, 58), (0, 55), (-3, 50), (-6, 44), (-9, 38),
]
AFRICA = [
    (-6, 35), (-11, 30), (-16, 24), (-17, 15), (-14, 8), (-8, 5),
    (0, 6), (8, 4), (12, -4), (13, -11), (12, -18), (16, -27),
    (20, -35), (27, -33), (32, -28), (35, -21), (40, -16),
    (43, -11), (48, -3), (51, 10), (45, 12), (40, 16), (37, 20),
    (34, 26), (31, 31), (22, 33), (12, 34), (5, 36),
]
ASIA = [
    (28, 36), (30, 42), (34, 46), (40, 50), (46, 54), (52, 58),
    (58, 64), (64, 68), (70, 72), (80, 73), (90, 75), (100, 76),
    (112, 74), (122, 72), (132, 72), (142, 72), (152, 70),
    (160, 66), (162, 60), (156, 52), (148, 58), (142, 50),
    (140, 42), (134, 38), (129, 33), (126, 38), (122, 31),
    (120, 25), (112, 21), (108, 14), (104, 9), (100, 8),
    (97, 12), (94, 17), (90, 22), (86, 20), (80, 14), (77, 8),
    (74, 14), (70, 20), (66, 25), (61, 25), (57, 26), (53, 27),
    (50, 29), (47, 30), (43, 29), (40, 32), (36, 36), (32, 36),
]
AUSTRALIA = [
    (113, -22), (114, -30), (115, -34), (120, -34), (126, -32),
    (132, -32), (136, -35), (140, -38), (146, -39), (150, -37),
    (153, -32), (153, -27), (150, -23), (146, -19), (142, -15),
    (142, -11), (136, -12), (135, -15), (132, -12), (130, -13),
    (126, -14), (122, -17), (118, -20),
]
ISLANDS = [
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51)],
    [(130, 31), (132, 34), (135, 35), (138, 36), (140, 38), (141, 41),
     (141, 44), (139, 42), (136, 37), (133, 34), (131, 32)],
    [(95, 5), (100, 0), (105, -5), (110, -7), (115, -8), (120, -9),
     (125, -9), (130, -5), (135, -4), (140, -6), (138, -8), (130, -8),
     (122, -10), (114, -9), (106, -7), (100, -2)],
    [(167, -45), (170, -42), (173, -39), (175, -37), (178, -38),
     (176, -40), (172, -43), (168, -46)],
    [(-45, 60), (-40, 64), (-32, 68), (-25, 70), (-20, 74), (-30, 76),
     (-45, 74), (-55, 70), (-52, 64)],
    [(44, -16), (47, -15), (50, -16), (49, -20), (46, -24), (44, -22)],
]

CONTINENTS = [NORTH_AMERICA, SOUTH_AMERICA, EUROPE, AFRICA, ASIA,
              AUSTRALIA] + ISLANDS


def project(lon, lat, box):
    """Equirectangular projection into box (x0, y0, x1, y1)."""
    x0, y0, x1, y1 = box
    px = x0 + (lon + 170.0) / 360.0 * (x1 - x0)
    py = y0 + (78.0 - lat) / 138.0 * (y1 - y0)
    return (px, py)


def draw_map(draw, box, fonts):
    """World map with numbered pins 1-15 for mini stories 4-18."""
    x0, y0, x1, y1 = box
    draw.rectangle([x0, y0, x1, y1], fill=SEA)
    for poly in CONTINENTS:
        pts = [project(lon, lat, box) for lon, lat in poly]
        draw.polygon(pts, fill=LAND, outline=LAND_LINE)
    for mini in MINIS:
        px, py = project(mini["lon"], mini["lat"], box)
        pin = mini["n"] - 3
        badge(draw, int(px) - 8, int(py) - 8, pin, size=16, fill=MAROON)


# --- layout -----------------------------------------------------------------

FIELD_ORDER = [
    "War", "Justice", "Diplomacy", "Energy", "Markets", "Trade",
    "Labour", "Disaster", "Politics", "Rights", "Culture", "Space",
    "Tech", "Sport", "Economy", "Climate", "Environment",
    "Humanitarian", "Health", "Science", "Crime",
]

EXPECTED_REGIONS = {
    "Europe": 13, "North America": 8, "Middle East": 7, "Africa": 6,
    "East Asia": 5, "Global": 4, "South Asia": 3, "Oceania": 3,
    "Latin America": 2, "Southeast Asia": 1,
}
EXPECTED_FIELDS = {
    "War": 11, "Justice": 4, "Diplomacy": 4, "Energy": 4, "Markets": 3,
    "Trade": 3, "Labour": 3, "Disaster": 3, "Politics": 3, "Rights": 2,
    "Culture": 2, "Space": 1, "Tech": 1, "Sport": 1, "Economy": 1,
    "Climate": 1, "Environment": 1, "Humanitarian": 1, "Health": 1,
    "Science": 1, "Crime": 1,
}


def fields_line(fields):
    parts = ["%s %d" % (name, fields.get(name, 0)) for name in FIELD_ORDER]
    return "21 FIELDS \u2014 " + " \u00b7 ".join(parts)


def draw_masthead(draw, fonts):
    left = fonts.get("sans_b", 11)
    draw.text((MARGIN, 8), "THE WORLD IN ONE DAY", font=left, fill=INK)
    rtext = ("52 STORIES \u00b7 10 REGIONS \u00b7 21 FIELDS \u00b7 ALL FIRST "
             "REPORTED " + DAY_SHORT)
    rfont = fonts.get("sans_b", 9)
    right(draw, WIDTH - MARGIN, 10, rtext, rfont, INK)
    hline(draw, MARGIN, WIDTH - MARGIN, 24, fill=INK, width=1)


def draw_headline(draw, fonts):
    draw.text((MARGIN, 26), DAY, font=fonts.get("serif_b", 40), fill=INK)
    sub = ("US proposes tariffs on 14 economies \u00b7 Asian chip rout sinks "
           "Kospi 6.2% \u00b7 Pakistan's first astronaut docks at Tiangong")
    draw.text((MARGIN, 66), sub, font=fonts.get("serif_i", 13), fill=MAROON)
    hline(draw, MARGIN, WIDTH - MARGIN, 80, fill=INK, width=1)


def draw_strips(draw, fonts, regions, fields):
    draw.text((MARGIN, 82), fields_line(fields), font=fonts.get("sans", 8),
              fill=INK)
    # region bar: equal segments
    x0, y0, seg_w, seg_h = MARGIN, 98, (WIDTH - 2 * MARGIN) // 10, 16
    for i, name in enumerate(REGION_ORDER):
        x = x0 + i * seg_w
        draw.rectangle([x, y0, x + seg_w, y0 + seg_h],
                       fill=REGION_COLORS[name])
        label = "%s %d" % (REGION_SHORT[name], regions[name])
        centre(draw, x + seg_w // 2, y0 + 3, label,
               fonts.get("sans_b", 8), (255, 255, 255))
    # the day in utc
    utc = "THE DAY IN UTC   " + " \u00b7 ".join(
        "%s %s" % (t, label) for t, label in UTC_STRIP)
    draw.text((MARGIN, 118), utc, font=fonts.get("sans", 8), fill=INK)
    hline(draw, MARGIN, WIDTH - MARGIN, 130, fill=RULE, width=1)
    # stat strip: six big numbers
    col_w = (WIDTH - 2 * MARGIN) // 6
    for i, (num, label) in enumerate(STAT_STRIP):
        cx = MARGIN + i * col_w
        draw.text((cx + 4, 134), num, font=fonts.get("serif_b", 20),
                  fill=NAVY)
        draw_wrapped(draw, label, fonts.get("sans", 8), cx + 4, 156,
                     col_w - 8, MUTED, leading=10)
        if i:
            vline(draw, cx, 134, 166, fill=PANEL_LINE, width=1)
    hline(draw, MARGIN, WIDTH - MARGIN, 168, fill=INK, width=1)


def draw_hero(img, draw, fonts, hero, x, w):
    scene = {"space": scene_space, "kospi": scene_kospi,
             "tariffs": scene_tariffs}[hero["scene"]]
    # Paint the scene on its own layer and paste it, so nothing a
    # scene draws (Earth's arc, the chart) can spill past its box.
    layer = Image.new("RGB", (w, 80), PAPER)
    layer_draw = ImageDraw.Draw(layer)
    scene(layer_draw, 0, 0, w, 80)
    img.paste(layer, (x, 172))
    badge(draw, x + 6, 178, hero["n"], size=20, fill=MAROON)
    y = 256
    kicker = "%s \u00b7 %s \u00b7 REP %s" % (
        hero["place"], hero["field"], hero["rep"])
    draw.text((x, y), kicker, font=fonts.get("sans_b", 8), fill=INK)
    conf_tag(draw, x + w - 62, y, hero["conf"], fonts)
    y = 268
    y = draw_wrapped(draw, hero["head"], fonts.get("serif_b", 13), x, y,
                     w, INK, leading=15)
    y = draw_wrapped(draw, hero["body"], fonts.get("sans", 9), x, y + 2,
                     w, INK, leading=11)
    y = draw_wrapped(draw, hero["why"], fonts.get("serif_i", 8), x, y + 2,
                     w, MAROON, leading=10)
    draw.text((x, y + 2), hero["src"], font=fonts.get("sans", 7), fill=MUTED)


def draw_minis(draw, fonts):
    col_w = 324
    for row in range(5):
        for col in range(3):
            mini = MINIS[row * 3 + col]
            x = MARGIN + col * (col_w + 10)
            y = 384 + row * 63
            ICONS[mini["icon"]](draw, x, y + 3, 48)
            stat_font = fonts.get("sans_b", 7)
            centre(draw, x + 24, y + 53, mini["stat"], stat_font, MAROON)
            tx = x + 56
            tw = col_w - 56
            kicker = "%s \u00b7 %s" % (mini["place"], mini["field"])
            draw.text((tx, y + 2), kicker, font=fonts.get("sans_b", 7),
                      fill=INK)
            conf_tag(draw, x + col_w - 62, y + 2, mini["conf"], fonts)
            hy = draw_wrapped(draw, mini["head"], fonts.get("sans_b", 10),
                              tx, y + 14, tw, INK, leading=12)
            draw_wrapped(draw, mini["body"], fonts.get("sans", 8), tx,
                         hy + 1, tw, INK, leading=10)


def draw_map_tomorrow(draw, fonts):
    draw.text((MARGIN, 703), "WHERE IT HAPPENED \u2014 pins 1\u201315 mark "
              "stories 4\u201318", font=fonts.get("sans_b", 9), fill=INK)
    draw_map(draw, (MARGIN, 717, 656, 795), fonts)
    tx = 664
    draw.text((tx, 703), "TOMORROW: WHAT TO WATCH",
              font=fonts.get("sans_b", 9), fill=MAROON)
    hline(draw, tx, WIDTH - MARGIN, 715, fill=MAROON, width=1)
    y = 719
    for lead, text in TOMORROW:
        draw.text((tx, y), lead + " \u2014 ", font=fonts.get("sans_b", 8),
                  fill=INK)
        lw = draw.textlength(lead + " \u2014 ", font=fonts.get("sans_b", 8))
        draw.text((tx + lw, y), text, font=fonts.get("sans", 8), fill=INK)
        y += 12


def draw_also(draw, fonts):
    hline(draw, MARGIN, WIDTH - MARGIN, 797, fill=INK, width=1)
    draw.text((MARGIN, 801),
              "ALSO ON WEDNESDAY 25 NOVEMBER \u2014 34 MORE STORIES (19\u201352)",
              font=fonts.get("sans_b", 10), fill=INK)
    font_n = fonts.get("sans_b", 8)
    font_t = fonts.get("sans", 8)
    for i, (n, head, src) in enumerate(ALSO):
        col = 0 if i < 17 else 1
        row = i % 17
        x = MARGIN if col == 0 else 516
        y = 815 + row * 9
        num = "%d " % n
        draw.text((x, y), num, font=font_n, fill=MAROON)
        nx = x + draw.textlength(num, font=font_n)
        draw.text((nx, y), "%s \u2014 %s" % (head, src), font=font_t,
                  fill=INK)


def draw_bottom(draw, fonts):
    # date check box, left
    draw.rectangle([MARGIN, 963, 656, 1011], outline=MAROON, width=1)
    draw.text((MARGIN + 10, 967),
              "DATE CHECK \u2014 LEFT OUT ON PURPOSE (NOT 25 NOVEMBER)",
              font=fonts.get("sans_b", 9), fill=MAROON)
    for i, (head, note) in enumerate(DATE_CHECK):
        col = 0 if i < 3 else 1
        row = i % 3
        x = MARGIN + 10 if col == 0 else 344
        y = 981 + row * 8
        draw.text((x, y), "\u2022 %s \u2014 %s" % (head, note),
                  font=fonts.get("sans", 7), fill=INK)
    draw.text((MARGIN + 10, 1005),
              "NOT YET: Thanksgiving (Thu 26 Nov); USTR tariffs only after "
              "Jan 2027 hearings.", font=fonts.get("serif_i", 7), fill=MUTED)
    # how sure box, right
    tx = 664
    draw.text((tx, 967), "HOW SURE", font=fonts.get("sans_b", 9), fill=INK)
    y = 981
    for label, meaning in HOW_SURE:
        draw.rectangle([tx, y + 1, tx + 8, y + 9],
                       fill=CONF_COLORS[label])
        draw.text((tx + 12, y), "%s \u2014 %s" % (label, meaning),
                  font=fonts.get("sans", 7), fill=INK)
        y += 8
    draw.text((MARGIN, 1014), SOURCES_LINE, font=fonts.get("sans", 7),
              fill=MUTED)


def draw_page(fonts):
    img = Image.new("RGB", (WIDTH, HEIGHT), PAPER)
    draw = ImageDraw.Draw(img)
    total, regions, fields = count_stories()
    assert total == 52, total
    assert len(regions) == 10, regions
    assert len(fields) == 21, fields
    draw_masthead(draw, fonts)
    draw_headline(draw, fonts)
    draw_strips(draw, fonts, regions, fields)
    for i, hero in enumerate(HEROES):
        draw_hero(img, draw, fonts, hero, MARGIN + i * (324 + 10), 324)
    draw_minis(draw, fonts)
    draw_map_tomorrow(draw, fonts)
    draw_also(draw, fonts)
    draw_bottom(draw, fonts)
    return img


# --- entry point ------------------------------------------------------------

def output_path():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return os.path.join(env, "entry.png")
    if os.path.isdir("/output"):
        return "/output/entry.png"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def fallback_copy(out_path):
    """No Pillow: copy the shipped image so grading stays deterministic."""
    here = os.path.dirname(os.path.abspath(__file__))
    shipped = os.path.join(here, "entry.png")
    shutil.copyfile(shipped, out_path)
    return shipped


def main():
    total, regions, fields = count_stories()
    assert total == 52, "stories: %d" % total
    assert regions == EXPECTED_REGIONS, "regions: %r" % (regions,)
    assert fields == EXPECTED_FIELDS, "fields: %r" % (fields,)
    out_path = output_path()
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    if Image is None:
        fallback_copy(out_path)
        print("fallback: copied shipped entry.png (no Pillow)")
    else:
        img = draw_page(Fonts())
        img.save(out_path, format="PNG")
    with open(out_path, "rb") as fh:
        blob = fh.read()
    digest = hashlib.md5(blob).hexdigest()
    print("stories=%d regions=%d fields=%d" % (total, len(regions),
                                                len(fields)))
    print("regions: " + ", ".join(
        "%s %d" % (name, regions[name]) for name in REGION_ORDER))
    print("entry.png: %d bytes md5=%s path=%s" % (len(blob), digest,
                                                   out_path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
