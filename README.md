# NutriSen website mirror

Static mirror of <https://www.nutrisen.eu>, taken on 2026-10-05. Open `index.html` locally or serve the
repository root with any static web server (for example `python3 -m http.server`). All internal links are
relative, so the site works from a sub-path as well as from a domain root.

## How the original site is built

- **Platform:** IONOS *MyWebsite NOW* (`<meta name="generator" content="MyWebsite NOW">`). Under the hood this is
  WordPress with the IONOS `gox` theme and the `go-x-post-editor` / `go-x-blocks` plugins plus a Gutenberg build.
  Pages are rendered server-side as full HTML with all theme CSS inlined into each page.
- **Fonts:** Poppins (regular, italic, 500, 500 italic, 700, 700 italic) and Hind (regular, 500, 700) are
  self-hosted from `wp-content/themes/gox/public/fonts/` in eot/woff/woff2/ttf/svg. No Google Fonts or other
  third-party font hosts.
- **Images:** served from `wp-content/uploads/go-x/u/<uuid>/...`. Crop variants live in sub-directories such as
  `l334,t0,w1333,h1333/` (left, top, width, height) and responsive sizes are suffixed `image-<w>x<h>.jpg`, each
  exposed via `srcset`.
- **Scripts:** three small front-end scripts (go-x post editor front end, Gutenberg hooks and i18n), the go-x form
  script, and the WordPress emoji loader. No analytics, no cookie banner, no external embeds.
- **Language (before this change):** every page declared `lang="de"`, but all content except Impressum and
  Datenschutzerklärung was English, and there was no language switcher.

## Pages (from the site's `wp-sitemap`)

| Path | Title | Notes |
| --- | --- | --- |
| `/` | NutriSen | Two hero sections (agriculture, medical), awards, team |
| `/medical/` | Medical | Biosensor platform, molecule pipeline (lactate, creatinine, cholesterol) |
| `/agriculture/` | Agriculture | Benefits, savings targets |
| `/agriculture/how-does-it-work/` | How does the premium service of NutriSen work | Six-step process |
| `/agriculture/test-your-field/` | Test for free the nitrate concentrations of your field | Contact form |
| `/agriculture/from-lab-to-field/` | About us | Timeline 2017 to EXIST transfer. **Not linked from any menu.** |
| `/impressum/` | NutriSen GmbH Impressum | German legal notice |
| `/datenschutzerklarung/` | Datenschutzerklärung | German privacy policy |

The page `/the-npknowledge/` (placeholder text, not linked anywhere) was removed from this copy.

## What was changed for the static mirror

- Each page is stored as `<slug>/index.html`, matching the live server, which redirects `/medical` to `/medical/`.
- Absolute and root-relative links to `www.nutrisen.eu` were rewritten to relative paths.
- Cache-busting query strings (`?ver=...`, `?v=...`) were stripped from asset file names and references, because a
  static host cannot serve a file whose name contains `?`.
- WordPress plumbing `<link>` tags that only work with a live WordPress backend were removed: RSS and comment feeds,
  oEmbed discovery, REST API (`wp-json`), RSD/`xmlrpc.php`, and shortlinks.
- `og:image` meta tags still point to the live site, as Open Graph requires absolute URLs.

## Known limitations of a static copy

- The contact form on `/agriculture/test-your-field/` needs `contact.php` (PHP hosting, see below). On a pure static host it shows an error with the e-mail address.
- Nothing else on the site is dynamic.

## Changes beyond the mirror

- **Blog post "Nitrate analysis in grapevines" / "Nitratanalyse bei Weinreben" (2026-12-24, under review):** `/blog/grapevine-nitrate-analysis/` and
  `/de/blog/grapevine-nitrate-analysis/`. The text lives in `tools/posts/*.md` and goes to the page word for word; `tools/blog_md.py` builds both pages
  (citations link to the numbered references, the last sentence before the references is the button to the contact form, the table becomes a list on phones).
  The FAQ is in `tools/blog_content.py` and only repeats what the article says. While `draft=True` is set there, the pages are online but not listed: no card in
  the blog overview, not in `sitemap.xml` or `llms.txt`, and `noindex`. To publish, remove `draft=True`, then run `blog_md.py`, `reader_mode.py`, `seo.py` and
  `cachebust.py`. To change the text, edit the `.md` files and run the same four scripts.
- **Blog posts, blue box (2026-12-24):** its heading was blue on blue and therefore invisible in all posts since the design rollout; it is white again. Readers now
  also show this box.
