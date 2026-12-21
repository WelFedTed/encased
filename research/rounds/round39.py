def S(n,u): return {"name":n,"url":u}
# Amazon listings found through web search (Amazon's robots.txt blocks AI crawlers, so its pages were not read directly).
A="https://www.amazon.com/"; U="https://www.amazon.co.uk/"; US="https://us.amazon.com/"; I="https://www.amazon.in/"
R=[
(["vivo X9","vivo X9s"],0,[S("Amazon (SeNhe ring case)",A+"VIVO-X9-Ultra-Thin-Phone-Softbox/dp/B0CGLMSS2H"),S("Amazon (Rfvzubemok 2 in 1)",A+"Rfvzubemok-Compatible-Anti-Drop-Glass-Panel/dp/B0D6733FL5"),S("Amazon (Rfvzubemok 3 in 1)",A+"Rfvzubemok-Compatible-Glass-Silicone-Anti-Drop/dp/B0D4JX841K"),S("Amazon (glass back TPU)",A+"Compatible-Replacement-Phone-Glass-Cover/dp/B0B9KZN81L")],"Three makers sell one case for both, and the sizes are identical"),
(["Redmi 3","Redmi 3s","Redmi 3s Prime"],0,[S("Amazon India (Case Creation matte)",I+"Case-Creation-Xiaomi-Redmi-Prime/dp/B01K71LHD0"),S("Amazon India (Case Creation hard case)",I+"Case-Creation-Xiaomi-Redmi-Prime/dp/B01K71MB9E")],"One maker sells two product lines for all three, and the sizes are identical"),
]
