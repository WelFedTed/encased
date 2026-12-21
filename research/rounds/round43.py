def S(n,u): return {"name":n,"url":u}
# Amazon listings found through web search (Amazon's robots.txt blocks AI crawlers, so its pages were not read directly).
A="https://www.amazon.com/"; U="https://www.amazon.co.uk/"; US="https://us.amazon.com/"; I="https://www.amazon.in/"
R=[
(["Blackview BV4900","Blackview BV4900 Pro","Blackview BV4900s"],0,[S("Amazon UK (LYZXMY)",U+"LYZXMY-Blackview-Transparent-Tempered-Protector/dp/B09JWBRD1X"),S("Amazon UK (caseroxx)",U+"caseroxx-Outdoor-Blackview-BV4900s-Smartphone-black/dp/B099FC83JS"),S("Amazon UK (foto-kontor)",U+"foto-kontor-Cover-Blackview-BV4900-book-style-Black/dp/B08L3XP8CZ"),S("Amazon UK (BellaCase)",U+"Blackview-BV4900-4900-Pro-Smartphone/dp/B09TZ4FMX8")],"Several makers sell one case for all three, and the sizes are identical"),
(["TCL 50 XL","TCL 50 XL NxtPaper","TCL 60 XE NxtPaper"],0,[S("Amazon (DpS kickstand case)",US+"DpS-TCL-50-XL-NxtPaper/dp/B0GTVG6L3Y"),S("Amazon (DpS 3-in-1 case)",A+"DpS-TCL-60-XE-NxtPaper/dp/B0GVNP6185"),S("Amazon (TUNKARMOR)",A+"TUNKARMOR-TCL-60-NxtPaper-Anti-Scratch/dp/B0F87B8M53"),S("Amazon (Ranyi)",A+"clp/B0DZGWWMLY")],"Several makers sell one case for these, and the sizes are identical"),
]
