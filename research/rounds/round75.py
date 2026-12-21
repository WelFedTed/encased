def S(n,u): return {"name":n,"url":u}
# Amazon listings found through web search (Amazon's robots.txt blocks AI crawlers, so its pages were not read directly).
A="https://www.amazon.com/"; U="https://www.amazon.co.uk/"; US="https://us.amazon.com/"; I="https://www.amazon.in/"
R=[
(["Boox Leaf2","Boox Page","Boox Go 7","Boox Go Color 7","Boox Go Color 7 Gen II"],0,[S("Amazon (Fintie)",A+"Fintie-Clear-Color-Released-Reader/dp/B0FNCT7M1S"),S("Amazon (Aircawin)",A+"Aircawin-Galileo-Shockproof-Lightwheight-Shell-Clear/dp/B0D6W2ZNHP"),S("Amazon (Bige)",A+"Bige-Rotating-Degree-Pattern-Galileo/dp/B0CF87C2BP"),S("Amazon (DINGGUAGUA)",A+"DINGGUAGUA-Compatible-Reader-Leather-Foldable/dp/B0DFM1XSKY"),S("Amazon (leather folio)",A+"Leaf3c-inch%EF%BC%8CPremium-Leather-Business-Black/dp/B0D6YL2B12"),S("Amazon (BOZHUORUI, Leaf2 and Page)",A+"BOZHUORUI-Stand-All-New-Leaf2-Released/dp/B0BW86HTPF")],"Many makers sell one case for the Leaf2, Page and Go 7 range"),
(["Acer Iconia Tab A3-A20","Acer Iconia Tab A3-A20FHD"],1,[S("Amazon (TABcare)",A+"TABcare-Locking-Anti-Theft-Display-A3-A20FHD/dp/B07TSN742J")],"One listing names one case for both"),
]
