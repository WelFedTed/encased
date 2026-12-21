def S(n,u): return {"name":n,"url":u}
# Amazon listings found through web search (Amazon's robots.txt blocks AI crawlers, so its pages were not read directly).
A="https://www.amazon.com/"; U="https://www.amazon.co.uk/"; US="https://us.amazon.com/"; I="https://www.amazon.in/"
R=[
(["Oppo F17","Oppo A73"],0,[S("Amazon (black case)",A+"Case-Oppo-F17-Cover-Black/dp/B0C6XVRQXT"),S("Amazon (gel pudding case)",A+"Ultra-Phone-Pudding-Silicone-inches/dp/B0B767HKC4"),S("Amazon (bojioderf)",A+"bojioderf-Leather-Compatible-CPH2099-Magnetic/dp/B0DLB6JDK1"),S("Amazon (Jielangxin)",A+"Jielangxin-Keji-Cover-CPH2095-Leather/dp/B08MWTFQYY")],"Several makers sell one case for both, and the sizes are identical"),
(["Moto X Force","Motorola Droid Turbo 2"],0,[S("Amazon (Aomax)",A+"Anti-Shock-Brushed-Non-slip-Protective-Motorola/dp/B016OE924K"),S("Amazon (Ballistic)",A+"Ballistic-Certified-Protection-Reinforced-Bumper/dp/B01BXYI3UU"),S("Amazon (Cimo)",A+"Cimo-Shockproof-Absorbing-Protection-Motorola/dp/B015G2YXCC"),S("Amazon (SPYCASE)",A+"Coverlab-Cases-Silicone-Protective-Motorola/dp/B07T4VKQ45")],"Many makers sell one case for both, and the sizes match within 0.1 mm"),
(["LG G7 ThinQ","LG G7 One","LG G7 Fit"],0,[S("Amazon (Elegant Choise)",A+"Elegant-Choise-Shockproof-Kickstand-Protective/dp/B07CWJMFS5"),S("Amazon (ELISORLI)",A+"ELISORLI-Compatible-Accessories-Anti-Slip-LGG7thinq/dp/B09TKF6Z12"),S("Amazon (wallet case)",A+"Magnetic-Detachable-Protector-LG7ThinQ-LGG7thinq/dp/B0D3Z8KFCS")],"Several makers sell one case for all three, and the sizes match within 0.1 mm"),
]
