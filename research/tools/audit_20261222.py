# Fixes from the 2026-12-22 double-check of every Apple and Samsung shared group.
import json
p='build/fits.json'; F=json.load(open(p,encoding='utf-8'))
def get(ms):
  r=[f for f in F if set(f['models'])==set(ms)]; assert len(r)==1,(ms,len(r)); return r[0]
def S(n,u): return {"name":n,"url":u}
e=get(["AirPods 4","AirPods 4 with Active Noise Cancellation","AirPods 5"])
e['sources']=[s for s in e['sources'] if not s['name'].startswith('ESR')]+[S("Best Buy (UAG, AirPods 5 / AirPods 4)","https://www.bestbuy.com/product/uag-airpods-5-case-2026-airpods-4-case-2024-with-secure-latch-detachable-carabiner-plasma-olive-drab/J39HZJZWTX")]
e['note']="Best Buy sells one cover for both AirPods 4 models. Spigen and UAG each sell one case for the AirPods 5 and AirPods 4, and Apple lists the same case size for both. ESR says its AirPods 4 cases don't close properly on the AirPods 5, so check the lid shuts"
e=get(["Galaxy Z Fold7","Galaxy Z Fold8 Ultra"]); e['weak']=True
e['note']="tech21, Dux Ducis and Bizon list one case for both, but Thinborne, Gorilla Cases and Android Central say Fold7 cases don't fit the Fold8 Ultra properly, so they are kept apart"
e=get(["Galaxy Note10","Galaxy Note10 5G"]); e['weak']=True
e['note']="Tech21 sells one case for the Note10 and Note10 5G. No second maker's listing was found"
e=get(["Galaxy Note20","Galaxy Note20 5G"]); e['sources'].append(S("Amazon (Androgate)","https://www.amazon.com/Galaxy-Note-Case-Androgate-Blue/dp/B08JCH41CB"))
e['note']="Spigen and Androgate each sell one case for the Note20 and Note20 5G"
e=get(["Galaxy S20+","Galaxy S20+ 5G"]); e['sources'].append(S("Best Buy (Samsung Silicone Cover)","https://www.bestbuy.com/product/samsung-silicone-cover-case-for-galaxy-s20-and-s20-5g-white/J3ZYGCRC3X/sku/10225338"))
e['note']="OtterBox and Samsung each sell one case for the S20+ and S20+ 5G"
e=get(["Galaxy F62","Galaxy M62","Galaxy M51"]); e['weak']=True
e['note']="Some flip/wallet cases name the M51, F62 and M62, but fitted cases (Spigen, SZYZ) list only the F62 and M62"
e=get(["Galaxy A11","Galaxy M11"]); e['weak']=True
e['note']="Several Cadorabo cases name both the A11 and M11, but the M11 is 1 mm thicker, so they are kept apart"
e=get(["iPhone 7 Plus","iPhone 8 Plus","iPhone 6 Plus","iPhone 6s Plus"]); e['sources'].append(S("eBay (Spigen Thin Fit, 8/7/6s/6 Plus)","https://www.ebay.com/itm/353356764710"))
e=get(["Galaxy M31","Galaxy F41","Galaxy M31 Prime","Galaxy M30s","Galaxy M21","Galaxy M21s"])
e['note']="Asuwish, XBS-Better and a leather stand case each name several of these models. Asuwish's listing leaves out the M21 2021, which Flipkart sellers list with the M30s and M21"
e=get(["iPhone 13","iPhone 14","iPhone 15","iPhone 16e","iPhone 17e"])
e['note']=e['note'].replace("16e and 17e cases don't fit","Cases made only for the 16e and 17e don't fit")
open(p,'w',encoding='utf-8',newline='\n').write('[\n'+',\n'.join(json.dumps(x,ensure_ascii=False) for x in F)+'\n]\n')
print('ok')
