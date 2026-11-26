# Design notes — news-image-20261125 round 3

One-page newspaper front page, 1024x1024, cream paper, black serif
headlines, maroon + navy accents, flat original vector illustrations
(no photos). Round 3 rebuilds round 2 to close the gaps found in the
top-10 study: 52 stories (was 38), 10 regions (was 7), a 21-field bar,
WHY IT MATTERS under each hero, 15 pictured mini stories (was 10),
a proper world map with numbered pins 1-15, a TOMORROW: WHAT TO WATCH
box, and the two date-wrong stories from round 2 (Huawei verdict,
Senegal AFCON) removed from the dated list into DATE CHECK.

## Counts (computed from the data in main.py)

- 52 stories: 3 heroes + 15 minis + 34 in "ALSO ON WEDNESDAY 25 NOVEMBER".
- 10 regions: Europe 13, North America 8, Middle East 7, Africa 6,
  East Asia 5, Global 4, South Asia 3, Oceania 3, Latin America 2,
  Southeast Asia 1.
- 21 fields: War 11, Justice 4, Diplomacy 4, Energy 4, Markets 3,
  Trade 3, Labour 3, Disaster 3, Politics 3, Rights 2, Culture 2,
  Space 1, Tech 1, Sport 1, Economy 1, Climate 1, Environment 1,
  Humanitarian 1, Health 1, Science 1, Crime 1.

## Lead stories (3) — large drawn scenes

1. Shenzhou-24 carries Pakistan's first astronaut to Tiangong — OFFICIAL,
   rep 00:18 UTC (launch), docked 03:56 UTC. Muhammad Zeeshan Ali, 40.
   CMSA / Xinhua / Reuters. Verified: Wikipedia + NASASpaceflight.
2. Kospi crashes 6.2% as the chip rally unwinds — CONFIRMED, rep 06:30 UTC
   (close 4,697.51; Samsung -9.9%, SK Hynix -11.1%; Taiex -4.8%,
   Nikkei -2.8%). Korea Exchange / Reuters / WSJ. Verified via WSJ,
   Korea JoongAng Daily, Barchart.
3. US proposes Section 301 tariffs on 14 economies — OFFICIAL, rep
   14:00 UTC. Up to 20% China, 15% EU, 25% India, 35% Vietnam; nothing
   in effect before hearings 25 Jan 2027. USTR / Reuters. Verified:
   USTR announcement 25 Nov 2026 (Flexport, JD Supra, Reuters/Kitco).

## Mini stories (15) — pictorial panels

4. Two tankers hit by mines in Hormuz, IRGC says — CLAIM, rep 09:46 UTC.
   IRGC via IRNA / Reuters.
5. Saudi-led coalition strikes Hodeidah port — CONFIRMED, rep 00:10 UTC.
   SPA / AFP.
6. Solomon Islands sign security pact with Australia — OFFICIAL, rep
   06:30 UTC. PM of Australia / Reuters.
7. Garment wage rises 36% to 17,000 taka (Bangladesh) — CONFIRMED, rep
   07:20 UTC. 12,500 -> 17,000 taka (12,500 x 1.36 = 17,000; the 17,500
   figure in round 2 was wrong). Unions reject it as too low; 140
   factories shut. Reuters / AP. Verified: AFP via Wikipedia Current
   Events 25 Nov 2026.
8. 9 dead, 17 trapped in flooded Java gold mine — CONFIRMED, rep
   04:00 UTC. 100 m pit, Bogor. Reuters / West Java police.
9. Fuel tanker fire kills 30+ near Cairo — CONFIRMED, rep 16:30 UTC.
   Ring Road, Warraq, Giza; 27 vehicles burnt. Egypt Health Ministry /
   CNN. Verified: CNN, Guardian, Times (30-31 dead, toll preliminary).
