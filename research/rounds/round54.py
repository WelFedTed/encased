def S(n,u): return {"name":n,"url":u}
# Amazon listings found through web search (Amazon's robots.txt blocks AI crawlers, so its pages were not read directly).
A="https://www.amazon.com/"; U="https://www.amazon.co.uk/"; US="https://us.amazon.com/"; I="https://www.amazon.in/"
R=[
(["Garmin Descent G1","Garmin Descent G1 Solar","Garmin Descent G2"],0,[S("Amazon (AWADUO)",US+"AWADUO-Compatible-Protective-Accessories-Transparent/dp/B0F47JQB6R"),S("Amazon (Disscool)",US+"Disscool-Compatible-Replacement-Accessories-Transparent/dp/B0F542P24S"),S("Amazon (Zohmuly)",A+"Zohmuly-Protective-Compatible-Shockproof-Scratch-Resistant/dp/B0F4LSWFW7"),S("Amazon (silicone bumper)",A+"clp/B0F487LX47")],"Many makers sell one bumper for all three, and the sizes are identical"),
(["Garmin Instinct 3 AMOLED 50mm","Garmin Instinct 3 Solar 50mm"],0,[S("Amazon (Msvueioe)",A+"Tempered-Protector-Compatible-Instinct-Protective/dp/B0F88ND6CN"),S("Amazon (Miimall)",A+"Miimall-Garmin-Instinct-Lightweight-Protective/dp/B0F24K915M"),S("Amazon India (DHK Retail)",I+"DHK-RETAIL-Instinct-Protective-Protector/dp/B0GZK4LRMB")],"Several makers sell one bumper for both, and the sizes are identical"),
(["Garmin fenix 7","Garmin fenix 7 Solar","Garmin fenix 7 Sapphire Solar"],0,[S("Amazon (Msvueioe)",A+"clp/B0D67RXNH3"),S("Amazon (Lijinlan)",A+"clp/B09WRJHPFH")],"Two makers sell one bumper for all three, and the sizes are identical"),
(["Garmin fenix 7","Garmin epix (Gen 2)","Garmin fenix E 47mm"],1,[S("Amazon (FCMEDZI)",A+"clp/B0DMV4VVGR")],"One maker lists one case for all three"),
]
