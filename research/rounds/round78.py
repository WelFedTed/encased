def S(n,u): return {"name":n,"url":u}
# Amazon listings found through web search (Amazon's robots.txt blocks AI crawlers, so its pages were not read directly).
A="https://www.amazon.com/"; U="https://www.amazon.co.uk/"; US="https://us.amazon.com/"; I="https://www.amazon.in/"
R=[
(["Redmi K Pad","Xiaomi Pad Mini"],0,[S("Amazon (nincyee)",A+"nincyee-Silicone-Shockproof-Shoulder-Kickstand/dp/B0G2RPWZQB"),S("Amazon (HUKWIMO)",A+"HUKWIMO-Case-Xiaomi-Mini-Redmi/dp/B0FJFST5M4")],"Two makers sell one case for both, and the sizes are identical"),
(["Motorola XOOM 2 Media Edition MZ607","Motorola DROID XYBOARD 8.2 MZ609"],0,[S("Amazon (JKase)",A+"JKase-Motorola-Ultra-Slim-Multi-Angle-Rotating/dp/B007JPJKRS"),S("Amazon UK (King of Flash)",U+"Motorola-Android-Leather-Rotational-Texture/dp/B008MY5FVA")],"Two makers sell one case for the Xoom 2 Media Edition and Droid Xyboard 8.2, and the sizes are identical"),
]