10. UK energy price cap to rise 26% in January — OFFICIAL, rep 08:00 UTC.
    GBP 1,723 -> GBP 2,166. Ofgem / Reuters.
11. Ukraine drones hit Syzran & Kuibyshev refineries — REPORTED, rep
    05:15 UTC. Reuters.
12. Russian strikes cut power in 5 Ukraine regions — CONFIRMED, rep
    07:45 UTC. Reuters.
13. Israeli strike kills Hamas security chief Abu al-Awf in Gaza —
    CONFIRMED, rep 10:20 UTC. BBC.
14. Court scraps 'Farmgate' report on Ramaphosa — CONFIRMED, rep
    09:15 UTC. Reuters.
15. Cartagena supermarket siege ends; hostages free — CONFIRMED, rep
    16:30 UTC. Reuters.
16. WHO pulls Ebola teams from Congo hospital — OFFICIAL, rep 10:30 UTC.
    WHO.
17. NATO sends early-warning jets to Poland — CONFIRMED, rep 09:00 UTC.
    Reuters.
18. EU adopts 22nd sanctions package — OFFICIAL, rep 12:00 UTC. EU.

## Also on Wednesday 25 November (34, #19-52)

19. Putin vows retaliation over refinery strikes (Kremlin) · 20. 700,000+
    Russian soldiers killed, leak finds (RFE/RL) · 21. Houthi attack
    damages Ras Tanura refinery (NBC News) · 22. Zelenskyy: US "aligning with
    Russia" (Bloomberg) · 23. Court hears Fort Hood gunman's stay plea
    (Reuters; motion filed 24 Nov, hearing Wed 25 Nov) · 24. Greek workers
    strike over pay and funding (Reuters) ·
    25. EU, UK fine fragrance makers €570m (AFP) · 26. Xiamen
    Airlines orders 50 Boeing 737-8 (Reuters) · 27. England beat Australia
    by 8 wickets, 2nd T20I (AP) · 28. Storms postpone Macy's Thanksgiving
    parade (NBC) · 29. Iran winter gas shortages bite (DW) ·
    30. Iraq seizes Kurdish oilfields (Reuters; confirmed by Iraq Federal
    Supreme Court ruling 25 Nov) · 31. Sydney policeman guilty of TV presenter
    murders (Reuters) · 32. Denmark upholds "ghetto"
    evictions (Reuters) · 33. Cameroon separatist leader war-crimes trial
    opens in Norway (Reuters) · 34. RFE/RL shortwave lessons for Afghan
    girls (RFE/RL) · 35. IS bomber kills 2 at Hasakah checkpoint (AA) ·
    36. 140 garment factories shut in wage protest (Reuters) · 37. US envoy "not
    certain" Israel military aid ends this year (Reuters) · 38. NATO vows
    to defend against space threats (Reuters) · 39. Hera unveils first
    close-ups of Didymos (ESA; unveiled evening Wed 25 Nov) · 40. Landmine victims hit
    five-year high (Landmine Monitor) · 41. DR Congo rebels pull back from
    front line (Reuters) · 42. Cessna crash kills 6 off Mississippi coast
    (CNN) · 43. Trump pardons turkeys Freedom and Feathers (AP) ·
    44. Nigerian emir suspended (Reuters) · 45. SoftBank falls 14.8% as AI
    rout spreads (Reuters / WSJ) · 46. Bitcoin slips towards $60,000
    (Share-Talk) · 47. Taiex -4.8%, Nikkei -2.8% as Asia chip sell-off
    spreads (AP) · 48. US Army detonates 5 tons of lead azide in Iowa
    (USA Today, live 25 Nov) · 49. King tides peak at San Francisco Bay
    (CNN; highest tide of the year Wed 25 Nov morning) · 50. US proposes 10% tariff on Brazil
    Embraer jets, more on sugar (Reuters) · 51. Nigeria's Tinubu vows to
    restore peace in conflict region (Reuters) · 52. Hungary weighs diesel
    supply to Ukraine after Russian strikes (Reuters).

