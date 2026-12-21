# Fit research: queue and how-to

Handover from the cloud research thread (19 Dec 2026, rounds 1 to 10). The catalogue had 289 shared groups when it stopped.

## Rules (Ted's decisions)

- Merge models only when a case maker or seller lists them together on one product (title, URL slug or a compatibility list on one SKU). A per-model dropdown is not evidence. Matching specs are never enough.
- Strong: two or more makers, or two or more product lines from one maker. Weak (`"weak": true`, shown as a note, no merge): one listing, or only flexible/rugged/no-name listings, or a major maker sells the models separately.
- Loose pouches, sleeves and travel bags don't count.
- One-way fits (A's cases fit B, B's don't fit A, usually a bigger camera bump): `"fit": "oneway"` with `"cases"` and `"also"`. B keeps its own group and is also listed in A's group (Ted: XR in two groups, "XR only" and "XR + 11").
- Cases that fit both, while other cases fit one only (12 mini / 13 mini lens holes): `"fit": "both"` adds a third group; each model keeps its own.
- Priority (Ted): Apple, Samsung and Nintendo first, then everything else.
- Commit and push straight to main; no PRs.

## How a round runs

1. `python build/build.py` then `python research/tools/make_lists.py` (writes `research/names.txt` and `research/existing.txt`).
2. Give research agents `research/brief.md` and one category each. They return JSON arrays.
3. Check each finding against the rules, then write it as a tuple list in `research/rounds/roundN.py` (see `round9.py`): `(models, weak, sources, note)`. One-way and "both" findings go into `build/fits.json` by hand.
4. `python research/tools/apply_round.py roundN` (adds new fits, upgrades weak ones it replaces, checks names).
5. `python build/build.py && python build/export.py`, update the group count in README.md, `python build/changelog.py "Title" --summary "..."`, commit, `python build/check.py`, push.

Web search was capped at about 200 calls per turn and fetches at about 100 an hour in the cloud; keep each agent to 25 searches and 15 fetches.

## Queue

### Apple (swept in round 11)

- Nothing solid found for: 14 to 17 Pro / Pro Max across generations, 15 / 16 Plus, 16 / 17, AirPods 3 vs 4 (ESR says no), iPad mini (A20 Pro) vs A17 Pro. Recheck only with new sources.

### Samsung (swept in round 12)

- Unbranded listings only, not recorded: A32 5G / M32 5G (Walmart), M23 / F23 (Walmart), M06 / F06 5G (RUNICHA, Flipkart).
- Nothing found for: J7 Pro / J7 (2017), J2 Prime / Grand Prime Plus, J6 / On6, M14 / F14, M36 / F36, S22 / S23, S24 FE / S25 FE, Flip7 / Flip8, Watch6 / Watch7.
- Cadorabo (Digitec, Galaxus) names twin models in its titles across several fitted lines, so it is a good second source. Its belt-clip, outdoor, shoulder-bag and necklace products don't count, and check the sizes: it also names the Nokia 3 and 3.1 together, which differ by 3 mm.

### Nintendo (round 10 found nothing to merge)

- Switch vs Switch OLED: only no-name "compatible with both" listings. DS Lite vs DSi: shells sold separately. Recheck only with new sources.

### Everything else (first pass in round 13)

Done in round 13: G4 / G4 Plus, G6 Play / E5, Desire 530 / 630, Desire 10 Lifestyle / 825, K10 (2018) / K11 Plus, and the Cadorabo twin titles found so far for Huawei, Honor, Lenovo, Oppo, Realme, vivo and Redmi.

Still to do:

- Round 14 swept the same-size pairs from 2018 on for Huawei, LG, Motorola, OnePlus, Oppo, Realme and Redmi where a seller names both. Pixel 9 / 10 checked and kept apart: the camera bar differs.
- Huawei Mate series and Honor numbered 2015-2026. Google Pixel 1-5, Pixel Tablet, Pixel Fold. Sony Xperia 1 / 5 / 10 (II-VII), Asus Zenfone 6-11.
- Motorola: Maxx / DROID Turbo, E6 Plus / E6s (2020; only a per-model listing so far), G9 (India) with G9 Play / E7 Plus.
- LG Stylus 3 / Stylo 3 Plus, G Stylo / G4 Stylus, HTC Desire 626 family, One (M8) variants, Xperia Z3+ / Z3+ dual (cases say Z3+ / Z4 only).
- OnePlus 6T / 6T McLaren, 7 Pro 5G / 7T Pro 5G McLaren.
- Weak notes that a second maker would upgrade: see `research/existing.txt` lines starting `WEAK`.
- Good sources: Cadorabo titles on Digitec, Galaxus, Elkjøp, Elgiganten, Gigantti, MediaMarkt CH and Prisma. eBay, CDW, Newegg, Walmart and Digitec pages refuse plain downloads, so those are read from search results.
- Round 15 covered Infinix, Tecno, Red Magic, OnePlus R / Ace and Edge 2021. Not recorded, no listing confirmed: Tecno Camon 20 / 20 Pro, Moto G 5G / One 5G Ace, Nord 2 / Nord 2T, Realme C53 / Narzo N53 (marketplace sellers only). The OnePlus 8 5G UW (Verizon) has its buttons moved, so ordinary OnePlus 8 cases don't fit; a seller listing naming the T-Mobile and unlocked models together is still needed. Xperia 10 V cases don't fit the 10 VI.
- Next searches (Nillkin, Dux Ducis): 11R / Ace 2, Poco X7 Pro / Redmi Turbo 4, Poco F7 Pro / Redmi K80, Poco F5 Pro / Redmi K60, Poco X4 GT / Redmi Note 11T Pro, Poco F4 GT / Redmi K50 Gaming, Redmi 12C / Poco C55, Honor X9b / Magic6 Lite, Reno5 / Find X3 Lite, Nord CE4 / Oppo K12.
- Round 16 covered Poco, Redmi, Honor and Oppo. Still one Nillkin line only: Poco F5 Pro / Redmi K60, Poco F7 Pro / Redmi K80. Still small sellers only: Poco F4 GT / K50 Gaming, Poco X7 Pro / Turbo 4, Honor X9b / Magic6 Lite, Reno5 Lite and Reno5 Z families, Reno7 Z / Reno8 Lite, A52 / A92, Nord CE4 / K12. Not recorded: Honor X7b 5G (50 MP) (listings don't separate it), Honor 200 Lite / X8b (Techsuit sells them separately), Honor 90 Lite / X50i.
- Techsuit and Avizar (Digitec, Galaxus) name twin models in titles across many fitted lines: good second sources for Honor, Xiaomi and Oppo.
- ESR sweep (Dec 2026): every product title in esrtech.com's sitemap read (2,627 products). Pairs it names on cases: iPhone 14/13, AirPods 5/4, AirPods Pro 2/1, iPad mini 6/7, iPad Air 5/4, Watch 11/10, all already grouped. It sells iPhone 17 Pro and 18 Pro cases separately. Its site has no older Galaxy, Huawei, Kindle or Pixel cases, and searches for those found no ESR listing naming two models.
- iPhone 18 Pro / 18 Pro Max cases fit the 17 Pro / 17 Pro Max one way only (Macworld asked case makers).

## Round 17: whole shop lists
- Read the public product sitemaps of homescreen.pl, MyTrendyPhone (UK), Vopmart and Giztop (about 120,000 products) with `research/tools/shop_match.py`. Every same-size pair they name is now a group or a weak note, apart from those below.
- Left weak on purpose: Zenfone 9 / 10 (Asus sells its own separately), Galaxy A13 5G / A04s (Samsung and OtterBox sell separately), Galaxy S24 / S25 and S24+ / S25+ (Samsung sells separately), Galaxy A26 with A17 / A18 (Tech-Protect also sells an A26-only case), Redmi K80 / Poco F7 Pro (one Nillkin line).
- Skipped: Nothing Phone (3a) / (3a) Pro (different cameras), Galaxy A12 / M12 (0.8 mm thickness difference), iPhone 13 / 13 Pro.
- Missing from the catalogue: Galaxy Buds4 and Buds4 Pro (many shared cases), Oppo Reno14 FS (shares cases with Reno14 F).
- The matcher drops pairs whose sizes differ by more than 0.8 x 0.6 x 0.9 mm, so one-way fits are not covered by it.

## Round 18: case makers and two more shops
- Read the public product sitemaps of Spigen, Ringke, OtterBox, UAG, Poetic, Supcase, i-Blason, TUDIA, Incipio, Nillkin, Dux Ducis, Puro, Hurtel and GSMpunt, pooled with round 17 (about 267,000 listings). b2b.hurtel.com disallows crawling, so it was not read.
- Left weak because major makers sell the models separately: Pixel 9 with 10 and 11, Galaxy Z Fold7 / Fold8 Ultra, Galaxy A26 with A16 / A17 / A18.
- About 45 weak notes rest on one Dux Ducis line each. A second maker would upgrade them.
- Razr 70+ is sold as the Razr+ 2026 in other regions (TechRadar), but no case listing names it yet.
- Seven searches (Cadorabo, Techsuit, Avizar, Nillkin, Imak) for a second maker on the Dux Ducis-only notes found almost nothing for vivo, Oppo, Honor and Realme pairs. Those phones are mostly sold where these makers don't list.
- LG K52 / K62 / Q52 are already one group. Only Dux Ducis Skin Pro adds the K42, so that stays weak.
- Poco F7 Pro / F7 Ultra stays weak: Avizar, Xundd and Bizon sell one case for both, but Nillkin sells them separately.

## Round 19: shops in central Europe, the Netherlands and Scandinavia
- Read the public sitemaps of about 25 more shops (486,000 listings). The most useful were telefontok.hu, mobilonline.sk, obalynamobil.cz and smartphonehoesjes.nl. handyhuellen.de is the same company as smartphonehoesjes.nl, so the two count as one seller.
- Several Shopify shops returned "too many requests" when read ten at a time: casekaro.com, lux-case.co.uk, teknikproffset.se, mobilcovers.dk, 1001coques.fr and kapaver.com are partly read; mybat, case-mate, zagg, speck, tech21, thinborne, panzerglass, dbramante, geckocovers, procase, fintie and cellet not at all. Read them one at a time, with long pauses, and stop at the first refusal.
- gsm-hoesjes.nl disallows crawling, so it was not read.
- Left weak: Redmi Note 14 Pro / Pro+ and Note 15 Pro 5G / Poco M8 Pro (other makers sell them separately); Honor 9X / P Smart Z (fingerprint reader on the side against the back).
- Honor X40 with X9a / Magic5 Lite: the Digitec Imak page timed out, so its model list still needs checking.
- Catalogue gaps seen: Redmi Note 17 Pro+, Oppo Reno13 FS. (The Galaxy A07 5G is already there, as "Galaxy A07".)

## Round 20: Indian and US case shops
- Read casekaro.com (25 of 30+ product files), kapaver.com, mybat.com, case-mate, speck, tech21, panzerglass, thinborne, cellet, procase, fintie and more of lux-case.co.uk, one request every 12 seconds. None refused.
- Casekaro and Hello Swanky share designs, so they count as one seller. Oppo A7 / A5s / A12 stays weak for that reason.
- Galaxy Z Fold7 / Fold8 Ultra is now merged: tech21, Dux Ducis and Bizon each sell one case for both, and the sizes are identical.
- Still weak with one seller: TCL 50 XL / 60 XE NxtPaper (Walmart and Newegg also list one case but block reading), Galaxy F17 with M17 / A17 / A18, Galaxy M55s, vivo V5 / V5s, vivo V9 / V9 Youth, Lenovo Idea Tab 11 / Moto Pad (2026).
- Useful next: Flipkart search and store pages name several models per case and can be read; the rest of casekaro; teknikproffset.se, mobilcovers.dk and 1001coques.fr.

## Round 21: more Danish, Swedish, French and Indian listings
- Finished mobilcovers.dk, 1001coques.fr, zagg, dbramante and geckocovers, and read 45 files each of casekaro.com and 38 of teknikproffset.se, one request every 12 seconds. None refused.
- Flipkart search pages (https://www.flipkart.com/q/<phone>-back-cover) often name every model a case fits, robots.txt allows them, and they read well at one every 8 seconds. Good for finding a second seller on Indian pairs.
- Weak with one seller: Realme 7 / Narzo 20 Pro, Realme 8 5G / 8s 5G, Realme 14x / C75, Oppo A16K / A16e, vivo T1 5G / Y75 5G, vivo V21e / Y73, Xperia 10 VII / VIII, Alcatel 1S / 3L (2021), OnePlus Nord N30 SE / Oppo A79.
- Redmi 17C 4G has no size in the catalogue, so it can't be compared with the 14C and Poco C75.

## Round 22: Flipkart search pages
- Read 214 search pages for phones with a same-size twin, one every 10 seconds. None refused. The titles name every model a case fits, but no-name sellers copy each other, so a merge needs at least four sellers for every pair, plus sizes within 0.3 x 0.3 x 0.5 mm.
- Watch for 4G and 5G names: titles for the Redmi 13C 5G, Redmi Note 11T 5G, Honor Play 40C and iQOO Z10R can look like the Redmi 13C, Redmi Note 11, Honor Play 40 and iQOO Z10. Those were dropped.
- Weak with three sellers: Redmi 14C 5G / A4 5G / Poco M7 / Poco C75 5G, and vivo T1 5G / Y75 5G with Y55 5G / iQOO Z6.
- About 1,700 phones have a same-size twin. The rest are being read in batches.

## Round 23: 329 more Flipkart search pages
- Same rule as round 22: four sellers for every pair, and matching sizes. One page gave a server error, none refused.
- Dropped as misread names: Redmi Note 11 with Poco M4 Pro (titles mean the 11T 5G), Redmi Note 14 with 14 5G (titles mean the 14 SE), Redmi Note 15 Pro with 15 Pro 5G, Honor Play 40 (40C), iQOO Z10 (Z10R), vivo Y28 (Y28s and Y28e).
- Weak: Galaxy A07 4G with M07 / F07, because sellers write only "A07" and that may be the thicker 5G model. Realme Narzo 80x with 14x / P3x / C75. Redmi 13C / C65 with 13C 5G / Poco M6, one seller only.
- Oppo A7 is still left out of the A12 / A11k group.
- Possibly missing from the catalogue, seen in titles: Redmi Note 14 SE, vivo Y28e.

## Round 24: third batch of Flipkart search pages
- 329 more pages, one server error, none refused. Same rule: four sellers for every pair and matching sizes.
- vivo iQOO Z10 (the India model, 163.4 x 76.4 x 7.9) joins the Y300 Pro and T4. Round 22 left it out only because some titles mean the Z10R.
- Dropped: Oppo A7 with A12 / Realme 2, Oppo F9 with Realme 2 Pro (0.5 mm thicker), Oppo A5 with A5 5G and Infinix Note 30 with Note 30 5G (misread names).
- Weak: Tecno Pova 5 with Pova 5 Pro, three sellers.

## Round 25: fourth batch of Flipkart search pages
- 153 more pages (the list of phones with a same-size twin that hadn't been searched ran out). Same rule as before.
- vivo V50 / Z10R stays apart from the Y300 Pro / T4 / iQOO Z10 group.

## Round 26: Amazon, through web search
- Amazon's robots.txt disallows ClaudeBot, GPTBot and other AI crawlers for the whole site, so Amazon pages are not read directly. Web search restricted to amazon.com / .co.uk / .in returns listing titles, which name every model a case fits. Used for the weak notes, one search per set.
- 12 searches so far, 12 upgrades. Still weak: Oppo F17 / A73 (mostly wallets), Tecno Pova 5 / 5 Pro (one listing).
- Seen in titles, not in the catalogue: Oppo Reno12 FS.
- Next: the remaining weak notes in build/fits.json, newest first.
- Round 27: 12 more searches, 11 upgrades. Redmi A1+ / A2+ / Poco C50 / C51 still have only one Amazon listing.
- Round 28: 16 more searches, 13 upgrades. Still weak: OnePlus Nord CE4 / Ace 3V (most listings say CE4 only), Galaxy J4+ / J6+ (no listing names both), Redmi 9A Sport / 9i Sport (one listing).
- Round 29: 16 more searches, 14 upgrades. Weak: Huawei Y6p / Honor 9A (one case and a pouch), Galaxy M13 4G with F13 (many sellers, but the M13 shares a group with the M23 / F23 and only one listing names all four), vivo Y100 with iQOO Z7 (one seller).
- Round 30: 12 more searches, 7 upgrades. Weak: Galaxy A06 / A06 5G (most listings name one), T-Mobile Revvlry+ with Moto G7 Plus (sizes differ by 1.5 mm), Oppo F35 Pro / K14 Plus (search pages only), Edge 70 Plus / Neo (no listing names both). vivo Y16 is already with the Y02s.
- Round 31: 8 more searches, 7 upgrades (Honor 9X joins P Smart Z, Narzo 30 joins Realme 7, 8s 5G joins Realme 8 5G, V21e joins V20 / Y73, A53s 5G and A55 5G join A16, Reno3 joins A91 / F15, K42 joins K52). Redmi 14C / Poco C75 were already together.
- Round 32: 8 more searches, 7 upgrades. Weak: Galaxy A02 / A02s (several listings say they need separate cases).
- Round 33: 8 more searches, 5 upgrades. Honor 9X / 9X Pro kept weak: "Honor 9X" listings mix the global model (P Smart Z twin) with the China model (Y9s twin). Redmi A1 / A2 and Moto G Play (2023) / G Pure were already together.
- Round 34: 8 more searches, 7 upgrades. TCL 30 XE / 30 V kept weak: listings pair them, but the catalogue sizes differ by 1.8 mm in length (check the sizes before merging).
- Round 35: 8 more searches, 6 upgrades. LG Harmony / K20 plus kept weak: listings (including OtterBox) pair them, but the catalogue sizes differ by 1.3 mm in length (check the sizes). Honor X9 / X30 / Magic4 Lite were already together. vivo V19 Neo is named by one listing only.
- Round 36: 8 more searches, 8 upgrades (Chinese and older models: nova 11 Pro / Ultra, K50 / K50 Pro / K60E, iQOO Neo9 / Pro, X100 Pro / X100s Pro, Honor 30 Pro / Pro+, Reno 5G / 10x zoom, V9 / V9 Youth, Xperia Z5 / Z5 Dual).
- Round 37: 8 more searches, 4 upgrades. Kept weak: Galaxy A36 / A56 (many listings pair them, but the sizes differ by 0.7 mm in length and width, which fails the size check), Galaxy Z Flip3 / Flip4 (folded heights differ by 1.5 mm), Xiaomi 14 Civi / Civi 4 Pro (no listing names both). Redmi 13C / Poco C65 were already together.
- Round 38: 8 more searches, 4 upgrades (Red Magic 6 / 6 Pro / 6s / 6s Pro, J7 Prime / On7 2016 / J7 Prime 2, Oppo A5s / A7 / A12 / A11k, Xperia 10 VII / VIII). Kept weak: Poco F7 Pro / Ultra (only wallets name both), Red Magic 7 / 7S (one maker). Note 15 Pro+ / Poco M8 Pro and Galaxy A17 / M17 / F17 were already together. Oppo F9 is 1.5 mm narrower than the A5s group, so it stays apart.
- Round 39: 6 more searches, 2 upgrades (vivo X9 / X9s, Redmi 3 / 3s / 3s Prime). Kept weak: Meizu 18 / 18s (only wallets name both), vivo Z1 Pro / Z1x (one listing). Realme P4 and vivo T5 Pro had no shared listings. vivo V60 / V60e / T4 Pro were already together.
- Round 40: 8 more searches, 3 upgrades (Oppo F17 / A73, Moto X Force / Droid Turbo 2, LG G7 ThinQ / One / Fit). Kept weak: Honor V30 / V30 Pro (wallets only), OnePlus Nord CE4 / Ace 3V (wallets only), Huawei Y6p / Honor 9A (one fitted case), Tecno Pova 5 / 5 Pro (one listing), Galaxy J4+ / J6+ (no listing names both).
- Round 41: 8 more searches, 4 upgrades (Galaxy Grand I9080 / I9082 / Neo, nubia Z70 Ultra / Z70S Ultra, Galaxy S5 mini / mini Duos, BlackBerry Curve 9220 / 9320). Kept weak: Galaxy S III mini / mini VE (pouches only), Galaxy A06 / A06 5G (one listing), Motorola Edge 70 Plus / 70 Neo (no listing names both). Galaxy S5 / S5 Neo were already together.
- Round 42: 8 more searches, 6 upgrades (BlackBerry Bold 9650 / Tour 9630, Pearl 8110 / 8120 / 8130, Storm2 9520 / 9550, 8800 / 8820 / 8830, Huawei Mate X3 / X5, Ulefone Power Armor 18 / 18T / 18 Ultra / 18T Ultra / 19 / 19T). Kept weak: Oppo F35 Pro / K14 Plus (one listing), vivo X Fold / X Fold+ (one listing). The Pearl 8100 stays apart because reviewers say its camera sits differently.
- Round 43: 8 more searches, 2 upgrades (Blackview BV4900 / Pro / s, TCL 50 XL / 50 XL NxtPaper / 60 XE NxtPaper). Kept weak: Meizu 18 Pro / 18s Pro (wallets only), Retroid Pocket 3 / 3+ and Anbernic handhelds (only loose carry cases name both, which aren't fitted cases), Huawei nova 16 Pro / Ultra (no listing names both). Honor Magic4 Lite / X30 / X9 5G were already together.
- Round 44: 8 more searches, 2 upgrades (OnePlus Nord N200 5G joins Oppo A93 5G / A54 5G / A74 5G, OnePlus Nord N20 SE joins the Oppo A57 4G group). Kept weak: Honor 600 Lite / 600e (only one linked listing), vivo Y02 / Y16 (listings pair the Y16 with the Y02s, not the Y02), OnePlus Nord N300 (one listing), Nord CE6 Lite / Realme P4x (wallets only). The vivo Y51 Pro group and OnePlus Nord 6 / Turbo 6 group were already together.
- Round 45 (tablets): 8 searches, 7 upgrades (Galaxy Tab 4 8.0 / 3G / LTE, Tab 4 7.0 / 3G / LTE, Tab 3 10.1 P5200 / P5210 / P5220, Tab S 10.5 / LTE, Tab 2 10.1 P5100 / P5110, Tab 2 7.0 P3100 / P3110, Lenovo Tab P11 5G joins P11 / P11 Plus). Kept weak: Galaxy Tab S6 / S6 5G (only one listing names the 5G model; most name the T865 LTE model).
- Round 46 (e-readers and tablets): 8 searches, 5 upgrades (Kindle Oasis 2nd / 3rd gen, Kobo Libra 2 / Colour, Huawei MatePad 11 2021 / 2023, Lenovo Legion Y700 2023 / 2025, Boox Palma / Palma 2). Kept weak: Fire HD 8 2016 / 2017 (listings pair them, but our sizes differ by 2 mm in thickness, which may be a data error), Fire 7 2015 / 2017 (1 mm thickness difference), Galaxy Tab A 8.0 2017 / 2018 (listings say they need different cases), Kobo Libra H2O (much thinner in our data).
- Round 47 (watches): 4 searches, 2 upgrades (Fitbit Charge 5 / 6, Garmin Forerunner 245 / 245 Music). Kept weak: Fitbit Versa / Versa Lite (several bumpers name both, but other sellers say Versa Lite bumpers don't fit the Versa), Amazfit GTR 2 / 2e (1 mm thickness difference). Still to search: Amazfit GTS 2 / 2e, GTR 3 / 3 Pro, Garmin fenix 7 / epix Pro families, Honor Watch 6 / 6 Plus, Huawei Watch GT and Fit families, Xiaomi bands, Fitbit Inspire and Charge 3 / 4, and the remaining tablets.
- Round 48 (watches): 8 searches, 6 upgrades (Amazfit GTS 2 / 2e / 3, Garmin fenix 7 / 7 Pro / epix Pro 47mm, fenix 7X / 7X Pro / epix Pro 51mm, fenix 7S / 7S Pro / epix Pro 42mm, Amazfit GTR 3 / 3 Pro, Fitbit Charge 3 / 4). The Charge 4 has no size in our data, so its size check was skipped. Kept weak: Huawei Watch GT 4 / GT 5 46mm (no listing names both; a seller says sizes differ), Huawei Watch Fit 3 / 4 (no listing names both).
- Round 49 (watches and tablets): 8 searches, 3 upgrades (Garmin Venu 2 / vivoactive 4, Oppo Pad 4 Pro joining OnePlus Pad 2 Pro / Pad 3, Galaxy Tab Active Pro joining Tab Active4 Pro / Active5 Pro). Kept weak: Fitbit Inspire 2 / 3 (listings pair them, but our sizes differ by 2.3 mm in length), Xiaomi Smart Band 8 / 9 (already grouped), Mi Band 3 / 4 (only straps with bumpers, and no Mi Band 4 size), Honor Watch 6 (no listings found), Galaxy Tab S9 / S9 FE / S10 FE (not size-checked yet).
- Round 50 (Amazfit Bip and Huawei watches): 6 searches, 4 new shared groups (Amazfit Bip / Bip Lite, Bip S / S Lite, Bip U / U Pro, Bip 3 / 3 Pro). No pairing found: Huawei Watch GT 3 Pro 46mm / GT 3 Porsche Design, GT 4 41mm / GT 5 41mm. Galaxy Tab S9 / S9 FE / S10 FE / S10 Lite were already grouped.
- Round 51 (same-size watches): 8 searches, 5 new shared groups (Garmin Forerunner 255 / 255 Music, Forerunner 955 / 955 Solar, fenix 6 / 6 Pro, Amazfit T-Rex / T-Rex Pro, Redmi Watch 5 Active / 5 Lite). Notes only: Garmin Instinct 2 / 2 Solar and Forerunner 645 / 645 Music (one maker each). No pairing found: Galaxy Watch Active2 / Active2 Aluminum. About 80 more same-size watch pairs are still unsearched (Garmin MARQ, Instinct, Descent, Polar, Huawei, Honor).
- Round 52 (same-size watches): 8 searches, 2 new shared groups (Garmin Forerunner 255S / 255S Music, fenix 6S / 6S Pro). No pairing found: Honor Watch GS 3 / GS 4, Huawei Watch Fit / Fit Elegant, Polar Ignite / Ignite 2, Amazfit Active 2 / Active 2 Premium, Garmin Venu 3S / Venu 4 41mm. Listings say OnePlus Watch 2 and 2R need different cases.
- Round 53 (same-size Garmin watches): 8 searches, 5 new shared groups (Instinct / Instinct Solar, Instinct 3 AMOLED 45mm / Solar 45mm, fenix 5X / 5X Plus, Forerunner 165 / 165 Music, Forerunner 45 / Swim 2). Note only: Instinct 2S / 2S Solar (one maker). No pairing found: vivoactive 3 / Approach S40, Forerunner 235 / 630.
- Round 54 (same-size Garmin watches): 8 searches, 2 new shared groups (Descent G1 / G1 Solar / G2, Instinct 3 AMOLED 50mm / Solar 50mm), and fenix 7 Solar / 7 Sapphire Solar joined the fenix 7 group. Note only: epix (Gen 2) / fenix E 47mm with fenix 7 (one maker). No case pairing found: fenix 8 AMOLED 47mm / quatix 8 (only metal side strips), fenix 8 51mm / tactix 8, Forerunner 570 47mm / 970 (named in summaries but no listing link), fenix 5 / quatix 5, fenix 6X Pro / Enduro.
- Round 55 (same-size watches): 8 searches. fenix 7X Solar / 7X Sapphire Solar joined the fenix 7X group, and fenix 7S Solar / 7S Sapphire Solar joined the fenix 7S group. No pairing found: Polar Grit X / X2, Pacer / Pacer Pro, Huawei Watch 6 / 6 Pro (only GT 6 Pro listings), GT 2 Pro / GT 2 Porsche Design, Redmi Watch 2 / Poco Watch, Amazfit Balance 2 / 2 XT (one unlinked listing).
- Round 56 (same-size watches): 8 searches, 1 new shared group (Garmin vivomove Luxe / Style). Notes only: Xiaomi Watch Color 2 / S1 Active (TenCloud only), Redmi Watch / Mi Watch Lite (Senter only). No pairing found: Garmin MARQ first-generation editions (listings are for MARQ Gen 2, a single model here), Descent Mk2 / Mk2i, Mi Watch Revolve Active / Color Sports, Galaxy Watch Active2 / Active2 Aluminum.
- Round 57 (same-size watches): 8 searches, no new shared groups. Notes only: Polar Vantage M / M2 (one listing), Huawei Watch GT Runner / GT 3 SE (two listings, possibly one maker). Gear S3 frontier / classic LTE: listings name the Wi-Fi models only, so the LTE groups stay apart. No pairing found: Suunto Vertical / Vertical 2, Huawei Band 3 Pro / 4 Pro, Honor Band 4 / 5, Oppo Watch 3 / SE, Huawei Watch GT 6 41mm / GT 7 41mm.
- Round 58 (same-size e-readers and handhelds): 8 searches, 5 new shared groups (Boox Note Air3 / Air3 C / Air4 C, Boox Go 7 / Go Color 7 / Go Color 7 Gen II, ROG Xbox Ally / Ally X, Retroid Pocket Mini / Mini V2, PSP-2000 / PSP-3000). Kindle Paperwhite 12th gen and Signature Edition were already grouped with the Colorsoft. No Kids Edition listings found for Kindle 10th gen. Legion Go S / Go S (SteamOS): same hardware, but listings only say "Legion Go S"; still to note.
- Round 59 (same-size handhelds and e-readers): 8 searches, 5 new shared groups (Retroid Pocket 3 / 3+, Anbernic RG353P / RG353PS, Razer Edge / Edge 5G, Boox Tab Ultra / Ultra C / Ultra C Pro, Boox Nova Air / Air C). No pairing found: AYANEO 2 / 2S (separate listings for each), Legion Go 2 / Go 2 (SteamOS) and GPD Win 4 by year (listings don't name the version).
- Round 60 (same-size handhelds and e-readers): 8 searches, 4 new shared groups (Anbernic RG353V / RG353VS, RG351P / RG351M, RG ARC-D / ARC-S, Boox Note Air / Air2 / Air2 Plus). TrimUI Brick / Brick Hammer: one maker only, and no listing link to cite yet. No pairing found: GPD Win Mini 2023 / 2024 (2024 cases say they don't fit 2025, nothing names 2023), AYANEO Air / Air 1S, Kindle 4 / 5.
- Round 61 (same-size e-readers and tablets): 8 searches, 4 new shared groups and 1 join (Kindle DX / DX Graphite, Fire HDX 8.9 2013 / 2014, iPad Air 2 / Pro 9.7, Boox Poke2 / Poke3; Paperwhite Kids 12th gen joined the Colorsoft / Paperwhite 12th gen group). Notes only: Colorsoft Kids with that group (one maker), Boox Max Lumi / Lumi2 (one listing). Listings say Kindle Fire HD (2013) and Fire HD 7 (2014) need different cases, though our data gives them the same size; worth checking their dimensions. Boox Nova2 / Nova3 / Nova3 Color: the one maker sells a separate size for each model, so they stay apart.
- Round 62 (same-size tablets): 8 searches, 7 new shared groups (Honor Pad X8 Pro / X9, Doogee T30 Pro / T30S / T30SE, Doogee Tab A9 / A9 Pro, Blackview Tab 12 / 12 Pro, Blackview Tab 8 / 8E, Doogee U10 / U10 Pro / U9, Honor MagicPad 2 12.3 / Pad GT Pro). No pairing found: Cubot Tab 20 / Tab 60 (each has its own cases).
- Round 63 (same-size tablets and e-readers): 8 searches, 6 new shared groups (MatePad Pro 13.2 2023 / 2025, MatePad Air 2024 / 12 X, Lenovo Tab 2 A8-50 / Tab3 8, TCL NxtPaper 11 / Tab 11, PocketBook InkPad 3 / 3 Pro / Color, NVIDIA Shield Tablet / K1). Notes only: the 2025 MatePad Air and 12 X with that group (one sleeve), Galaxy Tab S6 / S6 5G (one listing). No pairing found: Lenovo Idea Tab Pro / Moto Pad 60 Pro, Tab3 8 Plus. The Shield Tablet LTE stays apart, because a listing says its SIM slot isn't cut out.
- Round 64 (same-size e-readers and tablets): 8 searches, 6 new shared groups (PocketBook InkPad 4 / Color 2, Verse / Verse Pro / Verse Pro Color, Era / Era Color, Basic Lux 2 / Touch Lux 4 / Touch Lux 5 / Touch HD 3 / Color, Lenovo Tab 2 A10-70 / Tab3 10, Ulefone Tab A11 / A11 Pro). Notes only: MatePad Pro 12.2 2024 / 2025 (one listing). PocketBook Basic Lux 4 isn't named in those listings, so it stays apart. No pairing found: Oukitel OT6 / OT6 Pro.
- Round 65 (older Samsung, Sony and Lenovo tablets): 8 searches, 5 new shared groups (Galaxy Tab Pro 8.4 / LTE, Tab S 8.4 / LTE, Note 8.0 / Wi-Fi, Note 10.1 N8000 / N8010 / N8020, Tab Pro 10.1 / LTE). No pairing found: Xperia Z4 Tablet LTE / WiFi and Xperia Z2 Tablet LTE / WiFi (listings name the tablet but not both versions), Yoga Tablet 10 / 10 HD+ (only a keyboard cover names both).
- Round 66 (older Galaxy Tab models): 8 searches, 5 new shared groups (Tab 10.1 P7500 / P7510, Tab 8.9 P7300 / P7310, Tab 7.0 Plus P6200 / P6210, Tab 3 7.0 T210 / T211, Tab 3 Lite T110 / T111 / T113 / T116). Notes only: the Tab 8.9 LTE models with that group (one listing), Tab 7.7 P6800 / P6810 (one maker). No pairing found: Tab A 7.0 (2016) / Tab J, Tab Active T360 / T365.
- Round 67 (Acer, Asus, BlackBerry and Huawei tablets): 8 searches, 5 new shared groups (Transformer Pad TF300T / TF300TG, ZenPad 8.0 Z380C / KL / M, ZenPad 10 Z300C / Z300M, MediaPad M5 10 / M5 10 Pro, MediaPad M6 10.8 / MatePad 10.8). Notes only: Acer Iconia A500 / A501 (one listing). Worth checking our data: listings pair the Transformer Prime TF201 with the Infinity TF700T, but our catalogue has "Transformer Prime TF700T" and no TF201, so that group was left alone. No pairing found: BlackBerry PlayBook / 4G LTE PlayBook.
- Round 68 (Honor, Huawei, Lenovo and Oukitel tablets): 8 searches, 5 new shared groups (Honor Pad X8 / X8 Lite, Huawei Enjoy Tablet 2 / MatePad T 10s / MatePad SE, MatePad Pro 10.8 2019 / 2021, MatePad 10.4 2020 / 2022, Lenovo IdeaTab S6000F / H / L). Notes only: one listing names the Honor Pad X8 models with the Huawei T 10 range, and Lenovo Tab 2 A7-10 / A7-20 (one listing). No pairing found: Honor Pad 6 / X6, Lenovo Pad / Moto Tab G70, Oukitel RT5 / RT9.
- Round 69 (Huawei and Honor tablets): 8 searches, 4 new shared groups (MediaPad T1 7.0 / T2 7.0, MediaPad M2 7.0 / T2 7.0 Pro, Honor Pad V9 / GT, Honor Pad 10 / 20). No pairing found: MediaPad X1 / X2, MediaPad 10 Link / Link+ (universal cases only), Honor Tab 5 / Pad 5 8 (a screen protector, not a case). Honor MagicPad 3 13.3 cases also name a "3 Pro 13.3", which the catalogue doesn't have (it lists a MagicPad 3 Pro 12.3).
- Round 70 (TCL, Doogee, OnePlus, vivo and Ulefone tablets): 8 searches, 4 new shared groups (TCL Tab 10L Gen 2 / Gen 3, Tab 11 FE / Tab 11 Gen 2 / NxtPaper 11 Gen 2, Doogee T20 Ultra / T40 Pro, Doogee T30 Ultra / T40). Cases also name the T30 Ultra and T40 with the T30 Pro / T30S / T30SE group, but our sizes differ by 0.7 mm in width, so they stay apart. Notes only: OnePlus Pad 3 / Pad 4 (one maker). No pairing found: TCL Tab 10s / NxtPaper 10s, vivo Pad2 / iQOO Pad, Ulefone Tab A10 / A10 Pro.
- Round 71 (Blackview, Oscal, Doogee, Oukitel and Acer tablets): 8 searches, 3 new shared groups (Blackview Tab 8 WiFi / Tab 70 WiFi / Oscal Pad 60, Doogee T20mini / T20mini Pro, Doogee Tab A9+ / A9 Pro+). Notes only: Blackview Tab 60 Pro / Tab 60 WiFi, Oscal Pad 70 with the Tab 8 WiFi group, Acer Iconia A1-810 / A1-811 (one listing each). No pairing found: Blackview Tab 5 / Tab 50 WiFi, Blackview Mega 2 / Mega 2 WiFi, Oukitel OT12 / OT9 (universal cases only), Doogee U11 Pro with the Tab A9+ pair.
- Round 72 (Umidigi, Samsung, LG, Sony, Motorola, Toshiba and Kobo): 8 searches, 3 new shared groups (Umidigi G1 Tab / G2 Tab, Galaxy Note Pro 12.2 / LTE with Tab Pro 12.2 / LTE, LG G Pad 10.1 / LTE). Notes only: G3 Tab Ultra with the G1 / G2 Tab, Note Pro 12.2 3G, P1000 / P1010 Galaxy Tab, Kobo Glo / Glo HD (one listing each). Worth checking our data: four makers list one case for the Umidigi G1, G2 and G3 Tab, but our G3 Tab is 1.4 mm thicker, so it was left out. No pairing found: Xperia Tablet Z / Z LTE, Motorola Xoom variants, Toshiba Excite 10 (the AT300 isn't in the catalogue).
- Round 73 (Lenovo and Motorola tablets, cut short by the search limit): 2 searches. Notes only: Lenovo Idea Tab Pro Gen 2 / Moto Pad 70 Pro (rotating cases, one named maker). No pairing found: Lenovo Tab / Moto Pad 60 Lite. Not searched yet: Moto Pad 60 Neo / Pad 2026, vivo Pad3 Pro / iQOO Pad2 Pro, Honor MagicPad 4 / MagicPad 3 Pro 12.3, Asus ZenPad 3 8.0 / 3S 8.0, Memo Pad 7 ME572C / CL, Boox Note2 / Note3.
- Round 74 (Lenovo, Motorola, vivo, Honor, Asus and Boox): 8 searches, 3 new shared groups (Lenovo Idea Tab / Idea Tab 11 / Moto Pad 60 Neo, Asus Memo Pad 7 ME572C / ME572CL, Boox Poke5 / Go 6). Notes only: Honor MagicPad4 / MagicPad 3 Pro 12.3, Boox Note2 / Note3 (one maker each). Worth checking our data: "Lenovo Idea Tab" and "Lenovo Idea Tab 11" look like the same tablet, and cases name a "Moto Pad 2026" that the catalogue doesn't have. Go 6 Gen II cases also fit the Go 6, but our sizes differ by 1 mm. No pairing found: vivo Pad3 Pro / iQOO Pad2 Pro, ZenPad 3 8.0 / 3S 8.0, Boox Max3 / Tab X.
- Round 75 (Acer, Asus, Boox and Oppo): 8 searches. The Boox Leaf2 and Page joined the Go 7 / Go Color 7 group, since many makers list one case for all of them. Notes only: Acer Iconia A3-A20 / A3-A20FHD (one listing). No pairing found: Acer Iconia A100 / A101, Iconia A14 / X14, Asus Fonepad 7 FE375 variants, Memo Pad HD7 16 / 8 GB (cases name only the ME173X), Boox Nova / Nova Pro (per-model size choices only), Oppo Pad 5 / Pad 6.
- Round 76 (Dell, HTC, Sony, Ulefone, Prestigio and Toshiba): 8 searches. Notes only: Toshiba Excite Pro / Pure / Write (one listing). No pairing found: Dell Streak 7 / Wi-Fi, HTC Flyer / Wi-Fi, Sony Tablet S variants, Ulefone Armor Pad 4 Ultra / Thermal, Armor Pad 5 Pro / Ultra, Armor Pad 2 / 3 Pro (Ulefone's own holsters are sold per model), Prestigio MultiPad variants (sleeves only).
- Round 77 (Kindle, PocketBook, Xiaomi, Poco, vivo and Samsung): 8 searches, 5 new shared groups (Kindle Paperwhite 2026 / Signature Edition 2026, PocketBook 624 / 626 Touch Lux 2 / 626 Plus Touch Lux 3, PocketBook 622 / 623, Xiaomi Mi Pad 2 / 3, Poco Pad C1 / Redmi Pad 2 9.7). Cases also name the PocketBook 624 with the 622 / 623, but our 622 / 623 are 1.2 mm thicker, so they stay apart. The Paperwhite Kids 2026 wasn't named in these listings. No pairing found: Kindle 2026 / Kids 2026, vivo Pad5 / iQOO Pad5 / Pad3, Galaxy Tab Active / LTE.
- Round 78 (Kindle Fire, Motorola, Huawei, Xiaomi, nubia, TCL, Doogee and Cubot): 8 searches, 2 new shared groups (Redmi K Pad / Xiaomi Pad Mini, Xoom 2 Media Edition MZ607 / Droid Xyboard 8.2 MZ609). No pairing found: Kindle Fire HD 8.9 / LTE, MatePad T 10 / C5e, nubia Red Magic Nova / Pad Pro, TCL Tab 10L / Tab 10 HD 4G (per-model size choice only), Doogee U11 Pro / Tab G6 (one listing, no link returned), Cubot Tab 60 / 65.
- Round 79 (handhelds): 16 searches, 3 new shared groups (Anbernic RG Vita / Vita Pro, OneXPlayer X1 / X1 Pro, TrimUI Brick / Brick Hammer). Notes only: GPD XP / XP Plus, GPD XD / XD Plus and Legion Go S / Go S (SteamOS), one listing each. No listing names both models: AYANEO Pocket Micro / Classic, AYANEO Air / Air 1S, AYANEO 2 / 2S (separate Voikoli cases), AYN Loki Zero / Max, Evercade Nexus / 64 Edition, KONKR Pocket FIT / Elite, Legion Go 2 / SteamOS, and the GPD Win Mini, Win 4 and Win Max 2 years (cases name the model, not the year). Laptops: only the MacBooks have sizes, and all same-size MacBooks are already grouped.
- Round 80 (shop product lists): read the sitemaps of Mobile Fun, MobileZap, Mobiletech.ie and coque-telephone.fr (about 15,700 products), then handyhuellen.de, smartphonehoesjes.nl and fonu.de (about 91,600 products). `shop_match.py` now reads any `gen_*.xml` sitemap and knows the German and Dutch words for case. 1 new shared group (Galaxy A35 / A55, two case lines) and a note for Redmi Note 14 Pro 4G with the 5G models. The rest were screen films, straps or pairs already left weak on purpose (S24 / S25, A16-A26, Pixel 9 / 10 / 11). caseonline, kwmobile, cover-discount, phonenatic and gsmsklep show bot checks, so they were skipped.
- Round 81 (Walmart and eBay listings, found through web search, as second sellers for one-seller notes): 16 searches, 4 new shared groups (Fitbit Versa / Versa Lite, Galaxy S5 / S5 Neo, Polar Vantage M / M2, Surface RT / Surface 2). Several sellers also sell one case for these, but our sizes disagree, so they stay notes: Moto G7 Plus / T-Mobile Revvlry+ (our Revvlry+ is 1.5 mm longer, but it is a rebadged G7 Plus), TCL 30 XE / 30 V (1.8 mm), Galaxy Tab A 8.0 2017 / 2018 (5.5 mm), Amazon Fire 7 2015 / 2017 (1 mm), Amazfit GTR 2 / 2e (1 mm thick), Kobo Libra H2O / 2 / Colour (up to 4 mm thick). No second seller: Garmin Instinct 2, fenix 7 / epix, Forerunner 645, Galaxy A02 / A02s. Moto G Play 2023 / G Pure was already grouped.