- **Reader mode on every page (2026-12-24):** browsers now offer their reader view on all 34 pages, also on short ones. Every page calls itself an article
  (`og:type`, `tools/seo.py`), and the `<article>` in `<main>` carries the publisher class `instapaper_body` ("this is the whole text"). `tools/reader_mode.py`
  also makes sure that the content survives the readers' clean-up: button rows, figures and list entries are paragraphs, source lists and fact rows have no
  wrapper box, the savings slider sits in its own form, and words that only the styles kept apart have a space between them. The look is unchanged (compared
  picture by picture at 1440, 820 and 390 px).

- **US English (2026-12-24):** all English pages use American English: spelling, serial comma, dates ("November 10, 2026"), the euro sign before the amount,
  percent without a space, "metric ton", `lang="en-US"` and `inLanguage: en-US`. Units stay metric. Official names and source titles keep their own spelling
  (e.g. "Fertilisers Market Observatory"). Both calculators format numbers and dates the same way (`assets/calc.js`, `assets/fcalc.js`); the German output is
  unchanged. The menu label is now "How it works".
- **Titles (2026-12-24):** "CEO" for Tobias Vöpel on all pages and in the structured data (`tools/seo.py`, `tools/facts_content.py`, `tools/restyle.py`,
  `tools/i18n_strings.py`).
- **Practice cases (2026-12-24):** one key figure per row on very narrow phones (up to 380 px), because two columns were wider than the screen.

- **Address (2026-12-24):** the company address is now Schulgasse 29, 94315 Straubing. It appears in the Impressum, the legal notice, "At a glance", the
  descriptions and structured data for search engines (`tools/seo.py`), `llms.txt`, `tools/restyle.py`, `tools/facts_content.py` and `tools/i18n_strings.py`.

- **About us, LiveSen-MAP (2026-12-24):** new timeline entry "2023–2026" on the EIC Transition project LiveSen-MAP in both languages (heading and text by NutriSen). Facts only from CORDIS (project
  101112868, 1 June 2023 to 31 May 2026, coordinator TUM; article 467880) and the TUM press releases of 20 July 2023 and 27 May 2025. Built by `about()` in
  `tools/restyle.py`; the German addresses of the external pages are in `LINKS_DE` in `tools/i18n_strings.py`. The photo
  (`assets/about-livesen-map-480|800.webp`) is a square crop of the reader photo from "How does it work". The English REDOX SHIELDS button now opens the
  English CORDIS page instead of the German one.
- **Legal notice and privacy policy (2026-12-24):** the note on the English pages links to the binding German version (Impressum, Datenschutzerklärung).
- **At a glance, LiveSen-MAP (2026-12-24):** added to "Research origin" and to the answer "Where does the technology come from?" (`tools/facts_content.py`).

- **Fertilizer calculator, savings with footnote (2026-12-24):** the result is now labelled "Possible savings with NutriSen*" / "Mögliche Einsparung mit
  NutriSen*". The footnote below the amount says that these are example calculations and that the savings are possible, depend on individual conditions and
  cannot be guaranteed. If the NutriSen side is more expensive, the label is "Extra cost" / "Mehrkosten" and the footnote about savings is hidden. Texts in
  `assets/fcalc.js` (`sav`, `more`, `fn`), style `.ns-fc-fn` in `assets/fcalc.css`.

- **"How does it work" / "So funktioniert es" rebuilt from the pitch decks (2026-12-24):** the six cards with old app mock-ups are replaced by: headline with
  the validated nutrients, five steps with photos, comparison with the lab, three app screens (app in testing, launch expected in 2027, works without
  internet), season timeline for winter wheat, what you need, what it brings. The blue band with the team photo stays. No technical details of the test strip.
  Texts in both languages: `tools/how_content.py`; page: `tools/how_it_works.py` (after `apply_design_system.py`, before `reader_mode.py`; replaces the content
  that `restyle.py` writes, safe to re-run); styles: `assets/how.css`, linked on these two pages only; images: `assets/how-*.webp`. On phones, for screen readers
  and in reader mode the timeline is a plain list.
  - In the map screenshot the field name is neutral; street names and the location marker of the phone are removed. The originals are not in this repository.
  - Search description without potassium (nitrate and phosphate are validated), also in `llms.txt`.
  - Figures aligned on Home, Agriculture, "At a glance" and this page: 10–30% less fertilizer, about 15% on average; 14% higher yield in one case, with more
    nitrogen within the legal limit (before: "up to 10%"). TRL 6 stays.
  - Team photo `assets/team-bench-*.webp`: white pixels on the left edge cut off.

