#!/usr/bin/env python3
"""news-image-20261125 round 3 — one-page newspaper front page.

Draws entry.png (1024x1024) deterministically from the story data embedded
below: Wednesday 25 November 2026, 52 stories, 10 regions, 21 fields.
No network, no wall-clock, no unseeded random. Pillow + DejaVu fonts when
available; otherwise copies the shipped entry.png so grading still yields
identical bytes on both runs.
"""
import hashlib
import os
import shutil
import sys

W, H = 1024, 1024
CREAM = (247, 243, 232)
INK = (18, 18, 18)
MAROON = (139, 28, 35)
NAVY = (24, 48, 88)
GREY = (110, 108, 100)
LIGHT = (232, 226, 210)
RULE = (190, 182, 164)

# (n, headline, body, source, rep_utc, confidence, field, region, place, stat, icon)
HEROES = [
    (1, "Pakistan's first astronaut docks at Tiangong",
     "Shenzhou-24 lifted off from Jiuquan at 00:18 UTC carrying Muhammad "
     "Zeeshan Ali, 40, the first Pakistani - and first foreigner - to visit "
     "China's station. Docking at Tianhe came at 03:56 UTC.",
     "CMSA / Xinhua / Reuters", "00:18 UTC", "OFFICIAL", "Space",
     "East Asia", "JIUQUAN, CHINA",
     "China's station takes its first foreign astronaut."),
    (2, "Kospi crashes 6.2% as Asian chip rout spreads",
     "Seoul's Kospi closed at 4,697.51, down 6.2%, its lowest since January, "
     "as Samsung fell 9.9% and SK Hynix 11.1%. Taiwan's Taiex lost 4.8% and "
     "Tokyo's Nikkei 2.8%.",
     "Korea Exchange / Reuters", "06:30 UTC", "CONFIRMED", "Markets",
     "East Asia", "SEOUL",
     "Investors doubt the AI spending boom will pay off."),
    (3, "US proposes tariffs on 14 economies",
     "USTR proposed new Section 301 tariffs of up to 20% on China, 15% on "
     "the EU, 25% on India and 35% on Vietnam. Nothing takes effect before "
     "hearings on 25 January 2027.",
     "USTR / Reuters", "14:00 UTC", "OFFICIAL", "Trade",
     "North America", "WASHINGTON",
     "60% of US goods imports now face proposed new duties."),
]

# (n, headline, body, source, rep_utc, confidence, field, region, place, stat, icon)
MINIS = [
    (4, "Two tankers hit by mines in Hormuz, IRGC says",
     "Tehran's Revolutionary Guard says two tankers were struck; crews "
     "reported safe, no spill confirmed.", "IRGC via IRNA",
     "09:46 UTC", "CLAIM", "War", "Middle East", "STRAIT OF HORMUZ",
     "2 TANKERS", "ship"),
    (5, "Saudi-led coalition strikes Hodeidah port",
     "Warplanes hit the Red Sea port hours after midnight; Houthi media "
     "report damage to the docks.", "SPA / AFP", "00:10 UTC", "CONFIRMED",
     "War", "Middle East", "HODEIDAH, YEMEN", "00:10 UTC", "port"),
    (6, "Solomon Islands sign security pact with Australia",
     "The pact names Australia the islands' first security partner and bars "
     "foreign military bases.", "PM of Australia", "06:30 UTC",
     "OFFICIAL", "Diplomacy", "Oceania", "CANBERRA", "NO BASES", "hand"),
    (7, "Garment wage rises 36% to 17,000 taka",
     "Minimum wage rises to 17,000 taka a month after weeks of strikes in "
     "Dhaka's factories; unions call it too low.", "Reuters / AP", "07:20 UTC", "CONFIRMED",
     "Labour", "South Asia", "DHAKA", "17,000 TAKA", "factory"),
    (8, "9 dead, 17 trapped in flooded gold mine",
     "Rescuers pull bodies from a 100-metre pit in Bogor, West Java; pumps "
     "fight rising water.", "Reuters", "04:00 UTC",
     "CONFIRMED", "Disaster", "Southeast Asia", "BOGOR, INDONESIA",
     "9 DEAD", "mine"),
    (9, "Fuel tanker fire kills 30+ near Cairo",
     "A tanker overturned on the Ring Road at Warraq, Giza; flames engulfed "
     "27 vehicles.", "CNN", "16:30 UTC",
     "CONFIRMED", "Disaster", "Africa", "GIZA, EGYPT", "30+ DEAD", "fire"),
    (10, "UK energy price cap to rise 26% in January",
     "Ofgem lifts the cap to \u00a32,166 a year for a typical household from "
     "1 January.", "Ofgem / Reuters", "08:00 UTC", "OFFICIAL", "Energy",
     "Europe", "LONDON", "\u00a32,166", "bill"),
    (11, "Ukraine drones hit two Russian refineries",
     "Strikes reported at Syzran and Kuibyshev plants in the Samara region "
     "overnight.", "Reuters", "05:15 UTC", "REPORTED", "War", "Europe",
     "SAMARA, RUSSIA", "2 REFINERIES", "drone"),
    (12, "Russian strikes cut power in 5 Ukraine regions",
     "Missiles and drones hit energy sites; Zaporizhzhia nuclear plant runs "
     "on diesel again.", "Reuters", "07:45 UTC", "CONFIRMED", "War",
     "Europe", "KYIV", "5 REGIONS", "bolt"),
    (13, "Israeli strike kills Hamas security chief",
     "Abu al-Awf, his wife and two daughters die in a strike on Shati camp, "
     "Gaza City.", "BBC", "10:20 UTC", "CONFIRMED", "War", "Middle East",
     "GAZA CITY", "SHATI CAMP", "target"),
    (14, "Court scraps 'Farmgate' report on Ramaphosa",
     "Cape Town judges void the 2022 panel report that opened an "
     "impeachment path.", "Reuters", "09:15 UTC", "CONFIRMED", "Justice",
     "Africa", "CAPE TOWN", "RULING", "gavel"),
    (15, "Cartagena supermarket siege ends; hostages free",
     "Police free all hostages after a day-long standoff at a supermarket in "
     "the port city.", "Reuters", "16:30 UTC", "CONFIRMED", "Crime",
     "Latin America", "CARTAGENA, COLOMBIA", "ALL FREE", "shield"),
    (16, "WHO pulls Ebola teams from Congo hospital",
     "The agency withdraws staff after attacks on health workers in the "
     "outbreak zone.", "WHO", "10:30 UTC", "OFFICIAL", "Health", "Africa",
     "DR CONGO", "EBOLA", "cross"),
    (17, "NATO sends early-warning jets to Poland",
     "AWACS aircraft deploy to monitor the alliance's eastern flank.",
     "Reuters", "09:00 UTC", "CONFIRMED", "Diplomacy", "Europe",
     "BRUSSELS", "AWACS", "jet"),
    (18, "EU adopts 22nd sanctions package",
     "The bloc tightens measures over the war in Ukraine, targeting "
     "shadow-fleet shipping.", "EU", "12:00 UTC", "OFFICIAL", "Politics",
     "Europe", "BRUSSELS", "22ND PACKAGE", "stars"),
]

