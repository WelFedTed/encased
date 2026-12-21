def S(n,u): return {"name":n,"url":u}
# Walmart and eBay listings found through web search, to find a second seller for one-seller notes.
R=[
(["I8190 Galaxy S III mini","I8200 Galaxy S III mini VE"],0,[S("eBay UK (genuine Samsung flip cover)","https://www.ebay.co.uk/p/2255329829"),S("eBay UK (protective case, I8190 / I8195 / I8200)","https://www.ebay.co.uk/itm/336759749925")],"Samsung's own flip cover and another maker's case are sold for both"),
(["P6800 Galaxy Tab 7.7","P6810 Galaxy Tab 7.7"],0,[S("eBay (magnetic flip folio)","https://www.ebay.com/i/272686208465?var=571819810197"),S("Walmart (keyboard and leather case)","https://www.walmart.com/ip/Wireless-Bluetooth-Keyboard-Leather-Case-Stand-for-Samsung-Galaxy-Tab-7-7-P6800-P6810/418148942")],"Two makers sell one case for both"),
]
R+=[
(["Acer Iconia Tab A500","Acer Iconia Tab A501"],0,[S("eBay (Acer's own protective case)","https://www.ebay.com/itm/142905945021"),S("eBay (soft rubber skin)","https://www.ebay.com/p/for-Acer-Iconia-Tab-a-500-a-501-Tablet-Soft-Rubber-Skin-Case-Cover-Black/1831911643?iid=121481801018"),S("eBay (360 leather stand case)","https://www.ebay.com/p/360-Degree-Leather-Stand-Accessory-Case-Cover-for-Acer-Iconia-Tab-A500-A501/1002052238?iid=191405344838")],"Acer's own case and other makers' cases are sold for both"),
(["Galaxy Note Pro 12.2","Galaxy Note Pro 12.2 3G","Galaxy Note Pro 12.2 LTE"],0,[S("eBay (rotating case, P900 / P901 / P905 / P907)","https://www.ebay.com/itm/396828210137"),S("Walmart (rotating stand case, P900 / P901 / P905 / P907)","https://www.walmart.com/ip/SM-P900-P907-Rotating-360-Stand-Cover-Case-For-Samsung-Galaxy-Note-Pro-12-2-inch-Tablet-Case-Para-Funda-P901-P905-Black/9071505957")],"Two makers sell one case for the Wi-Fi, 3G and LTE models"),
]