- **Nutrient-prices article, update December 2026 (2026-12-05):** new section "Update December 2026: what has changed" / "Aktualisierung Dezember 2026:
  was sich geändert hat" with the Eurostat update of 10 November 2026 (triple superphosphate added, 14 products, 12 reporting Member States, EU medians
  per tonne of nutrient TSP about 1,270 and SSP about 2,230 euro, no change to the prices used by the calculator) and the status of the Agri-food data
  portal (latest month September 2026: N 469, P 742, K 363 euro per tonne). New FAQ entry; "last updated in October 2026" corrected. Blog posts can now
  carry an update date (`updated`, `updated_txt` in `tools/blog_content.py`): it is shown in the article header and used as `dateModified` by `tools/seo.py`.

- **Fertilizer price update fixed (2026-12-05):** the monthly workflow failed on 4 December 2026 with `KeyError: 'AM203122'`. With its update of
  10 November 2026 Eurostat added triple superphosphate (TSP, over 40%) to `apri_aip_ft`, and `tools/fetch_prices.py` only knew a fixed product list.
  The script now sorts products into reference groups by their code (AM20311x nitrogen, AM20313x potassium, each AM20312x phosphate product on its
  own, because single and triple superphosphate differ strongly in price per tonne of nutrient) and skips an unknown code with a note instead of
  failing. All prices used so far stay the same; TSP prices of 8 countries are added (not used by the calculator, which works with nitrogen).
  The workflow now uses `actions/checkout@v5` and `actions/setup-python@v6` (Node 24 instead of the deprecated Node 20).

- **Reader mode with the full content (2026-11-18):** Safari Reader and Firefox Reader View (Readability) dropped boxes with a few links
  and short text: the molecule pipeline on Medical, the calculator result on Home and Agriculture, the intro of the fertilizer calculator,
  the closing cards on Home and the contact card on "Test your field". `tools/reader_mode.py` (after `apply_design_system.py`, before
  `cachebust.py`) adds the class `ds-content` to the article and the content boxes (no visual effect), gives the closing cards a heading
  without an extra wrapper and turns the contact card into a `<section>`. Checked with Mozilla Readability on all 34 pages: 95 to 102% of
  the text of `<main>` is in the reader view; only button rows, the slider scale and the team's LinkedIn/e-mail links are left out.
  Safari's own Reader could not be tested here.
- **Phone link (2026-11-18):** the phone link on "Test your field" pointed to a placeholder number of the original site (`tel:001555123456789`);
  it now dials the number shown, +49 231 13707127 (`tools/contact_form.py`).

- **No dark mode, light only (2026-11-18):** the site deliberately has no dark mode (same look as the pitch decks). Every page carries
  `<meta name="color-scheme" content="only light">`, and `ds.css` / `ds-home.css` set `color-scheme: only light`, so browsers with an automatic
  dark theme (e.g. Chrome on Android) leave the pages light. Added by `tools/apply_design_system.py`.

- **Home hero, medical half (2026-11-18):** glucose is the first of three figures: "Glucose, tested in human blood (TRL 5)" / "Glukose, in menschlichem
  Blut getestet (TRL 5)", then lactate and creatinine (TRL 4). With three figures the list is one row of three with smaller numbers (`ds-home.css`),
  two columns below 480 px; "TRL" and the number are joined by a non-breaking space.

- **New team photo on "How does it work" (2026-11-18):** the section "We've got your back" / "Wir stehen hinter Ihnen" shows the three founders on the
  wooden bench. The supplied portrait photo (1412 x 1689) is cropped to the 6:5 frame of the section (heads with some sky to the bench) and saved as
  `assets/team-bench-480.webp`, `-768.webp` and `-1200.webp`. `tools/restyle.py` uses these files instead of the old WordPress image.

- **BBCH article, ceiling vs. forecast (2026-11-18):** "40 units" is now "40 kg N per hectare" (ARVALIS writes "unités", i.e. kg N/ha) in the BBCH and
  JUBIL articles, and it is described as JUBIL® practice, not French practice in general. The France section now explains the legal frame:
  the national action programme (arrêté of 19 December 2011, as amended) requires a forecast dose by the COMIFER balance method on every field
  in the vulnerable zones (73% of the agricultural area, about 255,000 farms since 1 September 2021, French government note of July 2022);
  the regional programmes (e.g. Occitanie, Nouvelle-Aquitaine) require the applied dose to match the forecast but allow more if justified by a
  steering tool, a higher nitrogen export/yield or a crop accident. The Germany section adds § 3 (3) DüV (at most 10% more after later
  circumstances) and § 13a (2) no. 1 DüV (red areas: farm total cut by 20%, exemption at 160/80 kg N). Update: the red-area rule is described as still in the ordinance but currently inactive (ruling of the Federal Administrative Court of 24 October 2025 on the Bavarian implementing regulation; six states lifted their red areas, the others suspended controls and sanctions; new ordinance expected from 2028, top agrar 14 September 2026). "Ceiling or forecast" is now the first point
  of the comparison, with a new FAQ entry and six new sources. Reading times updated (BBCH 8 min, Bright Sky 4 min).