## Timeline strip (THE DAY IN UTC)

00:10 Hodeidah strikes · 00:18 Shenzhou-24 lifts off · 03:56 Docking at
Tiangong · 04:00 Java mine toll confirmed · 06:30 Kospi closes -6.2% ·
07:20 Dhaka wage deal · 09:46 Hormuz mines claim · 15:00 Turkeys pardoned.

## DATE CHECK (left out on purpose — NOT 25 November)

- Huawei convicted on 10 of 12 US counts — verdict Tue 24 Nov, Brooklyn.
- Senegal get AFCON title back — CAS ruling Mon 24 Nov.
- Houthi drone hits Riyadh tower, 11 hurt — Tue 24 Nov.
- COP31 ends without a deal — talks closed Sun 22 Nov, Antalya.
- Nvidia's 31.5% surge — Mon 23 Nov; shares fell 5.9% Tue.
- Jensen Huang returns as Nvidia CEO — Mon 23 Nov.
- NOT YET: Thanksgiving (Thu 26 Nov); USTR tariffs only after Jan 2027
  hearings.

## Confidence labels

OFFICIAL = an authority's own figure or act; CONFIRMED = 2+ major outlets;
REPORTED = one major outlet; CLAIM = one side's account, unverified.

## Build

`main.py` (Python 3.13, Pillow + DejaVu fonts when available) draws
`entry.png` deterministically from the embedded data; without Pillow it
copies the shipped `entry.png`. Two runs produce identical md5.

## Date audit (builder-lanjutan, 26 Nov 2026 ~09:45 WIB — every story
checked against live news + Wikipedia Portal:Current events 25 Nov)

- DROPPED (wrong date, replaced with verified 25 Nov stories): #21 Dymer
  flats (strike Sun 22 Nov, toll reached 11 on Mon 23 Nov) -> Ras Tanura
  refinery hit; #24 Sarkozy/Bruni trial order (Tue 24 Nov) -> Greece
  general strike; #25 Gibran resigns (12 Nov) -> EU/UK fragrance fines;
  #28 Colombia car bomb (Mon 23 Nov; the Cartagena siege itself is #15)
  -> Macy's parade postponed; #31 Katz chemical-weapons claim (Tue 24 Nov)
  -> Lamarre-Condon verdict; #35 FBI NCIC breach (Fri 20 Nov) -> Hasakah
  IS bomber; #36 O'Hare radar (Tue 24 Nov) -> 140 garment factories shut;
  #42 Merkury sinking (Sun 22 Nov) -> Cessna crash, Mississippi.
- FIXED: #7 wage 17,500 -> 17,000 taka (AFP/Wikipedia; 12,500 x 1.36 =
  17,000); #23 reworded to the Wed 25 Nov hearing (motion filed 24 Nov);
  #39 Rubin first pictures were Jun 2025 -> Hera's first Didymos
  close-ups, unveiled evening Wed 25 Nov; #49 "braces for" (forecast
  23-24 Nov, source "AI Eye") -> king tides peak Wed 25 Nov morning (CNN).
- CONFIRMED 25 Nov in the same audit: #4 Hormuz (Reuters 25 Nov 09:46
  UTC, exactly the rep time used), #5 Hodeidah (coalition strikes 25 Nov),
  #6 Solomon treaty, #9 Cairo tanker (31 dead), #13 Al-Shati strike,
  #30 Iraq oilfields (Federal Supreme Court ruling 25 Nov), #43 turkey
  pardon, #48 Iowa lead azide detonation.
- DATE CHECK left-outs re-confirmed: Huawei verdict Tue 24 Nov, Senegal
  AFCON Mon 24 Nov, Riyadh tower Tue 24 Nov, COP31 Sun 22 Nov, Nvidia
  surge Mon 23 Nov, Huang return Mon 23 Nov.
