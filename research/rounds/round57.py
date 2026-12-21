def S(n,u): return {"name":n,"url":u}
# Amazon listings found through web search (Amazon's robots.txt blocks AI crawlers, so its pages were not read directly).
A="https://www.amazon.com/"; U="https://www.amazon.co.uk/"; US="https://us.amazon.com/"; I="https://www.amazon.in/"
R=[
(["Polar Vantage M","Polar Vantage M2"],1,[S("Amazon (TPU shell)",A+"Protective-Transparent-Anti-Fall-Protector-Vantage/dp/B0CN2SQ5DS")],"One listing names one case for both"),
(["Huawei Watch GT Runner","Huawei Watch GT 3 SE"],1,[S("Amazon (FitTurn)",A+"Compatible-Replacement-Protector-Silicone-FourColors-B/dp/B09SH7DLYC"),S("Amazon (TPU case 5 pack)",A+"clp/B0BYCP3722")],"Two listings, possibly from one maker, name one bumper for both"),
]