- **Bright Sky article, crop development (2026-11-18):** the third use no longer calls CERES a "Weihenstephan wheat model". CERES-Wheat was developed
  by J. T. Ritchie and colleagues at the Blackland Research Center in Temple, Texas (USDA-ARS); the old source (Otter & Bergermeier, GIL vol. 38, 1980s)
  only describes its structure and applications. It is replaced by Rezaei, Siebert, Hüging, Ewert (2018), Scientific Reports 8: 4891
  (doi 10.1038/s41598-018-23101-2, Universities of Bonn and Göttingen): winter wheat development in Germany as a temperature sum corrected for day length
  and vernalisation; modern cultivars need 14 to 18% less temperature sum from emergence to flowering than cultivars of the 1950s and 1960s.

- **TRL levels of the medical sensors (2026-11-17):** corrected to the results of Zhang et al., Science Advances 11(37): eadw6133 (2025),
  full text on Europe PMC (PMC12429024). Lactate and creatinine were shown there on single-use, self-filling screen-printed test strips in
  phosphate buffer (0.5 to 15 mM), with storage stability of under 5 days (lactate) and at least 8 days (creatinine); only glucose was tested
  in human blood. That is "technology validated in the lab", **TRL 4**, for both (before: lactate TRL 5 "ready to be deployed", creatinine
  TRL 3 "experimental PoC"). Cholesterol is not part of the paper and stays at TRL 2. Changed on the Medical page, the home hero, the blue
  closing section, "At a glance", the blog article and in the build scripts, English and German.
  Glucose is added as a fourth molecule in front of the others: in the same paper it was measured with the single-use strips also in an
  untreated human blood sample (spiked 3 to 15 mM, one donor), which the authors call validation under point-of-use conditions, so
  **TRL 5, "tested in human blood"**. Its strips also lost activity within 5 days of storage.

- **Medical: link to the Science Advances article (2026-11-17):** under the molecule pipeline (Glucose, Lactate, Creatinine, Cholesterol)
  a line "Research behind the sensors: New in Science Advances: …" / "Forschung hinter den Sensoren: …" links the blog article
  `/blog/oxygen-scavenger-science-advances/`. Source text in `tools/restyle.py`, German in `tools/i18n_strings.py`.

- **"About us" in the menu (2026-11-17):** the page `/agriculture/from-lab-to-field/` ("About us" / "Über uns") is now in the main menu of every page,
  after "At a glance", in the desktop, mobile and footer menus. Added by `tools/add_about_nav.py` (run after `add_blog.py` and `i18n.py`).
  The table at the top of this file still says the page is not linked from any menu; that no longer applies.
- **Fertilizer calculator sources (2026-11-17):** the sources line under the calculator now also links the blog article
  "Nutrient prices: why the EU reports them and how to use them" / "Nährstoffpreise: Warum die EU sie meldet und wie Sie sie nutzen".

- **Design system from the pitch decks on the home page (2026-11-17):** the home page (EN and DE) now uses the same visual language as the
  NutriSen pitch decks. The source of the system is in `design-system/` (`README.md` with the rules, `Deutsch.md` for German material,
  `tokens.json` with colours, type, spacing and radii); it is not uploaded to the server.
  - `assets/ds-home.css` holds the tokens and all home styles, scoped to `body.home`, and is loaded after `home-split.css`, `brand.css` and `lang.css`.
    Font: Fira Sans, self-hosted in `assets/fonts/` (woff2, Latin subset, no request to Google). Colours: NutriSen blue `#004d9d` for titles and structure,
    green `#06b262` only for NutriSen and its results, `#048048` for green text and buttons (contrast), tint `#eaf2fb` for cards. No shadows, no borders on cards,
    no gradients except the soft white fade under the hero photos, as on the title slide.
  - Hero: each half is built like the title slide: photo across the top with a white fade, eyebrow, blue headline, lead, two big stat callouts
    (green for the farm figures, blue for the medical ones) and the button. Trust line on the tint colour.
  - Savings calculator: one tinted panel, the result as a big green figure on white. Awards: tinted cards. Team: name in blue, role in green.
  - Every section title has an UPPERCASE eyebrow, and the page ends with the blue closing section ("Let's plan the 2027 season together" /
    "Planen wir die Saison 2027 gemeinsam") with two numbered cards (farms, medical) and a white contact card. These texts are in `tools/apply_design_system.py`.