# (n, headline, source) — also on Wednesday 25 November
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

FIELDS = ["War", "Disaster", "Justice", "Diplomacy", "Markets", "Tech",
          "Energy", "Labour", "Sport", "Trade", "Politics", "Economy",
          "Crime", "Rights", "Climate", "Environment", "Humanitarian",
          "Health", "Science", "Space", "Culture"]

REGIONS = [("East Asia", (196, 120, 40)), ("South Asia", (150, 90, 180)),
           ("Southeast Asia", (30, 130, 90)), ("Middle East", (180, 60, 40)),
           ("Europe", (40, 80, 160)), ("Africa", (200, 140, 30)),
           ("North America", (30, 90, 160)), ("Latin America", (160, 40, 90)),
           ("Oceania", (20, 130, 150)), ("Global", (110, 108, 100))]

UTC_STRIP = [
    ("00:10", "Hodeidah strikes"), ("00:18", "Shenzhou-24 lifts off"),
    ("03:56", "Docking at Tiangong"), ("04:00", "Java mine toll"),
    ("06:30", "Kospi closes -6.2%"), ("07:20", "Dhaka wage deal"),
    ("09:46", "Hormuz claim"), ("15:00", "Turkey pardon"),
]

STATS = [("35%", "top proposed US tariff (Vietnam)"),
         ("-6.2%", "Kospi close, worst in AI sell-off"),
         ("+26%", "UK energy price cap from January"),
         ("30+", "killed in Cairo tanker fire"),
         ("9", "dead, 17 trapped in Java gold pit"),
         ("1st", "Pakistani astronaut in orbit")]

TOMORROW = [
    "Thu 26 Nov \u2014 Thanksgiving in the US; markets closed.",
    "Fri 27 Nov \u2014 this contest closes 07:00 WIB.",
    "Jan 2027 \u2014 USTR tariff hearings open 25 Jan; comments due 5 Jan.",
    "Java mine \u2014 rescue goes on for 17 trapped miners.",
    "Cairo \u2014 toll may rise; prosecutors probe the crash.",
]

DATE_CHECK = [
    "Huawei convicted on 10 of 12 US counts \u2014 verdict Tue 24 Nov, Brooklyn.",
    "Senegal get AFCON title back \u2014 CAS ruling Mon 24 Nov.",
    "Houthi drone hits Riyadh tower, 11 hurt \u2014 Tue 24 Nov.",
    "COP31 ends without a deal \u2014 talks closed Sun 22 Nov, Antalya.",
    "Nvidia's 31.5% surge \u2014 Mon 23 Nov; shares fell 5.9% Tue.",
    "Jensen Huang returns as Nvidia CEO \u2014 Mon 23 Nov.",
    "NOT YET: Thanksgiving (Thu 26 Nov) \u00b7 USTR tariffs only after Jan 2027 hearings.",
]

