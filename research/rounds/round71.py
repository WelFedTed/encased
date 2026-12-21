def S(n,u): return {"name":n,"url":u}
# Amazon listings found through web search (Amazon's robots.txt blocks AI crawlers, so its pages were not read directly).
A="https://www.amazon.com/"; U="https://www.amazon.co.uk/"; US="https://us.amazon.com/"; I="https://www.amazon.in/"
R=[
(["Blackview Tab 60 Pro","Blackview Tab 60 WiFi"],1,[S("Amazon (LiuShan)",A+"LiuShan-Compatible-Blackview-Case%EF%BC%8CTab-Rotation/dp/B0DK88QLYH")],"One listing names one case for both"),
(["Blackview Tab 8 WiFi","Blackview Tab 70 WiFi","Oscal Pad 60"],0,[S("Amazon (ATOOZ)",US+"ATOOZ-Blackview-Tablet-Shockproof-Bracket/dp/B0CB3NFVG4"),S("Amazon UK (EabHulie)",U+"EabHulie-Blackview-Lightweight-Shockproof-Protective/dp/B0DFTBVYXM"),S("Amazon (AKNICI, Blackview models)",A+"AKNICI-Compatible-Blackview-Android-Protective/dp/B0BV3462GL"),S("Amazon UK (Tikyoary, Blackview models)",U+"Tikyoary-Case-Blackview-Tab-Wifi/dp/B0CP39GVPZ")],"Many makers sell one case for these, and the sizes are identical"),
(["Blackview Tab 8 WiFi","Blackview Tab 70 WiFi","Oscal Pad 60","Oscal Pad 70"],1,[S("Amazon (ATOOZ)",US+"ATOOZ-Blackview-Tablet-Shockproof-Bracket/dp/B0CB3NFVG4")],"One listing also names the Oscal Pad 70"),
(["Doogee T20mini","Doogee T20mini Pro"],0,[S("Amazon (AKNICI)",A+"AKNICI-Android-Premium-Leather-Protective/dp/B0CKVCCM6B"),S("Amazon (AIJAKO)",A+"AIJAKO-Premium-Leather-Folding-Protective/dp/B0CLGNQF7N"),S("Amazon UK (ATOOZ)",U+"ATOOZ-DOOGEE-Tablet-Silicone-T20MINI/dp/B0CYBXCGK7")],"Several makers sell one case for both, and the sizes are identical"),
(["Doogee Tab A9+","Doogee Tab A9 Pro+"],0,[S("Amazon (UYRUREL)",A+"Tab-A9-Pro-UYRUREL-Lightweight/dp/B0FBWNWP9D"),S("Amazon (POPUX/DOOGEE case)",A+"clp/B0FBWB71QX")],"Two makers sell one case for both, and the sizes are identical"),
(["Acer Iconia Tab A1-810","Acer Iconia Tab A1-811"],1,[S("Amazon UK (kwmobile)",U+"kwmobile-Compatible-Iconia-A1-810-A1-811/dp/B00DUY0VD4")],"One listing names one case for both"),
]