- **Design system on all pages (2026-11-17):** `assets/ds.css` is linked on every page right after `lang.css` and holds the tokens, Fira Sans
  and the shared components (`brand.css`, `blog.css`, `usecases.css`, `fcalc.css`, the savings calculator) in the pitch-deck look. Page headers are
  white content-slide headers (green eyebrow, blue title); pages with a photo show it on the right half with a white fade, like the title slide.
  Cards are tinted, call-to-action bands are the blue closing slide with a white button, the practice-case bars are green for less and blue for more
  fertilizer, and the fertilizer calculator shows today's practice in neutral grey and NutriSen in green. The emoji in the calculator headings are removed.
  The old style sheets stay in place underneath; `ds.css` overrides them. `tools/apply_design_system.py` adds the link to every page.

- **Home hero (2026-11-01):** the two stacked banners are replaced by a full-screen audience split. Farmers get
  "Test your field for free" with the 20% fertilizer saving and up to 10% yield figures from the agriculture page.
  Medical-device makers get "Get in touch" (mailto info@nutrisen.eu, the old Outlook booking calendar of livesen.eu was removed) with the lactate and creatinine readiness levels. A strip of
  awards sits underneath. Styles are in `assets/home-split.css`; `tools/apply_home_split.py` applies the change
  and is safe to re-run after a refresh.

- **Two languages (2026-11-01):** English stays at the existing URLs (`lang="en"`). A full German version lives
  under `/de/`. A DE | EN switcher sits in the header of every page that has a translation, and every page
  carries `canonical` and `hreflang` tags. The legal pages keep their German URLs (`/impressum/`,
  `/datenschutzerklarung/`) and have new English courtesy translations at `/legal-notice/` and `/privacy-policy/`.
  All translations are in `tools/i18n_strings.py`; `tools/i18n.py` generates the pages.
  Two wording bugs were fixed on the way: the contact form button read "Seed" (now "Send" / "Absenden"), and the
  English contact page said "Telefon:" (now "Phone:"). The typo "Haftungsauschluss" in the German legal notice is fixed.

- **Practice cases page (2026-11-01):** `/agriculture/use-cases/` (German: `/de/agriculture/use-cases/`) shows five
  farm results from 2025/2026 (fertilizer vs. the standard recommendation, yield, economic result) with a bar chart,
  four headline figures and a link to the free field test. It is added to the Agriculture menu on every page.
  Styles: `assets/usecases.css`; generator: `tools/add_usecases.py`.

- **Savings calculator (2026-11-02):** a slider for farm size on the home page and the agriculture page shows the
  possible saving on fertilizer as an "up to" value: up to 90 EUR per ha with up to 30% less fertilizer, calculated
  with 30 EUR per ha for every 10% of fertilizer (fertilizer prices of 2025-2026, as in the practice cases). It sends
  the visitor to the free field test with the farm size pre-filled. No extra revenue is shown. Statements about
  extra yield are worded cautiously throughout ("in some cases", "in individual cases"). CSS and JS are inlined into
  the page. Sources: `assets/calc.css`, `assets/calc.js`; generator: `tools/add_calculator.py`.
- **Speed pass (2026-11-02):** `tools/optimize.py` runs last. All photos and graphics are WebP (larger than 1920 px
  are scaled down), the home hero uses small responsive images, fonts are woff2 only with `font-display:swap` and
  the three most used faces are preloaded, HTML comments and dead scripts (emoji, Gutenberg i18n, old-IE banner)
  are gone, inline CSS is minified, images below the fold are lazy, `background-attachment:fixed` is removed, and
  the site's analytics script (cdn.pagepulse.info) is switched off (see "Analytics switch" below). `.htaccess` (Apache,
  IONOS) and `_headers` (Netlify/Cloudflare style) add compression and one-year caching for assets.

  | Page transfer (gzip, scrolled to the end) | Before | After |
  | --- | --- | --- |
  | Home, desktop | 1,817 KB | 310 KB |
  | Home, mobile | 2,320 KB | 562 KB |
  | Agriculture, desktop | 1,131 KB | 229 KB |
  | How does it work, mobile | 1,804 KB | 379 KB |