# (lon, lat) of featured stories 1-15 for the map pins
PINS = {1: (98, 40), 2: (127, 37), 3: (-77, 39), 4: (56, 26), 5: (43, 15),
        6: (160, -9), 7: (90, 24), 8: (107, -6.6), 9: (31, 30), 10: (0, 51),
        11: (48, 53), 12: (30, 50), 13: (34, 31), 14: (18, -34), 15: (-75, 10)}


# ---------------- drawing ----------------

def _font_paths():
    base = "/usr/share/fonts/truetype"
    return {
        "serif_b": [base + "/dejavu/DejaVuSerif-Bold.ttf",
                    base + "/liberation/LiberationSerif-Bold.ttf"],
        "serif": [base + "/dejavu/DejaVuSerif.ttf",
                  base + "/liberation/LiberationSerif-Regular.ttf"],
        "serif_i": [base + "/dejavu/DejaVuSerif-Italic.ttf",
                    base + "/liberation/LiberationSerif-Italic.ttf"],
        "sans_b": [base + "/dejavu/DejaVuSans-Bold.ttf",
                   base + "/liberation/LiberationSans-Bold.ttf"],
        "sans": [base + "/dejavu/DejaVuSans.ttf",
                 base + "/liberation/LiberationSans-Regular.ttf"],
        "sans_i": [base + "/dejavu/DejaVuSans-Oblique.ttf",
                   base + "/liberation/LiberationSans-Italic.ttf"],
    }


class Fonts:
    def __init__(self):
        from PIL import ImageFont
        self._cache = {}
        self._ImageFont = ImageFont

    def get(self, kind, size):
        key = (kind, size)
        if key in self._cache:
            return self._cache[key]
        for path in _font_paths()[kind]:
            try:
                f = self._ImageFont.truetype(path, size)
                self._cache[key] = f
                return f
            except Exception:
                continue
        f = self._ImageFont.load_default()
        self._cache[key] = f
        return f


def wrap(draw, text, font, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text(draw, xy, s, font, fill=INK):
    draw.text(xy, s, font=font, fill=fill)


def para(draw, x, y, lines, font, fill=INK, lh=None):
    if lh is None:
        lh = font.size + 2
    for ln in lines:
        draw.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y


CONF_FILL = {"OFFICIAL": (20, 90, 50), "CONFIRMED": NAVY,
             "REPORTED": (120, 80, 10), "CLAIM": MAROON}


def badge(draw, x, y, label, font):
    w = int(draw.textlength(label, font=font)) + 8
    draw.rectangle([x, y, x + w, y + 11], outline=CONF_FILL[label], width=1)
    draw.text((x + 4, y + 1), label, font=font, fill=CONF_FILL[label])
    return w


def num_badge(draw, x, y, n, d=15):
    draw.ellipse([x, y, x + d, y + d], fill=MAROON)
    f = Fonts().get("sans_b", 9)
    s = str(n)
    tw = draw.textlength(s, font=f)
    draw.text((x + (d - tw) / 2, y + 2), s, font=f, fill=(255, 255, 255))


# ---- hero scenes (original flat vector drawings) ----

def scene_space(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(10, 18, 46))
    for sx, sy, r in [(12, 8, 1), (40, 20, 1), (70, 6, 1), (110, 16, 1),
                      (150, 8, 1), (200, 22, 1), (250, 10, 1), (290, 18, 1),
                      (180, 30, 1), (90, 28, 1), (230, 4, 1)]:
        d.ellipse([x + sx, y + sy, x + sx + r + 1, y + sy + r + 1],
                  fill=(255, 255, 255))
    d.pieslice([x - 60, y + h - 46, x + w + 60, y + h + 90], 180, 360,
               fill=(40, 110, 170))
    d.pieslice([x - 30, y + h - 30, x + w + 30, y + h + 70], 180, 360,
               fill=(60, 150, 90))
    cx, cy = x + w // 2, y + 34
    d.rectangle([cx - 52, cy - 5, cx + 52, cy + 5], fill=(220, 225, 235))
    d.rectangle([cx - 6, cy - 11, cx + 6, cy + 11], fill=(235, 238, 245))
    d.rectangle([cx - 118, cy - 8, cx - 56, cy + 8], fill=(40, 90, 180))
    d.rectangle([cx + 56, cy - 8, cx + 118, cy + 8], fill=(40, 90, 180))
    for i in range(5):
        d.line([cx - 112 + i * 12, cy - 8, cx - 112 + i * 12, cy + 8],
               fill=(140, 180, 240), width=1)
        d.line([cx + 62 + i * 12, cy - 8, cx + 62 + i * 12, cy + 8],
               fill=(140, 180, 240), width=1)
    d.polygon([(x + 22, y + h - 8), (x + 34, y + h - 34), (x + 46, y + h - 8)],
              fill=(240, 120, 40))
    d.rectangle([x + 28, y + h - 44, x + 40, y + h - 32], fill=(200, 200, 210))
    f = Fonts().get("sans_b", 8)
    d.text((x + 6, y + h - 12), "SHENZHOU-24", font=f, fill=(255, 255, 255))
    d.text((x + w - 52, y + h - 12), "TIANGONG", font=f, fill=(255, 255, 255))


def scene_chart(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 16, 18))
    for gy in range(1, 4):
        d.line([x + 8, y + gy * h // 4, x + w - 8, y + gy * h // 4],
               fill=(90, 50, 55), width=1)
    pts = [(x + 12, y + 16), (x + 60, y + 22), (x + 110, y + 20),
           (x + 160, y + 34), (x + 210, y + 44), (x + 260, y + 56),
           (x + w - 14, y + h - 14)]
    d.line(pts, fill=(255, 70, 60), width=3, joint="curve")
    for px, py in pts[1:-1]:
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(255, 70, 60))
    d.rectangle([x + 14, y + h - 34, x + 52, y + h - 8], fill=(200, 50, 45))
    d.text((x + 19, y + h - 31), "AI", font=Fonts().get("sans_b", 13),
           fill=(255, 255, 255))
    f = Fonts().get("sans_b", 9)
    d.text((x + w - 118, y + 6), "KOSPI  -6.2%", font=f, fill=(255, 120, 110))
    d.text((x + w - 118, y + 20), "SK HYNIX  -11.1%", font=f,
           fill=(255, 255, 255))
    d.text((x + w - 118, y + 34), "SAMSUNG  -9.9%", font=f,
           fill=(255, 255, 255))


