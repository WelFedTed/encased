"""Round 11 (19 Dec 2026, run on Ted's PC): Apple. "both" findings are applied by the code at the bottom:
  python research/rounds/round11.py   (from the repo root)"""
import json
def S(n,u): return {"name":n,"url":u}
R=[
(["Apple Watch Series 7 41mm","Apple Watch Series 8 41mm","Apple Watch Series 9 41mm"],0,[S("UAG (Scout)","https://www.urbanarmorgear.com/products/scout-watch-case-45mm-for-apple-watch"),S("Spigen India (Ultra Hybrid)","https://spigen.in/products/apple-watch-series-9-8-741mm-ultra-hybrid-2-case-cover")],"UAG and Spigen each sell one 41mm case for the Series 7, 8 and 9"),
(["iPhone 13 Pro","iPhone 14 Pro","iPhone 15 Pro"],1,[S("Staples (OtterBox Defender, 77-97945)","https://www.staples.com/otterbox-defender-magsafe-case-for-iphone-13-pro-iphone-14-pro-iphone-15-pro-shock-absorbing-black-77-97945/product_IM1SL0663")],"Only one rugged OtterBox Defender names the 13 Pro, 14 Pro and 15 Pro together; OtterBox's other cases are sold for each model"),
(["Apple Watch Series 10 46mm","Apple Watch Series 12 46mm"],1,[S("UAG (Scout)","https://www.urbanarmorgear.com/products/scout-watch-case-for-apple-watch-10-46mm")],"UAG lists its 46mm Scout for the Series 10 and 12, but Spigen sells Series 12 cases on their own"),
]
A11=["iPad Air (4th gen)","iPad Air (5th gen)","iPad Air 11 (M2)","iPad Air 11 (M3)","iPad Air 11 (M4)"]
P11=["iPad Pro 11 (1st gen)","iPad Pro 11 (2nd gen)","iPad Pro 11 (3rd gen)","iPad Pro 11 (4th gen)"]
A13=["iPad Air 13 (M2)","iPad Air 13 (M3)","iPad Air 13 (M4)"]
P12=["iPad Pro 12.9 (3rd gen)","iPad Pro 12.9 (4th gen)","iPad Pro 12.9 (5th gen)","iPad Pro 12.9 (6th gen)"]
BOTH=[
(["iPad Air","iPad Air 2","iPad Pro 9.7","iPad (5th gen)","iPad (6th gen)"],[S("Speck (Balance Folio)","https://speckproducts.com/products/ip2017-bf"),S("Speck (Case-E)","https://speckproducts.com/products/case-e-9-7-inch-ipad-kid-friendly-cases"),S("Targus (Pro-Tek, all but the first Air)","https://www.targus.com/za/prd/12115-9-13")],"Multi-fit folios for every 9.7in iPad from the Air on. Form-fitted cases are sold for each model"),
(["iPad Pro 10.5","iPad Air (3rd gen)","iPad (7th gen)","iPad (8th gen)","iPad (9th gen)"],[S("Best Buy (Targus Pro-Tek)","https://www.bestbuy.com/product/targus-pro-tek-antimicrobial-case-for-ipad-9th-8th-and-7th-gen--10-2-ipad-air-10-5-and-ipad-pro-10-5-purple/J7QXPVCCZX"),S("Best Buy (Targus Click-In)","https://www.bestbuy.com/product/targus-click-in-rotating-case-for-ipad-9th-8th-7th-gen--10-2-inch-ipad-air-10-5-inch-and-ipad-pro-10-5-inch-black/J7QXPVJ7R5"),S("Staples (Targus VersaVu)","https://staples.com/targus-thz855gl-versavu-polyurethane-cover-for-10-2-ipad-8th-7th-gen-10-5-ipad-air-10-5-ipad-pro-black/product_IM18GB764")],"Targus multi-fit folios for the 10.2in and 10.5in iPads. Form-fitted cases are sold for each size"),
(["iPad mini (1st gen)","iPad mini 2","iPad mini 3","iPad mini 4","iPad mini (5th gen)"],[S("Staples Canada (Targus Pro-Tek)","https://www.staples.ca/products/2942246-en-targus-pro-tek-case-for-ipad-mini-gen-5-4-3-2-1-black"),S("Targus (VersaVu Slim)","https://au.targus.com/products/versavu-slim-ipad-mini-gen-4-3-2-1-rotating-stand-case-red-thz69403gl"),S("Targus (Click-In)","https://www.targus.com/za/prd/13835-9-13")],"Targus multi-fit folios for every 7.9in iPad mini. Form-fitted cases are sold for mini 1 to 3 and mini 4 and 5"),
(P11+A11,[S("Targus (VersaVu Classic)","https://us.targus.com/products/versavu-classic-case-ipad-air-10-9-inch-ipad-pro-11-inch-thz867gl"),S("CDW (UAG Metropolis, Air 4th/5th and Pro 2nd/3rd gen)","https://m.cdw.com/product/uag-rugged-case-for-ipad-air-10.9-5th-4th-gen-ipad-pro-11-3rd-2nd/6418242")],"Multi-fit folios for the 10.9in and 11in Air and the 2018 to 2022 Pro 11. Form-fitted cases are sold for the Air and the Pro separately"),
(P12+A13,[S("Best Buy (Targus Click-In)","https://www.bestbuy.com/product/targus-click-in-rotating-case-hook-loop-closure-for-ipad-air-13m4m3m2-and-ipad-pro-12-96th-5th-4th-3rd-gen--black/J7QXPVCV9S"),S("CDW (Targus VersaVu Classic)","https://www.cdw.com/product/targus-versavu-classic-case-for-ipad-air-13-inch-m4-m3-m2-and-ipad-p/7956964"),S("Best Buy (ZUGU, 3rd and 4th gen Pro)","https://www.bestbuy.com/product/zugu-slim-protective-case-for-apple-ipad-air-13-m2-m3-m4-2024-2025-2026-and-ipad-pro-12-9-3rd-4th-generation-2018-2020-pine/J3R8K8TG93")],"Multi-fit folios for the Air 13 and the 2018 to 2022 Pro 12.9. Form-fitted cases are sold for the Air and the Pro separately"),
]
if __name__ == '__main__':
  p='build/fits.json'; f=json.load(open(p,encoding='utf-8'))
  for ms,src,note in BOTH:
    if any(e['fit']=='both' and set(e['models'])==set(ms) for e in f): continue
    f=[e for e in f if not (e.get('weak') and set(e['models'])<=set(ms))]   # weak notes this replaces
    f.append({"models":ms,"fit":"both","sources":src,"note":note})
  open(p,'w',encoding='utf-8',newline='\n').write('[\n'+',\n'.join(json.dumps(e,ensure_ascii=False) for e in f)+'\n]\n')