- **NutriSen fertilizer calculator (2026-11-02):** `/agriculture/calculator/` (German: `/de/agriculture/calculator/`)
  compares the usual fertilization with a NutriSen fertilization in three applications (fertilizer, price per
  tonne, N content, target kg N/ha, costs, savings, detail table). In the Agriculture menu on every page, and linked
  from the quick calculator. Sources: `assets/fcalc.js`, `assets/fcalc.css`; generator: `tools/add_fertilizer_calc.py`.
  - **Where the prices come from (free sources only, nothing is invented):**
    Eurostat dataset `apri_aip_ft` "Purchase prices for fertilisers", EUR per tonne of nutrient, annual 2025, per
    Member State. Only products that match a fertilizer in the list are suggested: KAS = CAN, ASS = AN with sulphur,
    urea, AHL = UAN. For Alzon Neo, DAP and Innofert Star there is no EU price, so the user enters their own.
    The dataset is marked provisional by Eurostat and some countries clearly report in another unit, so values outside
    0.6x to 1.7x of the EU median of the nutrient group are not used (shown as "enter your own price"). Austria and
    Malta are not in the dataset. The EU Agri-food data portal supplies a monthly EU nitrogen price indicator that
    is shown as a trend only. It is not used in any cost calculation, because it is aggregated by nutrient and its
    unit basis differs from Eurostat's. Every price can be overwritten with the user's own purchase price.
  - **Refreshing the prices:** `python3 tools/fetch_prices.py` rewrites `assets/fertilizer-prices.json`. The GitHub
    workflow `.github/workflows/update-fertilizer-prices.yml` does this monthly and commits changes. The page reads the
    JSON at runtime, so no rebuild is needed. The browser cannot call the EU API directly (no CORS), hence the file.
  - The disclaimer text on the page (market data source, no liability) was provided by the site owner. The
    paragraph about Eurostat was added to cover the second source.

- **Blog (2026-11-01):** `/blog/` (German: `/de/blog/`) with five articles, each 3 to 5 minutes of reading time, in English
  and German and linked in the main menu: "Nutrient prices: why the EU reports them and how to use them" and "JUBIL®: where
  the stem-juice nitrate test comes from and why it works" (links to the ARVALIS page `arvalis.fr/jubil-en-detail`). The
  texts are in `tools/blog_content.py` (both languages, with their sources); `tools/add_blog.py` builds the pages and
  `assets/blog.css` styles them. Every statement is taken from the sources listed under each article. The reading time
  is computed from the word count at 200 words per minute. To add an article, add an entry to `POSTS` and register its
  key and slug in `tools/i18n.py`.

- **Article on BBCH stages, Germany vs France (2026-11-02):** `/blog/bbch-winter-wheat-germany-france/` (German: `/de/blog/...`). Explains the
  BBCH codes for winter wheat and compares how German practice (fertiliser ordinance requirement values, three doses, the TLL
  nitrate quick test) and French practice (bilan prévisionnel, ARVALIS timing advice, JUBIL®) tie nitrogen to growth stages. Sources are
  listed under the article. Posts can now carry their own `date` and `date_txt` in `tools/blog_content.py`.

- **Short article on the DWD Bright Sky API (2026-11-02):** `/blog/dwd-bright-sky-api-farmers/` (German: `/de/blog/...`), 3 minutes. Explains
  the free, open-source JSON API for DWD open weather data (no API key, DWD terms of use apply), what it returns, five uses on a farm
  and its limits (nearest station, spare-time service, DWD source note). The example call in the article was tested live. Every use in the article
  has a reference (QS and TOPPS drift guidance, Yara newsletter and TLL for urea timing, CERES wheat model for temperature sums, DWD warning criteria); uses without a
  reference were removed. The origin of the name BBCH is referenced to the EPPO Reporting Service 2016/204.

- **FAQ in every article (2026-11-02):** each blog post ends with three questions and answers (`faq` list per post in `tools/blog_content.py`,
  English and German). Rendered as native `<details>` elements, so no JavaScript, and added to the page as `FAQPage` structured data by
  `tools/seo.py`. The answers only restate what the article says. The FAQ is not counted in the reading time.

- **LiveSEN funding note (2026-11-02):** the 2018 card on the About page names the funding (ERC Proof of Concept, Horizon 2020, grant
  agreement No 790155, 1 June 2018 to 30 November 2019) and links the CORDIS record `https://cordis.europa.eu/project/id/790155`.
  The CORDIS page lists the call as ERC-2017-PoC. The 2017 card links REDOX SHIELDS the same way (ERC Starting Grant ERC-2016-STG, grant agreement No 715900,
  1 March 2017 to 31 August 2022, host TUM, `https://cordis.europa.eu/project/id/715900`). The page "At a glance" names both grant agreement numbers. The booking calendar button is still a mailto link until a NutriSen booking URL exists.

