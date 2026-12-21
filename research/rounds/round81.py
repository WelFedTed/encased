def S(n,u): return {"name":n,"url":u}
# Walmart and eBay listings found through web search, to find a second seller for one-seller notes.
R=[
(["Fitbit Versa","Fitbit Versa Lite"],0,[S("eBay (SUPCASE)","https://www.ebay.com/itm/312897465641"),S("Walmart (TSV TPU shell)","https://www.walmart.com/ip/TSV-Silicone-Protective-TPU-Shell-Case-Screen-Protector-Frame-Cover-For-Fitbit-Versa-Versa-2-Versa-Lite-Watch/155723887")],"SUPCASE and other makers sell one case for both, and the sizes are identical"),
]
R+=[
(["Galaxy S5","Galaxy S5 Neo"],0,[S("eBay (Cadorabo TPU case)","https://www.ebay.com/itm/336944442623"),S("eBay (Cadorabo book case)","https://www.ebay.com/itm/237091516720"),S("eBay (doupi ultra-slim case)","https://www.ebay.com/itm/155691583401")],"Cadorabo sells several case lines for both, and doupi also lists one"),
(["Polar Vantage M","Polar Vantage M2"],0,[S("Walmart (TPU housing sleeve)","https://www.walmart.com/ip/Screen-Protector-for-Polar-Vantage-M-M2-Housing-Sleeve-Bumper-Watch-Cover-Shell/572107306"),S("eBay (TPU case)","https://www.ebay.com/itm/353939310879"),S("eBay (half-clad case)","https://www.ebay.com/itm/396892889820")],"Several sellers list one case for both"),
(["Surface RT","Surface 2"],0,[S("Walmart (Fintie folio)","https://www.walmart.com/ip/Fintie-Microsoft-Surface-RT-Surface-2-10-6-inch-Tablet-Folio-Case-Slim-Fit-PU-Leather-Stand-Cover-Black/38571695"),S("eBay (PU leather case)","https://www.ebay.com/itm/PU-Leather-Case-Cover-for-Microsoft-Surface-RT-Surface-2-10-6-Windows-8-/191720839215")],"Fintie and another maker sell one case for both"),
]
