def S(n,u): return {"name":n,"url":u}
# Amazon listings found through web search (Amazon's robots.txt blocks AI crawlers, so its pages were not read directly).
A="https://www.amazon.com/"; U="https://www.amazon.co.uk/"; US="https://us.amazon.com/"; I="https://www.amazon.in/"
R=[
(["Anbernic RG Vita","Anbernic RG Vita Pro"],0,[S("Amazon (Oshmirian TPU grip case)",A+"ANBERNIC-VITA-Pro-Grip-Case/dp/B0GX6M41SC"),S("Amazon (FJIASTB clear case)",A+"FJIASTB-Anbernic-RG-VITA-Pro/dp/B0H21DP8SQ"),S("Amazon (ZBAGUG TPU case)",A+"ANBERNIC-Handheld-Console-Shock-Absorbing-Waterproof-Portable/dp/B0GX68C4GK"),S("Amazon (TPU full-body case)",US+"Protective-Full-Body-Shockproof-Dustproof-Scratch-Resistant/dp/B0GX9P5HLD")],"Several makers sell one fitted case for both, and the sizes are identical"),
(["OneXPlayer X1","OneXPlayer X1 Pro"],0,[S("Amazon (Voikoli hard shell case)",A+"Voikoli-Protective-Compatible-Onexplayer-Console-Shockproof/dp/B0D29YBQB2"),S("Amazon (Voikoli all-in-one storage case)",A+"Protective-Compatible-Onexplayer-X1-Pro/dp/B0FFHL6T8D")],"One maker sells two case lines for both, and the sizes are identical"),
(["TrimUI Brick","TrimUI Brick Hammer"],0,[S("Amazon (WERJIA hard case)",A+"WERJIA-Carrying-Compatible-Handheld-Console%EF%BC%8CMesh/dp/B0GSZPBLX5"),S("Amazon (Zhanghuaao EVA case)",A+"Zhanghuaao-Compatible-Console-Accessory-Storage/dp/B0HJYZT17W"),S("Amazon (Marryoo carry case)",A+"Protective-Handheld-Accessories-Drop-Proof-Wear-Resistant/dp/B0GTDFGD3J")],"Three makers sell one case for both, and the sizes are identical"),
(["GPD XP","GPD XP Plus"],1,[S("Amazon UK (GPD padded hard case)",U+"GPD-Original-XP-Plus-Case/dp/B0BL8V5V4C")],"GPD sells one case for both, but it is the only listing found"),
(["GPD XD","GPD XD Plus"],1,[S("Amazon UK (hard travel case)",U+"Travel-Carry-Cover-Pouch-Black/dp/B074SFRMKG")],"One travel case names both, but it is the only listing found"),
(["Legion Go S","Legion Go S (SteamOS)"],1,[S("Amazon (Voikoli EVA case)",A+"Voikoli-Protective-Portable-Storage-Compatible-Console/dp/B0F4MNS7X7")],"One case is sold for the Legion Go S with SteamOS and Windows, but it is the only listing found"),
]
