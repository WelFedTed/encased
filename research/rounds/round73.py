def S(n,u): return {"name":n,"url":u}
# Amazon listings found through web search (Amazon's robots.txt blocks AI crawlers, so its pages were not read directly).
A="https://www.amazon.com/"; U="https://www.amazon.co.uk/"; US="https://us.amazon.com/"; I="https://www.amazon.in/"
R=[
(["Lenovo Idea Tab Pro Gen 2","Moto Pad 70 Pro"],1,[S("Amazon (Kitzomi)",A+"Kitzomi-Moto-Pad-Lenovo-Idea/dp/B0H8SKCPGC"),S("Amazon (rotating case)",A+"Moto-Pad-Pro-Lenovo-Idea/dp/B0H8SVSQGD")],"Rotating cases list both; the second listing's maker isn't named, so this stays a note"),
]
