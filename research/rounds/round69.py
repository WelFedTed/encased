def S(n,u): return {"name":n,"url":u}
# Amazon listings found through web search (Amazon's robots.txt blocks AI crawlers, so its pages were not read directly).
A="https://www.amazon.com/"; U="https://www.amazon.co.uk/"; US="https://us.amazon.com/"; I="https://www.amazon.in/"
R=[
(["Huawei MediaPad T1 7.0","Huawei MediaPad T2 7.0"],0,[S("Amazon (Aikukiki kids EVA case)",A+"Huawei-MediaPad-T1-7-0-inch/dp/B0CPHMBT59"),S("Amazon (Lovewlb TPU case)",A+"Huawei-MediaPad-T1-701U-T1-701UA-BGO-DL09/dp/B083G4SDVC")],"Two makers sell one case for both, and the sizes are identical"),
(["Huawei MediaPad M2 7.0","Huawei MediaPad T2 7.0 Pro"],0,[S("Amazon (ZZOUGYY)",A+"ZZOUGYY-MediaPad-BGO-DL09-Lightweight-PLE-701L/dp/B0D2KYBT36"),S("Amazon UK (Lovewlb TPU case)",U+"Case-Huawei-MediaPad-PLE-703L-Cover/dp/B083G4WPFC")],"Two makers sell one case for both, and the sizes are identical"),
(["Honor Pad V9","Honor Pad GT"],0,[S("Amazon (UYRUREL clear case)",A+"Pad-GT-V9-Lightweight-Transparent/dp/B0F6LM8CDD"),S("Amazon (PU leather trifold case)",A+"GT-Leather-Protective-Trifold-Resistant/dp/B0FBWFLTSJ")],"Two makers sell one case for both, and the sizes are identical"),
(["Honor Pad 10","Honor Pad 20"],0,[S("Amazon UK (YRH)",U+"YRH-Degree-Rotating-Protective-tablet/dp/B0FHCT756B"),S("Amazon UK (Cicili)",U+"Cicili-Honor-Pad-2025-Multi-Viewing/dp/B0FKH7GCXT"),S("Amazon UK (ROSROME)",U+"ROSROME-Protector-Shockproof-360%C2%B0Rotating-Shoulder/dp/B0FK4K2QMM"),S("Amazon UK (ATOOZ)",U+"ATOOZ-Silicone-Shockproof-Tablet-Purple/dp/B0FDWL5XF9")],"Many makers sell one case for both, and the sizes are identical"),
]