- **Visibility in AI assistants (2026-11-02):**
  - New page `/nutrisen-at-a-glance/` (German: `/de/nutrisen-at-a-glance/`, menu item "At a glance" / "Auf einen Blick"): a definition list of
    key facts (company, founded, headquarters, register, managing directors, team, contact, agriculture, medical, research origin, awards),
    a four-question FAQ and links to the main pages. Texts in `tools/facts_content.py`, built by `tools/add_blog.py`. All facts come from this
    website (Impressum, About us, Medical, Agriculture) and the CORDIS record. The founding year 2023 comes from the original Impressum
    description; check it, as the awards have no exact dates on the site either.
  - `llms.txt` (written by `tools/seo.py`): short description of the company and the key pages, English and German.
  - `robots.txt` names the common AI crawlers explicitly (all allowed). Remove an entry to block that crawler.
  - Structured data: the Organization block now has the legal name, register number, team members with job titles and profile links, awards
    and topics. The page "At a glance" carries `AboutPage` and `FAQPage` data. Blog posts use a slim publisher block.

- **Article on the Science Advances paper (2026-11-02):** `/blog/oxygen-scavenger-science-advances/` (German: `/de/blog/...`), 3 minutes, with FAQ. Summarises
  "A universal oxygen scavenger for oxidase-based biosensors" (Science Advances 11(37): eadw6133, 12 September 2025, DOI 10.1126/sciadv.adw6133) from the
  Crossref abstract, links the DOI and carries the paper as `citation` in the structured data. Authors Tobias Vöpel, Alaa A. Oughli and Nicolas Plumeré are
  part of the NutriSen team. Only statements of the abstract, the author affiliations and facts from this website are used; the numbers (below 50% without, 99% with the scavenger) are the authors'. Nothing is added on top.

- **Safari feedback (2026-11-02):**
  - Home hero: the panels no longer grow on hover. Both panels share one row grid (CSS subgrid), so tag, headline, text, figures and buttons
    start at the same height on both sides. Browsers without subgrid keep the old bottom-aligned layout.
  - No grey behind the achievements and the team: the home sections are white, cards in white sections are white with a thin border, and the
    savings band on the home page is white (`body.home .ns-calc` in `assets/brand.css`).
  - Reader mode: `tools/semantic.py` (last step) wraps the page content in `<main id="main"><article>` and turns the content `<header>` blocks
    into `<div>`s, because readers drop `<header>` blocks and look for one main article. FAQ answers are now always visible (headline plus
    paragraph) instead of collapsed, since readers skip collapsed content. Checked with Mozilla Readability: 89 to 100% of the text of every page
    is extracted, the rest are buttons. Safari's own Reader could not be tested here.

- **Stress test and contact form (2026-11-03):**
  - All 34 pages were tested at desktop and phone width: no JavaScript or console errors, no failed requests, no 404s, no horizontal overflow, no broken
    images, 432 internal links ok, sitemap and hreflang ok, structured data valid, 29 of 33 external links answer (LinkedIn, GitHub and the DOI redirect block
    automated checks but are fine in a browser). Accessibility fixes: field labels in the calculator and the contact form, accessible names for the logo and the mail icon, unique SVG ids.
  - Content check against www.nutrisen.eu: the live site is unchanged since the mirror. All differences are the intended ones (new split hero, claims "up to 30% / 90 EUR per ha",
    no extra revenue, 2025 to 2026 prices, three team members, info@nutrisen.eu, typo fixes, "Get in touch" instead of the booking calendar).
  - The old contact form needed the WordPress backend (`/wp-admin/admin-ajax.php`) and cannot work on static hosting. `assets/contact.js` replaces it and posts to
    `contact.php` (PHP, sends one e-mail to info@nutrisen.eu, stores nothing, honeypot and 3-second check against bots, no captcha). On a host without PHP, such as GitHub Pages, the visitor sees
    a message with the e-mail address. Tested with PHP 8.3 and a mail sink in English and German. `tools/contact_form.py` applies it in the build.
  - `DEPLOY-IONOS.md` is the step-by-step guide for the move to IONOS. `tools/package.py` builds the upload ZIP. `.htaccess` contains the HTTPS and www redirects as a commented block for the go-live.

- **Fertilizer calculator alignment (2026-11-03):** on desktop (901 px and wider) the two columns share one row grid (CSS subgrid, `assets/fcalc.css`), so the
  headers, the three applications, the amount and cost lines and the totals sit at the same height on both sides, whatever the length of the price notes.
  On narrow screens the columns are stacked as before. Run `tools/cachebust.py` after changing the file.
  All fields of the calculator (country, area, fertilizer, price, N content, target) have the same fixed height of 46 px. The selects use their own arrow
  (`appearance:none`), because Safari draws native selects with a different height than text inputs.

- **Europe figures on the Agriculture page (2026-11-03):** the three boxes ("2 Million tons of fertilizers", "2 Billion €", "20 Million tons of CO2") keep each number on one
  line, with one common font size that scales with the width of the box (`.nb-stat` in `assets/brand.css`, container query units), and the labels start at the same height.