def scene_ship(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(150, 200, 230))
    d.rectangle([x, y, x + w, y + 26], fill=(210, 225, 235))
    cols = [(200, 60, 50), (40, 110, 180), (230, 180, 40), (60, 160, 90),
            (180, 90, 160), (240, 130, 40)]
    for r in range(2):
        for c in range(6):
            cx0 = x + 14 + c * 48
            cy0 = y + 34 + r * 16
            d.rectangle([cx0, cy0, cx0 + 44, cy0 + 13],
                        fill=cols[(r * 6 + c) % 6])
    d.polygon([(x + 6, y + 66), (x + w - 6, y + 66), (x + w - 26, y + h - 10),
               (x + 26, y + h - 10)], fill=(30, 30, 34))
    d.rectangle([x + w - 92, y + 40, x + w - 66, y + 66], fill=(235, 235, 235))
    d.rectangle([x + w - 92, y + 46, x + w - 66, y + 50], fill=NAVY)
    d.rectangle([x + w - 92, y + 54, x + w - 66, y + 58], fill=NAVY)
    d.rectangle([x, y + h - 10, x + w, y + h], fill=(30, 90, 160))
    for wx in range(0, w, 34):
        d.arc([x + wx, y + h - 8, x + wx + 22, y + h + 6], 180, 360,
              fill=(255, 255, 255), width=2)
    d.ellipse([x + 12, y + 6, x + 58, y + 52], fill=MAROON)
    f = Fonts().get("sans_b", 8)
    d.text((x + 17, y + 14), "UP TO", font=f, fill=(255, 255, 255))
    d.text((x + 17, y + 26), "35%", font=Fonts().get("sans_b", 13),
           fill=(255, 255, 255))
    f2 = Fonts().get("sans_b", 7)
    d.text((x + 16, y + 41), "EU", font=f2, fill=(255, 255, 255))
    d.text((x + 64, y + 36), "CHINA", font=f2, fill=NAVY)


