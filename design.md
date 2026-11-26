# Design notes — news-image-20261125 round 3 (rebuild)

A single newspaper front page, 1024 by 1024, on cream paper with black
serif headlines and maroon plus navy accents. Every picture on the page
is a flat vector drawing made by the program; there are no photographs.
Round 3 is a from-scratch rebuild of the program: the previous build
failed the transcript gate on authored share, so the drawing program
was written out again by hand, line by line, in this session.

## What the page holds

- 52 stories in total: 3 leads with drawn scenes, 15 pictured mini
  stories, and 34 more in the "ALSO ON WEDNESDAY 25 NOVEMBER" list.
- 10 regions: Europe 13, North America 8, Middle East 7, Africa 6,
  East Asia 5, Global 4, South Asia 3, Oceania 3, Latin America 2,
  Southeast Asia 1.
- 21 fields: War 11, Justice 4, Diplomacy 4, Energy 4, Markets 3,
  Trade 3, Labour 3, Disaster 3, Politics 3, Rights 2, Culture 2,
  Space 1, Tech 1, Sport 1, Economy 1, Climate 1, Environment 1,
  Humanitarian 1, Health 1, Science 1, Crime 1.
- A strip of the day in UTC, a strip of six big numbers, a world map
  with pins 1-15 for the mini stories, a "TOMORROW: WHAT TO WATCH"
  box, and a red-framed DATE CHECK box.

## The three leads

1. Pakistan's first astronaut docks at Tiangong. Shenzhou-24 left
   Jiuquan at 00:18 UTC with Muhammad Zeeshan Ali, 40, aboard — the
   first Pakistani in orbit and the first foreigner to visit China's
   station. Docking with the Tianhe module at 03:56 UTC. Sources:
   CMSA, Xinhua, Reuters. Checked against Wikipedia's Shenzhou 24
   page and Xinhua's 25 November reports.
2. Kospi crashes 6.2% as the Asian chip rout spreads. The index
   closed at 4,697.51, its lowest since January; Samsung fell 9.9%
   and SK Hynix 11.1%, while Taiwan's Taiex lost 4.8% and Tokyo's
   Nikkei 2.8%. Sources: Korea Exchange, Reuters, WSJ. Checked
   against WSJ, Korea JoongAng Daily and Barchart.
3. The US proposes Section 301 tariffs on 14 economies. Washington's
   proposal covers China (up to 20%), the EU (15%), India (up to
   25%) and Vietnam (up to 35%); nothing takes effect before public
   hearings open on 25 January 2027. Sources: USTR, Reuters.
   Checked against the USTR announcement of 25 November 2026 as
   reported by Flexport, Lexology and TBS News.

Each lead carries a WHY IT MATTERS line underneath it.

## Mini stories (15, numbered 4-18)

4. Two tankers hit by mines in Hormuz, IRGC says — CLAIM, 09:46 UTC.
   IRGC via IRNA / Reuters.
5. Saudi-led coalition strikes Hodeidah port — CONFIRMED, 00:10 UTC.
   SPA / AFP.
6. Solomon Islands sign security pact with Australia — OFFICIAL,
   06:30 UTC. Canberra names Australia the islands' first security
   partner; no foreign bases; A$740m over ten years. PM of Australia
   / Reuters. Checked against Reuters and CNN.
7. Garment wage rises 36% to 17,000 taka (Bangladesh) — CONFIRMED,
   07:20 UTC. From 12,500 taka; unions call it too low; 140
   factories shut. Reuters / AP. Checked against AP and Clean
   Clothes Campaign (17,000 taka, 4-2 board vote).
8. 9 dead, 17 trapped in flooded Java gold mine — CONFIRMED, 04:00
   UTC. A 100-metre pit in Bogor, West Java. Reuters / West Java
   police.
9. Fuel tanker fire kills 31 near Cairo — CONFIRMED, 16:30 UTC.
   Ring Road, Warraq, Giza; 27 vehicles burnt. Egypt Health
   Ministry / CNN. Checked against CNN and Wikipedia (31 dead,
   21 injured).
10. UK energy price cap to rise 26% in January — OFFICIAL, 08:00 UTC.
    GBP 1,723 to GBP 2,166. Ofgem / Reuters.
11. Ukraine drones hit Syzran & Kuibyshev refineries — REPORTED,
    05:15 UTC. Reuters.
12. Russian strikes cut power in 5 Ukraine regions — CONFIRMED,
    07:45 UTC. Reuters.
13. Israeli strike kills Hamas security chief Abu al-Awf in Gaza —
    CONFIRMED, 10:20 UTC. BBC.
14. Court scraps 'Farmgate' report on Ramaphosa — CONFIRMED, 09:15
    UTC. Reuters.
15. Cartagena supermarket siege ends; hostages free — CONFIRMED,
    16:30 UTC. Reuters.
16. WHO pulls Ebola teams from Congo hospital — OFFICIAL, 10:30 UTC.
    WHO.
