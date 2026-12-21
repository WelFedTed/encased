def S(n,u): return {"name":n,"url":u}
# Amazon listings found through web search (Amazon's robots.txt blocks AI crawlers, so its pages were not read directly).
A="https://www.amazon.com/"; U="https://www.amazon.co.uk/"; US="https://us.amazon.com/"; I="https://www.amazon.in/"
R=[
(["vivo S17","vivo S17 Pro"],0,[S("Amazon (flip folio)",A+"Vivo-S17-Pro-Leather-Non-Slip/dp/B0CBHLNMMX"),S("Amazon (RRXSYXL)",A+"RRXSYXL-Pattern-Shockproof-Flowers-Butterflies/dp/B0DM6FGR95"),S("Amazon (2 in 1 case)",A+"Compatible-Vivo-Shockproof-Protective-Cover/dp/B0CD22FBDB")],"Three makers sell one case for both, and the sizes are identical"),
(["Asus Zenfone 9","Asus Zenfone 10"],0,[S("Amazon (QUIETIP)",A+"Compatible-Shockproof-Protective-Silicone-Protector/dp/B0BB82Y3ZZ"),S("Amazon (kwmobile)",A+"kwmobile-Case-Compatible-Asus-Zenfone/dp/B0B96SV3SB"),S("Amazon (Nijiadi)",A+"Compatible-Zenfone-10-Military-Grade-Shockproof/dp/B0HDHT7DZC")],"Many makers sell one case for both, and the Zenfone 10 is 0.3 mm thicker"),
(["ZTE Blade A72","ZTE Blade V40 Vita"],0,[S("Amazon UK (Sunrive)",U+"Sunrive-compatible-Transparent-Protector-Butterfly-X/dp/B09VC2F8GD"),S("Amazon UK (Asuwish)",U+"Asuwish-Protector-Foldable-Leather-Tempered-Black/dp/B0CPSCMNQQ"),S("Amazon (bojioderf)",A+"bojioderf-Compatible-Magnetic-Wallet-Purple/dp/B0DM1S1MBG")],"Many makers sell one case for both, and the sizes are identical"),
(["vivo V5","vivo V5s"],0,[S("Amazon India (Golden Sand)",I+"Cover-Premium-Protection-Armor-TPU/dp/B071HR6LRM"),S("Amazon India (Spency)",I+"Vivo-V5-V5s-Back-Cover/dp/B075SLHMWQ"),S("Amazon India (STWG)",I+"Back-Cover-Vivo-Protective-Shockproof/dp/B08X4XSF41")],"Several makers sell one case for both, and the sizes are identical"),
]