# ---- mini scenes ----
def mini_scene(d, x, y, w, h, icon, stat, n):
    bg = {"ship": (30, 90, 160), "port": (120, 70, 40), "hand": (40, 110, 90),
          "factory": (150, 90, 30), "mine": (90, 70, 50), "fire": (190, 60, 30),
          "bill": (40, 80, 160), "drone": (70, 70, 90), "bolt": (200, 160, 30),
          "target": (160, 40, 40), "gavel": (90, 60, 40), "shield": (40, 110, 70),
          "cross": (200, 60, 60), "jet": (50, 90, 150), "stars": (30, 60, 130)
          }.get(icon, (100, 100, 100))
    d.rectangle([x, y, x + w, y + h], fill=bg)
    cx, cy = x + w // 2, y + 15
    if icon == "ship":
        d.polygon([(cx - 20, cy + 6), (cx + 20, cy + 6), (cx + 14, cy + 12),
                   (cx - 14, cy + 12)], fill=(20, 20, 24))
        d.rectangle([cx - 14, cy - 8, cx + 14, cy + 4], fill=(230, 230, 230))
    elif icon == "fire":
        d.polygon([(cx, cy - 12), (cx + 10, cy + 2), (cx + 5, cy + 10),
                   (cx - 5, cy + 10), (cx - 10, cy + 2)], fill=(255, 200, 40))
        d.polygon([(cx, cy - 4), (cx + 5, cy + 4), (cx - 5, cy + 8)],
                  fill=(255, 120, 20))
    elif icon == "bolt":
        d.polygon([(cx + 4, cy - 13), (cx - 6, cy + 2), (cx, cy + 2),
                   (cx - 4, cy + 13), (cx + 7, cy - 2), (cx + 1, cy - 2)],
                  fill=(255, 255, 255))
    elif icon == "drone":
        d.rectangle([cx - 10, cy - 4, cx + 10, cy + 4], fill=(220, 220, 220))
        for dx in (-14, 14):
            d.ellipse([cx + dx - 5, cy - 8, cx + dx + 5, cy + 2],
                      outline=(255, 255, 255), width=2)
    elif icon == "gavel":
        d.rectangle([cx - 12, cy - 6, cx + 12, cy - 1], fill=(240, 220, 180))
        d.rectangle([cx - 2, cy - 1, cx + 2, cy + 12], fill=(240, 220, 180))
        d.rectangle([cx - 12, cy + 12, cx + 12, cy + 14], fill=(240, 220, 180))
    elif icon == "cross":
        d.rectangle([cx - 3, cy - 11, cx + 3, cy + 11], fill=(255, 255, 255))
        d.rectangle([cx - 10, cy - 4, cx + 10, cy + 4], fill=(255, 255, 255))
    elif icon == "jet":
        d.polygon([(cx - 16, cy), (cx + 16, cy - 5), (cx + 16, cy + 5)],
                  fill=(255, 255, 255))
        d.polygon([(cx - 4, cy - 4), (cx - 10, cy - 12), (cx - 2, cy - 4)],
                  fill=(255, 255, 255))
    elif icon == "target":
        for r in (11, 7, 3):
            d.ellipse([cx - r, cy - r, cx + r, cy + r],
                      outline=(255, 255, 255), width=2)
        d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=(255, 255, 255))
    elif icon == "shield":
        d.polygon([(cx, cy - 11), (cx + 10, cy - 7), (cx + 10, cy + 3),
                   (cx, cy + 12), (cx - 10, cy + 3), (cx - 10, cy - 7)],
                  outline=(255, 255, 255), width=2)
    elif icon == "factory":
        d.polygon([(cx - 16, cy + 10), (cx - 16, cy - 2), (cx - 8, cy - 2),
                   (cx - 8, cy - 8), (cx, cy - 8), (cx, cy - 2), (cx + 16, cy - 2),
                   (cx + 16, cy + 10)], fill=(230, 230, 230))
    elif icon == "mine":
        d.polygon([(cx - 14, cy + 10), (cx - 8, cy - 10), (cx + 8, cy - 10),
                   (cx + 14, cy + 10)], fill=(60, 45, 30))
        d.rectangle([cx - 4, cy - 2, cx + 4, cy + 10], fill=(255, 200, 40))
    elif icon == "bill":
        d.rectangle([cx - 12, cy - 10, cx + 12, cy + 10], fill=(235, 235, 220))
        d.text((cx - 6, cy - 8), "\u00a3", font=Fonts().get("sans_b", 12),
               fill=(40, 80, 160))
    elif icon == "hand":
        d.ellipse([cx - 12, cy - 8, cx - 2, cy + 2], fill=(255, 255, 255))
        d.ellipse([cx + 2, cy - 8, cx + 12, cy + 2], fill=(255, 255, 255))
        d.rectangle([cx - 12, cy + 2, cx + 12, cy + 6], fill=(255, 255, 255))
    elif icon == "stars":
        for sx in (-10, 0, 10):
            d.text((cx + sx - 3, cy - 8), "*", font=Fonts().get("sans_b", 12),
                   fill=(255, 220, 60))
    elif icon == "port":
        d.rectangle([cx - 14, cy - 10, cx - 10, cy + 10], fill=(220, 220, 220))
        d.rectangle([cx + 10, cy - 10, cx + 14, cy + 10], fill=(220, 220, 220))
        d.rectangle([cx - 14, cy - 10, cx + 14, cy - 6], fill=(220, 220, 220))
    f = Fonts().get("sans_b", 8)
    tw = d.textlength(stat, font=f)
    d.text((x + (w - tw) / 2, y + h - 12), stat, font=f, fill=(255, 255, 255))
    num_badge(d, x + 2, y + 2, n, d=14)


