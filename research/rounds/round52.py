def S(n,u): return {"name":n,"url":u}
# Amazon listings found through web search (Amazon's robots.txt blocks AI crawlers, so its pages were not read directly).
A="https://www.amazon.com/"; U="https://www.amazon.co.uk/"; US="https://us.amazon.com/"; I="https://www.amazon.in/"
R=[
(["Garmin Forerunner 255S","Garmin Forerunner 255S Music"],0,[S("Amazon (FitTurn PC case)",A+"Protective-Compatible-Forerunner-Protector-Tempered/dp/B0B5MNYJD6"),S("Amazon (TPU bumper)",A+"Protective-Garmin-Forerunner-Protector-Accessories/dp/B0B5RHND9N"),S("Amazon (Senter)",A+"Senter-Garmin-Forerunner-255S-Accessories/dp/B0BTTBD8L6"),S("Amazon (Kimiyaki)",A+"Kimiyaki-Forerunner-Protector-Protective-Accessories/dp/B0FMJLJ4VH")],"Many makers sell one bumper for both, and the sizes are identical"),
(["Garmin fenix 6S","Garmin fenix 6S Pro"],0,[S("Amazon (FitTurn)",US+"FitTurn-Compatible-Replacement-Protector-Shockproof/dp/B0B1H94R4N"),S("Amazon (RuenTech)",A+"RuenTech-Compatible-Protector-Shock-Proof-Protective/dp/B07ZJJ3BG4"),S("Amazon UK (Tencloud)",U+"Tencloud-Compatible-Protective-Protector-Smartwatch-Black/dp/B086GKNDKK"),S("Amazon (Bangyee)",A+"Compatible-Scratch-Resistant-Protective-Accessories-Smartwatch/dp/B08YJNF144")],"Many makers sell one bumper for both, and the sizes are identical"),
]
