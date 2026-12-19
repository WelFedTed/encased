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

### Next up (Apple; the cloud sweep ran out of searches)

- iPhone one-way and shared fits not yet recorded: 14 Pro / 15 Pro, 14 Pro Max / 15 Pro Max, 15 Pro / 16 Pro, 15 / 16 / 16 Plus, 16 / 17, 17 Air, iPhone 5c, 13 vs 14 direction (the agood guide says 13 cases fit the 14 but not the reverse; OtterBox sells one 13/14/15 case).
- iPad: Air 13 (M2-M4) as one-way guests of iPad Pro 12.9 (4th gen)? (only ZUGU so far, weak), iPad 10th gen vs Air, iPad mini (A20 Pro) vs mini 6/A17 Pro.
- Apple Watch: Series 10 vs 11, Ultra generations. 40/41 and 44/45 stay weak unless a hard case lists both sizes.
- AirPods 3 vs 4, MacBook Pro 14 M1 Pro vs later.

### Samsung (left from round 10)

- Galaxy S6-S10, Note 3-9, A 2014-2018, S22 5G / S23, S24 / S25 (weak, could upgrade), S24 FE / S25 FE, Z Fold / Fold 5G.
- Watch6 / Watch7: Spigen uses a dropdown; user reports say 4/5/6 cases fit the 7 poorly. No group yet.
- Watch Ultra 47mm vs Ultra 2: separate cases (only bands shared). No group.

### Nintendo (round 10 found nothing to merge)

- Switch vs Switch OLED: only no-name "compatible with both" listings. DS Lite vs DSi: shells sold separately. Recheck only with new sources.

### Everything else

- Huawei Mate / P series and Honor numbered 2015-2026.
- Google Pixel 1-5, Pixel Tablet, Pixel Fold.
- Sony Xperia 1 / 5 / 10 (II-VII), Asus Zenfone 6-11.
- Older Motorola still unchecked: Moto X Force / Droid Turbo 2, Moto Maxx / DROID Turbo, Moto G4 / G4 Plus, E5 Play / E5 Cruise, G6 Play / E5, E6 Plus / E6s (2020), G9 (India) with G9 Play / E7 Plus.
- Older LG / HTC / Sony: K30 / K10 (2018), Stylus 3 / Stylo 3 Plus, Stylo 2 / Stylus 2 / Stylus 2 Plus, G Stylo / G4 Stylus, HTC Desire 626 family, Desire 530 / 630, HTC 10 / 10 Lifestyle, One (M8) variants, Xperia Z3+ / Z3+ dual.
- OnePlus 6T / 6T McLaren, 7 Pro 5G / 7T Pro 5G McLaren.
- Weak notes that a second maker would upgrade: see `research/existing.txt` lines starting `WEAK`.