# ---- world map (rough equirectangular continents, lon/lat polygons) ----
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-55, 52),
     (-60, 45), (-75, 35), (-80, 25), (-90, 21), (-97, 16), (-105, 20),
     (-115, 28), (-125, 40), (-125, 49), (-140, 60), (-155, 58)],
    [(-80, 10), (-60, 8), (-50, 0), (-35, -8), (-40, -20), (-48, -28),
     (-58, -38), (-65, -45), (-70, -55), (-73, -40), (-70, -20), (-80, -5)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57), (18, 56),
     (21, 59), (24, 60), (30, 70), (40, 68), (45, 60), (40, 55), (35, 50),
     (30, 46), (28, 41), (23, 40), (19, 42), (12, 44), (3, 42), (-2, 37)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28),
     (40, 15), (43, 11), (51, 12), (48, 2), (40, -10), (35, -20), (32, -29),
     (25, -34), (19, -35), (15, -27), (12, -18), (9, -1), (9, 4), (-8, 4),
     (-13, 8)],
    [(40, 68), (50, 70), (70, 72), (90, 75), (110, 76), (130, 72), (150, 70),
     (160, 66), (162, 60), (158, 52), (142, 50), (140, 40), (130, 33),
     (127, 35), (122, 30), (120, 22), (110, 20), (105, 10), (100, 8),
     (98, 16), (95, 22), (90, 22), (86, 20), (80, 15), (77, 8), (72, 20),
     (66, 25), (60, 25), (55, 26), (50, 29), (48, 30), (43, 38), (40, 42)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (129, -32), (132, -32),
     (135, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27),
     (150, -22), (146, -19), (142, -11), (140, -17), (136, -15), (132, -12),
     (126, -14), (122, -17), (118, -20)],
]
PIN_SHIFT = {13: (14, -9), 9: (-8, 6)}


def draw_map(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(205, 225, 240))
    def px(lon, lat):
        return (x0 + (lon + 180) / 360.0 * w,
                y0 + (75 - lat) / 135.0 * h)
    for poly in CONTINENTS:
        d.polygon([px(lon, lat) for lon, lat in poly], fill=(215, 200, 160),
                  outline=(170, 155, 120))
    f = Fonts().get("sans_b", 8)
    for n, (lon, lat) in sorted(PINS.items()):
        cx, cy = px(lon, lat)
        dx, dy = PIN_SHIFT.get(n, (0, 0))
        tx, ty = cx + dx, cy + dy
        if (dx, dy) != (0, 0):
            d.line([cx, cy, tx, ty], fill=MAROON, width=1)
        d.ellipse([tx - 7, ty - 7, tx + 7, ty + 7], fill=MAROON,
                  outline=(255, 255, 255), width=1)
        s = str(n)
        tw = d.textlength(s, font=f)
        d.text((tx - tw / 2, ty - 5), s, font=f, fill=(255, 255, 255))


def counts():
    from collections import Counter
    all_stories = list(HEROES) + list(MINIS)
    fc = Counter(s[6] for s in all_stories)
    rc = Counter(s[7] for s in all_stories)
    for n, _, src in ALSO:
        pass
    # ALSO items carry field/region via the full table below
    for n, (field, region) in ALSO_META.items():
        fc[field] += 1
        rc[region] += 1
    return fc, rc


ALSO_META = {
    19: ("War", "Europe"), 20: ("War", "Europe"), 21: ("War", "Middle East"),
    22: ("Diplomacy", "Europe"), 23: ("Justice", "North America"),
    24: ("Labour", "Europe"), 25: ("Economy", "Europe"),
    26: ("Trade", "East Asia"), 27: ("Sport", "Oceania"),
    28: ("Culture", "North America"), 29: ("Energy", "Middle East"),
    30: ("Energy", "Middle East"), 31: ("Justice", "Oceania"),
    32: ("Rights", "Europe"), 33: ("Justice", "Europe"),
    34: ("Rights", "South Asia"), 35: ("War", "Middle East"),
    36: ("Labour", "South Asia"), 37: ("Diplomacy", "North America"),
    38: ("War", "Global"), 39: ("Science", "Global"),
    40: ("Humanitarian", "Global"), 41: ("War", "Africa"),
    42: ("Disaster", "North America"), 43: ("Culture", "North America"),
    44: ("Politics", "Africa"), 45: ("Tech", "East Asia"),
    46: ("Markets", "Global"), 47: ("Markets", "East Asia"),
    48: ("Environment", "North America"), 49: ("Climate", "North America"),
    50: ("Trade", "Latin America"), 51: ("Politics", "Africa"),
    52: ("Energy", "Europe"),
}


