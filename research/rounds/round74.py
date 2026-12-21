def S(n,u): return {"name":n,"url":u}
# Amazon listings found through web search (Amazon's robots.txt blocks AI crawlers, so its pages were not read directly).
A="https://www.amazon.com/"; U="https://www.amazon.co.uk/"; US="https://us.amazon.com/"; I="https://www.amazon.in/"
R=[
(["Lenovo Idea Tab","Lenovo Idea Tab 11","Moto Pad 60 Neo"],0,[S("Amazon (Caweet)",A+"Caweet-Case-Lenovo-Idea-2025/dp/B0H1RCBT6P"),S("Amazon (ALILANG)",A+"ALILANG-TB330FU-TB330XU-Shockproof-Case-Black/dp/B0CX8RPRLC")],"Two makers sell one case for the Lenovo Idea Tab 11 and Moto Pad 60 Neo, and the sizes are identical"),
(["Honor MagicPad4","Honor MagicPad 3 Pro 12.3"],1,[S("Amazon UK (CXTCASE)",U+"CXTCASE-MagicPad-MagicPad4-Business-Protective/dp/B0GZ22NMK3")],"One listing names one case for both"),
(["Asus Memo Pad 7 ME572C","Asus Memo Pad 7 ME572CL"],0,[S("Amazon (Fintie)",A+"Fintie-ASUS-ME572C-ME572CL-Shell/product-reviews/B00QUUCZSE"),S("Amazon UK (Mama Mouth keyboard case)","https://amazon.co.uk/Mama-Mouth-Bluetooth-case-Coustom-Romovable-Purple/dp/B00WHF2IME")],"Two makers sell one case for both, and the sizes are identical"),
(["Boox Note2","Boox Note3"],1,[S("Amazon (Aikukiki)",A+"Onyx-Boox-Note-Pro-10-3/dp/B0CCHDD1WC")],"One maker lists one case for both; other listings use a per-model size choice"),
(["Boox Poke5","Boox Go 6"],0,[S("Amazon (LaoShuSheng)",A+"LaoShuSheng-Clear-Case-Onyx-Reader/dp/B0DFQJG4FJ"),S("Amazon (SZLONKOU)",A+"SZLONKOU-Boox-Poke-Generation-Transparent/dp/B0DNCZJJ3G"),S("Amazon (magnetic folio)",A+"Compatible-eReader-Lightweight-Magnetic-Protective/dp/B0FQNR57YL"),S("Amazon (LiuShan)",A+"LiuShan-Compatible-Degree-Rotation-Tablet/dp/B0D48K93JJ")],"Many makers sell one case for both, and the sizes are identical"),
]