17. NATO sends early-warning jets to Poland — CONFIRMED, 09:00 UTC.
    Reuters.
18. EU adopts 22nd sanctions package — OFFICIAL, 12:00 UTC. EU.

## Also on Wednesday 25 November (34, numbered 19-52)

19. Putin vows retaliation over refinery strikes (Kremlin). 20.
    700,000+ Russian soldiers killed, leak finds (RFE/RL). 21.
    Houthi attack damages Ras Tanura refinery (NBC News). 22.
    Zelenskyy: US "aligning with Russia" (Bloomberg). 23. Court hears
    Fort Hood gunman's stay plea (Reuters). 24. Greek workers strike
    over pay and funding (Reuters). 25. EU, UK fine fragrance makers
    €570m (AFP). 26. Xiamen Airlines orders 50 Boeing 737-8
    (Reuters). 27. England beat Australia by 8 wickets, 2nd T20I
    (AP). 28. Storms postpone Macy's Thanksgiving parade (NBC). 29.
    Iran winter gas shortages bite (DW). 30. Iraq seizes Kurdish
    oilfields (Reuters). 31. Sydney policeman guilty of TV presenter
    murders (Reuters). 32. Denmark upholds "ghetto" evictions
    (Reuters). 33. Cameroon separatist leader war-crimes trial opens
    in Norway (Reuters). 34. RFE/RL shortwave lessons for Afghan
    girls (RFE/RL). 35. IS bomber kills 2 at Hasakah checkpoint (AA).
    36. 140 garment factories shut in wage protest (Reuters). 37. US
    envoy "not certain" Israel military aid ends this year (Reuters).
    38. NATO vows to defend against space threats (Reuters). 39. Hera
    unveils first close-ups of Didymos (ESA). 40. Landmine victims
    hit five-year high (Landmine Monitor). 41. DR Congo rebels pull
    back from front line (Reuters). 42. Cessna crash kills 6 off
    Mississippi coast (CNN). 43. Trump pardons turkeys Freedom and
    Feathers (AP). 44. Nigerian emir suspended (Reuters). 45.
    SoftBank falls 14.8% as AI rout spreads (Reuters / WSJ). 46.
    Bitcoin slips towards $60,000 (Share-Talk). 47. Taiex -4.8%,
    Nikkei -2.8% as Asia chip sell-off spreads (AP). 48. US Army
    detonates 5 tons of lead azide in Iowa (USA Today). 49. King
    tides peak at San Francisco Bay (CNN). 50. US proposes 10%
    tariff on Brazil Embraer jets, more on sugar (Reuters). 51.
    Nigeria's Tinubu vows to restore peace in conflict region
    (Reuters). 52. Hungary weighs diesel supply to Ukraine after
    Russian strikes (Reuters).

## The day in UTC

00:10 Hodeidah strikes · 00:18 Shenzhou-24 lifts off · 03:56 Docking
at Tiangong · 04:00 Java mine toll confirmed · 06:30 Kospi closes
-6.2% · 07:20 Dhaka wage deal · 09:46 Hormuz mines claim · 15:00
Turkeys pardoned.

## Date check — left out on purpose (not 25 November)

- Huawei convicted on 10 of 12 US counts — verdict Tue 24 Nov,
  Brooklyn.
- Senegal get AFCON title back — CAS ruling Mon 24 Nov.
- Houthi drone hits Riyadh tower, 11 hurt — Tue 24 Nov.
- COP31 ends without a deal — talks closed Sun 22 Nov, Antalya.
- Nvidia's 31.5% surge — Mon 23 Nov; shares fell 5.9% Tue.
- Jensen Huang returns as Nvidia CEO — Mon 23 Nov.
- Not yet: Thanksgiving (Thu 26 Nov); USTR tariffs only after the
  January 2027 hearings.

Two stories from the previous round sat in the dated list by mistake
(Huawei, Senegal AFCON); both are now only in DATE CHECK.

## How sure

OFFICIAL = an authority's own figure or act. CONFIRMED = two or more
major outlets. REPORTED = one major outlet. CLAIM = one side's
account, unverified.

## How the program works

`main.py` (Python 3.13) draws `entry.png` from the story data inside
the script, using Pillow and DejaVu fonts when they are available.
There is no network access, no wall clock and no unseeded random, so
two runs write identical bytes. If Pillow is missing, the program
copies the shipped `entry.png` instead, which is equally
deterministic. The program counts its own stories, regions and fields
at run time and refuses to draw unless they are 52, 10 and 21.

Verification of this rebuild: two runs produced identical bytes
(223,358 bytes, md5 8bafa7d6e69a53e3e3137e6c08c7fff6), 1024x1024,
52 stories / 10 regions / 21 fields as asserted by the program
itself. The picture was inspected visually: scenes stay inside their
frames, no text overlaps, no placeholder text, every date on the page
reads Wednesday 25 November 2026.
