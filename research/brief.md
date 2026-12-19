# Case fit research brief (encased.info)

Goal: find device models that share ONE phone/tablet/watch case, as proven by a case maker or seller LISTING THE MODELS TOGETHER on one product (title, URL slug, or a "compatible with" list on a single SKU).

Evidence rules (strict):
- STRONG: two or more product lines (e.g. Spigen Ultra Hybrid AND Spigen Tough Armor) or two or more makers (Spigen, OtterBox, ESR, UAG, Caseology, Ringke, Supcase, Nillkin, Tech21, Incipio...) each sell one SKU naming the models together.
- WEAK: only one listing, or only rugged/flexible/no-name listings, or a major maker sells them as separate SKUs. Report it with "weak": true.
- NOT evidence: a product page with a per-model dropdown/selector; spec similarity; "same dimensions" articles; loose pouches, sleeves, travel bags; screen protectors.
- Watches: bumper/case groups are by case size (e.g. 44 mm), only when sellers list the models together.

Files (paths from the repo root):
- research/names.txt: every model name in the catalogue, one per line. Use these EXACT strings in "models" (copy them). If a model is not in the file, leave it out.
- research/existing.txt: groups already recorded ("WEAK " prefix = weak note). Skip anything already there, unless you can upgrade a WEAK one to strong (then say so in note).

Tools: WebSearch and WebFetch work for maker and retailer sites (spigen.com, otterbox.com, ringke, esrgear, uag, caseology, amazon listings are often blocked; try retailer sites like JB Hi-Fi, Best Buy, Croma, Flipkart, Mobile Fun, Wirecutter-free stores, AliExpress titles are weak). Use grep on names.txt to check names.

Output: your final message must be ONLY a JSON array (no prose), each item:
{"models":["exact name","exact name"],"weak":false,"sources":[{"name":"Seller (product line)","url":"https://..."}],"note":"One sentence: who sells one case for these models."}
Give at least one source URL per item, two or more for strong items. Aim for 10-25 solid findings; quality over quantity. Do not write files.

ONE-WAY FITS (important): if model A's cases fit model B but B's own cases do NOT fit A (e.g. iPhone 11 cases fit the XR, but XR cases don't fit the 11 because of the 11's bigger camera bump; different camera layout, buttons or thickness), do NOT report them as "same" (the smaller model B ends up in two groups: its own and A's). Report instead {"models":[A...,B...],"oneway":{"cases":[A...],"also":[B...]},"sources":[...],"note":"A cases also fit B, with a larger camera opening. B cases don't fit A, ..."}. A shared listing across generations whose camera layouts differ is a one-way fit, not a shared group.