- **Hero glass boxes (2026-11-03):** the two labels above the headlines have the same width and height, and the figure boxes (15% / 10% and Lactate / Creatinine) are the same size on both sides.
- **Cache busting (2026-11-03):** `tools/cachebust.py` (last step) adds `?v=<hash>` to every `assets/*.css` and `assets/*.js` reference. The hosting caches
  these files for a long time (GitHub Pages 10 minutes, the `.htaccess` for IONOS one month), so without it visitors can keep seeing an old style
  sheet after an update. Run it again after every change to a CSS or JS file in `assets/`. The home buttons no longer move on hover either.

- **Corporate design on all pages (2026-11-02):** `assets/brand.css` holds the shared components (navy to blue hero bands,
  green call-to-action bands, white cards with soft shadows, Poppins, green and blue buttons). `tools/restyle.py`
  rebuilds the content of the home page (awards and team), Medical, Agriculture, How does it work, Test your field,
  About us and the two legal pages with these components. The texts and images are taken from the existing pages, so all
  translations keep working. The placeholder page `/the-npknowledge/` is removed (`tools/prune.py`).

- **Average saving (2026-11-02):** besides the "up to" values, the home hero, the Agriculture page and the last step of
  "How does it work" now state that fertilizer use drops by about 15% on average (about 45 EUR per ha at 30 EUR per ha for
  every 10%). The 15% figure is the owner's statement; "up to 30%" and "up to 90 EUR per ha" stay as the upper bound.

- **Analytics switch (2026-11-02):** the original site's analytics script (cdn.pagepulse.info) is OFF, because the site has no
  consent banner (GDPR). The code stays in every page and only runs when the page has `<meta name="ns-analytics" content="on">`
  (default `off`, set right after `<meta charset>`). To turn it back on for all pages, run in the repository root:
  `grep -rl 'name="ns-analytics"' --include=*.html . | xargs sed -i 's/name="ns-analytics" content="off"/name="ns-analytics" content="on"/'`
  and put a consent banner in front of it first. To turn it off again, swap `on` and `off`. `tools/optimize.py` produces this state.

- **SEO (2026-11-02):** `tools/seo.py` runs last and is safe to re-run.
  - Every page has a unique title (50 to 60 characters, with the search term) and a description of 120 to 160 characters, in
    English and German. The texts are in the `T` table at the top of the script. The home pages now have one `<h1>`.
  - One absolute canonical per page (the old relative one is gone), robots meta, Open Graph and Twitter tags with a 1200x630
    image per language (`assets/og-en.jpg`, `assets/og-de.jpg`, rendered by `tools/make_og.js` from `tools/og-card.html`).
  - Structured data (JSON-LD): Organization and WebSite on the home pages (company data from the Impressum), BreadcrumbList on
    every other page, BlogPosting on the two articles, WebApplication on the fertilizer calculator. The old LocalBusiness block of the
    IONOS site is removed: it had the wrong e-mail (info@livesen.eu), empty fields, a broken logo path and invented opening hours.
  - `sitemap.xml` (22 URLs, with hreflang alternates, legal pages left out) and `robots.txt`. After the go-live, submit
    `https://www.nutrisen.eu/sitemap.xml` in Google Search Console and Bing Webmaster Tools.
  - Host name: `www.nutrisen.eu` is the canonical one (the live site redirects `nutrisen.eu` to it). Set up the same 301 redirect
    at IONOS, plus http to https.

## Refreshing the mirror

```
tools/fetch.sh /tmp/nutrisen-work        # downloads pages and assets with wget/curl
python3 tools/build.py /tmp/nutrisen-work /tmp/nutrisen-out
```

Then copy the contents of the output directory over this repository and run, in this order (needs `pip install pillow` and Node.js):
`prune.py`, `apply_home_split.py`, `add_usecases.py`, `add_calculator.py`, `add_fertilizer_calc.py`, `add_blog.py`, `restyle.py`, `i18n.py`, `optimize.py`, `contact_form.py`, `add_about_nav.py`, `seo.py`, `semantic.py`, `apply_design_system.py`, `how_it_works.py`, `reader_mode.py`, `cachebust.py` (all in `tools/`, each as
`python3 tools/<name>.py .`). Copy the new files into a fresh `assets/` first: `home-split.css`, `lang.css`,
`usecases.css`, `calc.css`, `calc.js`, `fcalc.css`, `fcalc.js`, `fertilizer-prices.json`, `nutrisen-logo.webp`, `blog.css`, `brand.css`, `og-en.jpg`, `og-de.jpg`, `ds-home.css`, `how.css`, `how-*.webp`, `about-livesen-map-*.webp`, `team-bench-*.webp` and the folder `fonts/`. `i18n.py` refuses to run twice on the same files.