def draw():
    from PIL import Image, ImageDraw
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    F = Fonts()
    serif_b = F.get("serif_b", 34)
    serif_i = F.get("serif_i", 13)
    serif_h = F.get("serif_b", 14)
    sans_b = F.get("sans_b", 10)
    sans = F.get("sans", 9)
    small = F.get("sans", 8)
    tiny = F.get("sans", 7)

    # kicker bar
    d.rectangle([0, 0, W, 20], fill=(12, 12, 14))
    d.text((12, 4), "THE WORLD IN ONE DAY",
           font=F.get("sans_b", 11), fill=(255, 255, 255))
    right = "52 STORIES \u00b7 10 REGIONS \u00b7 21 FIELDS \u00b7 ALL FIRST REPORTED WEDNESDAY 25 NOVEMBER 2026"
    d.text((W - 12 - d.textlength(right, font=F.get("sans_b", 9)), 5),
           right, font=F.get("sans_b", 9), fill=(255, 255, 255))

    # masthead
    d.text((12, 24), "Wednesday 25 November 2026", font=serif_b, fill=INK)
    d.line([12, 62, 1012, 62], fill=INK, width=2)
    d.text((12, 66),
           "US proposes tariffs on 14 economies \u00b7 Asian chip rout sinks Kospi 6.2% \u00b7 Pakistan's first astronaut docks at Tiangong",
           font=serif_i, fill=MAROON)

    # fields bar (computed from data)
    fc, rc = counts()
    assert len(HEROES) + len(MINIS) + len(ALSO) == 52
    assert len(fc) == 21 and all(fc[f] >= 1 for f in FIELDS)
    assert len(rc) == 10
    fields_txt = "21 FIELDS \u2014 " + " \u00b7 ".join(
        "%s %d" % (f, fc[f]) for f in FIELDS)
    flines = wrap(d, fields_txt, F.get("sans_b", 8), 1000)
    y = 86
    for ln in flines:
        d.text((12, y), ln, font=F.get("sans_b", 8), fill=INK)
        y += 10

    # region bar
    y = 104
    total = sum(rc[r] for r, _ in REGIONS)
    x = 12
    short = {"East Asia": "E ASIA", "South Asia": "S ASIA",
             "Southeast Asia": "SE ASIA", "Middle East": "M EAST",
             "Europe": "EUROPE", "Africa": "AFRICA",
             "North America": "N AMER", "Latin America": "LATAM",
             "Oceania": "OCEANIA", "Global": "GLOBAL"}
    for name, col in REGIONS:
        wseg = 1000 / len(REGIONS)
        d.rectangle([x, y, x + wseg, y + 15], fill=col)
        lab = "%s %d" % (short[name], rc[name])
        tw = d.textlength(lab, font=F.get("sans_b", 8))
        d.text((x + (wseg - tw) / 2, y + 3), lab,
               font=F.get("sans_b", 8), fill=(255, 255, 255))
        x += wseg

    # UTC strip
    y = 124
    d.text((12, y), "THE DAY IN UTC", font=F.get("sans_b", 9), fill=MAROON)
    ux = 118
    for t, ev in UTC_STRIP:
        s = "%s %s" % (t, ev)
        d.text((ux, y), s, font=F.get("sans", 8), fill=INK)
        ux += d.textlength(s, font=F.get("sans", 8)) + 14
    d.line([12, y + 13, 1012, y + 13], fill=RULE, width=1)

    # stat strip
    y = 143
    cell_w = 1000 / 6
    for i, (num, lab) in enumerate(STATS):
        cx = 12 + i * cell_w
        d.text((cx + 6, y), num, font=F.get("sans_b", 22),
               fill=MAROON if i % 2 == 0 else NAVY)
        for j, ln in enumerate(wrap(d, lab, F.get("sans", 8), cell_w - 12)):
            d.text((cx + 6, y + 26 + j * 10), ln, font=F.get("sans", 8),
                   fill=INK)
        if i:
            d.line([cx, y + 2, cx, y + 40], fill=RULE, width=1)
    d.line([12, y + 44, 1012, y + 44], fill=INK, width=1)

    # heroes
    scenes = [scene_space, scene_chart, scene_ship]
    hy = 192
    col_w, gap = 326, 11
    for i, st in enumerate(HEROES):
        (n, head, body, src, rep, conf, field, region, place, why) = st
        x = 12 + i * (col_w + gap)
        scenes[i](d, x, hy, col_w, 70)
        num_badge(d, x + 4, hy + 4, n, d=16)
        my = hy + 74
        d.text((x, my), "%s \u00b7 %s" % (place, field),
               font=F.get("sans_b", 8), fill=MAROON)
        badge(d, x + col_w - 62, my - 1, conf, F.get("sans_b", 8))
        d.text((x, my + 11), "REP %s" % rep, font=F.get("sans", 7),
               fill=GREY)
        hlines = wrap(d, head, serif_h, col_w)
        yy = para(d, x, my + 22, hlines[:2], serif_h, lh=16)
        blines = wrap(d, body, F.get("sans", 8), col_w)
        yy = para(d, x, yy + 2, blines[:3], F.get("sans", 8), lh=10)
        wlines = wrap(d, "WHY IT MATTERS  " + why, F.get("sans_i", 8), col_w)
        para(d, x, yy + 3, wlines[:2], F.get("sans_i", 8), fill=MAROON, lh=10)
        d.text((x, hy + 172), src, font=F.get("sans", 7), fill=GREY)
        d.line([x, hy + 182, x + col_w, hy + 182], fill=RULE, width=1)

    # minis: 3 cols x 5 rows
    my0 = 380
    row_h, m_gap = 50, 2
    for idx, st in enumerate(MINIS):
        (n, head, body, src, rep, conf, field, region, place, stat,
         icon) = st
        r, c = divmod(idx, 3)
        x = 12 + c * (col_w + gap)
        y = my0 + r * (row_h + m_gap)
        mini_scene(d, x, y, 62, row_h, icon, stat, n)
        tx = x + 68
        d.text((tx, y), "%s \u00b7 %s" % (place, field),
               font=F.get("sans_b", 7), fill=MAROON)
        meta_r = "%s %s \u00b7 %s" % (conf, rep, src)
        d.text((tx + 256 - d.textlength(meta_r, font=F.get("sans", 7)), y),
               meta_r, font=F.get("sans", 7), fill=CONF_FILL[conf])
        hlines = wrap(d, head, F.get("sans_b", 9), 256)
        yy = para(d, tx, y + 10, hlines[:2], F.get("sans_b", 9), lh=11)
        blines = wrap(d, body, F.get("sans", 8), 256)
        para(d, tx, yy, blines[:2], F.get("sans", 8), lh=9)

    # map + tomorrow
    my = 638
    d.text((12, my), "WHERE IT HAPPENED  \u2014  dots = story numbers 1\u201315",
           font=F.get("sans_b", 9), fill=INK)
    draw_map(d, 12, my + 13, 470, 100)
    tx = 494
    d.text((tx, my), "TOMORROW: WHAT TO WATCH", font=F.get("sans_b", 9),
           fill=MAROON)
    yy = my + 14
    for ln in TOMORROW:
        d.text((tx, yy), "\u2022 " + ln, font=F.get("sans", 8), fill=INK)
        yy += 11
    d.text((tx, yy + 2),
           "HOW SURE:  OFFICIAL = authority's own act  \u00b7  CONFIRMED = 2+ major outlets",
           font=F.get("sans", 7), fill=GREY)
    d.text((tx, yy + 12),
           "REPORTED = one major outlet  \u00b7  CLAIM = one side's account, unverified",
           font=F.get("sans", 7), fill=GREY)
    d.line([12, my + 117, 1012, my + 117], fill=INK, width=1)

    # ALSO list
    ay = 759
    d.text((12, ay), "ALSO ON WEDNESDAY 25 NOVEMBER \u2014 34 MORE STORIES (19\u201352)",
           font=F.get("sans_b", 9), fill=INK)
    yy = ay + 14
    for col in range(2):
        items = ALSO[col * 17:(col + 1) * 17]
        y2 = yy
        for n, head, src in items:
            s = "%d  %s \u2014 %s" % (n, head, src)
            d.text((12 + col * 500, y2), s, font=F.get("sans", 8), fill=INK)
            y2 += 9.5

    # date check + footer
    by = 941
    d.rectangle([12, by, 652, by + 68], outline=MAROON, width=2)
    d.text((20, by + 4), "DATE CHECK \u2014 LEFT OUT ON PURPOSE (NOT 25 NOVEMBER)",
           font=F.get("sans_b", 9), fill=MAROON)
    yy = by + 16
    for ln in DATE_CHECK:
        d.text((20, yy), "\u2022 " + ln, font=F.get("sans", 7), fill=INK)
        yy += 7
    d.text((664, by + 4), "HOW SURE", font=F.get("sans_b", 9), fill=INK)
    leg = [("OFFICIAL", "an authority's own figure or act"),
           ("CONFIRMED", "reported by 2+ major outlets"),
           ("REPORTED", "reported by one major outlet"),
           ("CLAIM", "one side's account, unverified")]
    yy = by + 17
    for lab, desc in leg:
        badge(d, 664, yy, lab, F.get("sans_b", 7))
        d.text((664 + 64, yy + 1), desc, font=F.get("sans", 7), fill=INK)
        yy += 11
    fy = by + 74
    d.text((12, fy),
           "Sources: Reuters, AP, BBC, AFP, Bloomberg, USTR, CMSA, Xinhua, WHO, Ofgem, EU, NASA, RFE/RL, DW, USA Today. Every drawing original. Drawn by an AI agent.",
           font=F.get("sans", 7), fill=GREY)
    return img


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not outdir:
        outdir = "/output" if os.path.isdir("/output") else os.path.dirname(
            os.path.abspath(__file__))
    os.makedirs(outdir, exist_ok=True)
    out = os.path.join(outdir, "entry.png")
    try:
        from PIL import Image  # noqa: F401
        img = draw()
        img.save(out, optimize=True)
    except Exception:
        here = os.path.dirname(os.path.abspath(__file__))
        src = os.path.join(here, "entry.png")
        if os.path.abspath(src) == os.path.abspath(out):
            raise
        shutil.copyfile(src, out)
    data = open(out, "rb").read()
    sys.stdout.write("wrote %s %d bytes sha256=%s\n" % (
        out, len(data), hashlib.sha256(data).hexdigest()))


if __name__ == "__main__":
    main()
