def S(n,u): return {"name":n,"url":u}
# Amazon listings found through web search (Amazon's robots.txt blocks AI crawlers, so its pages were not read directly).
A="https://www.amazon.com/"; U="https://www.amazon.co.uk/"; US="https://us.amazon.com/"; I="https://www.amazon.in/"
R=[
(["Umidigi G1 Tab","Umidigi G2 Tab"],0,[S("Amazon (AKNICI)",A+"AKNICI-UMIDIGI-Android-Premium-Protective/dp/B0CMJJNLYC"),S("Amazon (Transwon)",A+"UMIDIGI-Tablet-Transwon-Case-Android/dp/B0CKYW824K"),S("Amazon (HminSen)",A+"HminSen-G1-Friendly-Silicone-Adjustable/dp/B0CP7MP9XV"),S("Amazon (UYRUREL)",US+"G2-UYRUREL-Silicone-Adjustable-Lightweight/dp/B0FFH5GFVT")],"Many makers sell one case for both, and the sizes are identical"),
(["Umidigi G1 Tab","Umidigi G2 Tab","Umidigi G3 Tab Ultra"],1,[S("Amazon (Doemoil)",A+"Doemoil-UMIDIGI-Screen-Protector-Tablet/dp/B0D49ZGS3Q")],"One maker also lists the G3 Tab Ultra"),
(["Galaxy Note Pro 12.2","Galaxy Note Pro 12.2 LTE","Galaxy Tab Pro 12.2","Galaxy Tab Pro 12.2 LTE"],0,[S("Amazon (Fintie)",A+"Fintie-Slim-Shell-Samsung-Galaxy/dp/B00LVW06P0"),S("Amazon (Ratesell)",A+"Ratesell-Samsung-Galaxy-Rotating-Cover/dp/B00KLBOKCM"),S("Amazon (360 rotating flip case)",A+"Generic-Leather-Rotating-Protective-Black/dp/B0CZ8S6559"),S("Amazon UK (Note Pro P900/P901/P905 case)",U+"Samsung-Galaxy-12-2-inch-Rotating-Leather/dp/B0F61DJ85S")],"Several makers sell one case for the Note Pro 12.2 and Tab Pro 12.2"),
(["Galaxy Note Pro 12.2","Galaxy Note Pro 12.2 3G","Galaxy Note Pro 12.2 LTE"],1,[S("Amazon UK (Note Pro P900/P901/P905 case)",U+"Samsung-Galaxy-12-2-inch-Rotating-Leather/dp/B0F61DJ85S")],"One listing also names the 3G P901"),
(["LG G Pad 10.1","LG G Pad 10.1 LTE"],0,[S("Amazon (Fintie)",A+"Fintie-10-1-Smart-Shell-Case/dp/B00N3N4DO0"),S("Amazon (Mama Mouth)",A+"10-1-LG-Pad-V700-VK700/dp/B00NTK4HB6"),S("Amazon (Verizon folio case)",A+"Verizon-Pad-10-1-Folio-Case/dp/B01DOHZPVO")],"Several makers sell one case for the V700 and VK700 LTE, and the sizes are identical"),
(["P1000 Galaxy Tab","P1010 Galaxy Tab Wi-Fi"],1,[S("Amazon UK (EMARTBUY)",U+"EMARTBUY-SAMSUNG-GALAXY-SILICON-PROTECTOR/dp/B004G6OEME")],"One listing names one case for both"),
(["Kobo Glo","Kobo Glo HD"],1,[S("Amazon (HAPPYA)",A+"HAPPYA-Ultra-Leather-Reader-Universal/dp/B09VGJZ5G1")],"One listing names one case for both"),
]
