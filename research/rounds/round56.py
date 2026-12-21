def S(n,u): return {"name":n,"url":u}
# Amazon listings found through web search (Amazon's robots.txt blocks AI crawlers, so its pages were not read directly).
A="https://www.amazon.com/"; U="https://www.amazon.co.uk/"; US="https://us.amazon.com/"; I="https://www.amazon.in/"
R=[
(["Garmin vivomove Luxe","Garmin vivomove Style"],0,[S("Amazon (Disscool)",A+"Disscool-Cover-Garmin-Vivomove-Protective/dp/B081GRRRQX"),S("Amazon (Senter)",US+"Senter-vivomove-Protective-Compatible-VivoMove/dp/B0C1SZ5W9M"),S("Amazon (kwmobile)",A+"kwmobile-Compatible-Garmin-vivomove-Style/dp/B0B7414W6W"),S("Amazon UK (RuenTech)",U+"RuenTech-Protective-Compatible-Garmin-Vivomove/dp/B07ZT47FRH")],"Many makers sell one case for both, and the sizes are identical"),
(["Xiaomi Watch Color 2","Xiaomi Watch S1 Active"],1,[S("Amazon (TenCloud)",A+"Compatible-Smartwatch-Accessories-TenCloud-Protective/dp/B09WR6836D")],"One maker lists one bumper for both"),
(["Redmi Watch","Xiaomi Mi Watch Lite"],1,[S("Amazon India (Senter)",I+"Senter-Xiaomi-Smartwatch-Ultra-Thin-Overoltective/dp/B0B6C5N745")],"One maker lists one case for both"),
]
