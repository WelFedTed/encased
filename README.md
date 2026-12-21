<h1><img src="docs/favicon.svg" alt="" width="40" align="top"> Encased</h1>

**Case fit guide.** An open reference for phone, tablet, watch, handheld, laptop and earbud cases: which case fits which device, and which models share the same case. It's for any repair shop or reseller that wants to catalogue, store and label case stock. Sister site to [tempered.info](https://tempered.info/), the screen protector fit guide.

**Site:** https://encased.info/

- **Fit finder:** type a model or its model number (e.g. `A2681`, `SM-S921B`) and get its case group code plus every other model that takes the same case. Results show screen size and body dimensions, fit tags (MagSafe, Camera Control, S Pen slot…), seller sources, the matching screen protector group on tempered.info, and a **Report a fit** link that opens a pre-filled GitHub issue.
- **Label maker:** print divider tabs and pack stickers as PDFs for thermal label printers or A4 sheets, with a QR code, a Code 128 barcode of the label code (e.g. `C-APP-1030-W`), the fit tags and an optional sell price.
- **Changes:** a changelog of every update to the case groups, with a button to print every label an update changed.
- **Works offline:** once opened, the site and catalogue are cached.
- **Data downloads:** case groups, models and brands as CSV or JSON in [`docs/data/`](docs/data).

The catalogue has 12,377 case groups covering 13,432 models from 157 brands: phones (including flip and feature phones), tablets, e-readers, wearables, handheld consoles, MacBooks and earbuds.

## Codes

`C-APP-1030-W` breaks down as:

- **`C`**: a case group. tempered.info's screen protector groups start with `P` (e.g. `P-APP-1013`), so codes from the two sites never clash.
- **`APP`**: a 3-letter brand code (see [`brands.csv`](docs/data/brands.csv)), the same codes tempered.info uses.
- **`1030`**: the case group number.
- **`W`**: the case type, used on printed labels: `S` Slim, `C` Clear, `R` Rugged, `W` Wallet, `F` Folio, `B` Bumper.

| Range | Category |
|---|---|
| 0001+ | iPods |
| 1001+ | Phones, including flip and feature phones |
| 2001+ | Tablets and e-readers |
| 3001+ | Wearables |
| 4001+ | Handheld consoles |
| 5001+ | Laptops |
| 6001+ | Earbud charging cases |

Within a brand and category, groups are numbered oldest first, apart from the hand-picked swaps in `SWAP` in `build/build.py`. Adding a missing older model can shift later numbers, so a rebuild can mean reprinting some labels. Group numbers are Encased's own: `C-APP-1030` here is not `P-APP-1030` on tempered.info. Codes printed before the `C-` prefix was added (19 Dec 2026) still work in the fit finder and label maker.

## When do models share a case?

Only when a case maker or seller lists them together. Every model starts in a case group of its own (**Single model** on the site) and is merged only by a finding in [`build/fits.json`](build/fits.json) (**Shared**):

```json
{"models": ["iPhone 13", "iPhone 14"], "fit": "same", "sources": [{"name": "Verizon (Spigen Crystal Flex)", "url": "https://..."}], "note": "Spigen sells one case for the iPhone 14 and 13"}
```

- **`same`:** the models take one case. Their groups are merged.
- **`oneway`:** one model's cases also fit another, but not the other way round (usually a bigger camera bump), e.g. `"cases": ["iPhone 11"], "also": ["iPhone XR"]`. The `also` models keep a group of their own and are also listed in the `cases` models' group, so they show up in two groups.
- **`both`:** an extra group for cases that fit all the listed models, when other cases fit one only (e.g. the 12 mini and 13 mini: plain camera cutouts fit both, lens-hole cutouts don't; or multi-fit iPad folios). Each model keeps its own group too.
- **`"weak": true`:** thin evidence, such as one listing that disagrees with the rest. Its note and sources are shown, but it doesn't merge groups.

Research notes, the queue of models still to check and the helper scripts are in [`research/`](research/queue.md).

Matching body sizes are never enough on their own: cameras, buttons and thickness change between near twins. Fixes are very welcome: use **Report a fit** on a result, or [open a fit report](https://github.com/WelFedTed/encased/issues/new?template=fit-report.yml).

## Building the catalogue

Requires Python 3. The scripts have no other dependencies (`make_icons.py` needs Pillow).

```sh
python tools/sync_devices.py ../tempered   # refresh ds/devices.json from a tempered checkout (optional)
python build/build.py                      # sources -> data.json
python build/export.py                     # data.json -> docs/data/ (site JSON and CSVs)
python build/changelog.py "What changed" --summary "One or two sentences"   # adds an entry to the Changes page
```

`changelog.py` compares `data.json` in the last commit with the new build, so run it before committing. Then commit everything to `main`; the **Build check** workflow rebuilds the catalogue and fails if the committed data doesn't match.

- **`ds/devices.json`**: every model on tempered.info (with model numbers, screen and body sizes, and its tempered glass group), plus flip and feature phones from tempered's GSMArena catalogue snapshot. Made by `tools/sync_devices.py`.
- **`build/extra.txt`**: hand-researched devices tempered doesn't cover: MacBooks (names from Apple's support pages, model numbers from everymac.com) and earbuds. Each line is `date|type|brand code|name|model numbers|screen|body`, with type `L` laptop or `E` earbuds.
- **`build/fits.json`**: seller listings that show models share a case.
- **`build/build.py`**: groups, numbers and tags the models and writes `data.json`. Fit tags come from rules in `tags()`.

`data.json` is the source of truth. The site reads `docs/data/catalogue.json`, so run both scripts after any change and commit the results.

## Site

- The site is static, in [`docs/`](docs), served by GitHub Pages from `main` and by Cloudflare at encased.info.
- To preview it locally, run `python -m http.server 8765 --directory docs` and open http://localhost:8765.
- [`docs/assets/catalogue.js`](docs/assets/catalogue.js) holds the shared loading and search code, and [`docs/assets/theme.js`](docs/assets/theme.js) the light/dark toggle. When `site.css` or `theme.js` changes, bump their `?v=` in the pages and `docs/sw.js`, along with its `CACHE` number.
- The label maker uses [jsPDF](https://github.com/parallax/jsPDF), [qrcode-generator](https://github.com/kazuhikoarase/qrcode-generator) and [JsBarcode](https://github.com/lindell/JsBarcode) from cdnjs.
- The look is tempered.info's "label tape": bench paper (`#F4F2EC`), ink (`#111111`) and one signal cyan-green (`#2CF0D4`), with headings in [Archivo](https://fonts.google.com/specimen/Archivo) and codes in [JetBrains Mono](https://fonts.google.com/specimen/JetBrains+Mono).
- The mark is the back of a case with its camera cut-out. `docs/favicon.svg` is the site icon, and `python build/make_icons.py` redraws the PNG and ICO versions.

## Scope

- **Included:** everything on tempered.info (smartphones, tablets, e-readers, smartwatches and bands, handheld consoles, iPods), plus flip and feature phones from 2010 on, MacBook Air and MacBook Pro from 2016 on, and earbuds from Apple, Beats, Samsung, Google, Sony, Nothing and OnePlus.
- **Not included yet:** Windows laptops and Chromebooks, and other earbud brands.

## Licence

Code is under the MIT License. The case-group catalogue (groupings, codes, fit findings, notes, tags and changelog) is under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Device names, specs and model numbers from third-party sources remain their owners'. See [`LICENSE`](LICENSE).
