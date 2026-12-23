# Wander & Styles: SEO, AEO and GEO plan

Prepared 2026-12-23. Data: Google Search Console (via OpenSEO), live crawl of 84 URLs, WordPress and Yoast settings.

## 1. Where the site stands

| Metric | Value |
|---|---|
| Search Console data since | 2026-11-17 (new to Google) |
| Clicks / impressions (to 2026-12-20) | 125 / 7,752 |
| CTR | 1.6% |
| Average position | 9 to 25, about 20 in mid December |
| Indexable content | 44 posts, 12 pages, 9 coupon stores, 11 categories, 7 coupon categories |
| Stack | WordPress, Astra + Elementor Pro, Yoast SEO 29.1, WP Rocket, Smush Pro, Hawk Coupons, Hostinger |

**What already works (from search data)**
- UK retailer intent: "is mandm legit" (438 impressions), "m and m direct discount code", "dunelm 10 off".
- Brand vs brand: NOBL vs Samsonite ranks 4 to 5 (1,021 impressions).
- Menus and prices: "texas roadhouse family meal" ranks 9 (478 impressions).
- Trend questions: "what celebrity fashion trends are big for 2026" ranks 2.6.
- Long, conversational AI-style queries already reach the site (for example Athleta jacket price questions, holiday menswear buying questions). This is the AEO/GEO opening.

**Business model read**: a coupon and affiliate publisher. Money pages are coupon stores; traffic pages are reviews, comparisons and guides that link into them.

## 2. Done on 2026-12-23

All changes are reversible from `data/snapshots/2026-12-23/`.

| Area | Change | Count |
|---|---|---|
| Titles | Rewritten to 60 characters or less, matched to real Search Console queries | 39 posts, 10 pages |
| Descriptions | Written or rewritten (120 to 160 characters) | 42 |
| Coupon stores | Coupon-intent titles with auto-updating month and year (e.g. "MandMDirect Discount Code: Up to 20% Off, December 2026"), wrong-brand descriptions fixed | 9 |
| Categories | Duplicate brand in titles removed, "2027" removed, intro text added on page | 11 |
| Coupon categories | Titles and descriptions added (had none) | 7 |
| H1 | Duplicate H1 removed from post bodies (template already prints the title) | 23 posts |
| Images | Alt text added from descriptive file titles | 33 images |
| Content | Writer placeholders removed (were visible to readers) | 5 in 2 posts |
| Content | Bare "feefo"/"trustpilot" link chips turned into proper source citations | 12 in 2 posts |
| Content | Run-together sentences fixed ("value.Two brands") | 20 posts |
| AEO | "Quick answer" box added under the intro | 5 top pages |
| Schema | Organization set: name, alternate name, logo, Instagram | sitewide |
| GEO | llms.txt regenerated with an accurate site summary | sitewide |
| Index hygiene | Empty page `/store.uk.co/` (404 in sitemap) moved to draft | 1 |

**Crawl before and after**: titles too long 33 to 0, double H1 23 to 0, wrong-length descriptions 15 to 0, missing descriptions 17 to 8 (now only the MetForm page and minor pages), pages with images missing alt text 51 to 18 (the rest is one hidden, empty pop-up image in the coupon plugin).

## 3. Needs a manual step in WP admin

| # | Task | Why | Where |
|---|---|---|---|
| 1 | Hide "Forms" (metform-form) from search results | A contact form is indexed and in the sitemap | Yoast SEO > Settings > Content types > Forms > Show in search results: off |
| 2 | Check the Facebook link in the header (`facebook.com/zidan5715`) | Looks like a personal profile; if it is not the brand page, replace it, then add it to Yoast > Site representation | Elementor header |
| 3 | Category archive H1 | The H1 is "Explore Travel", the category name sits in an H2; swap them | Elementor > Theme Builder > Archive template |
| 4 | Remove unused Elementor add-ons | 4 add-on packs (ElementsKit, Happy Addons + Pro, Royal Addons + Pro, Unlimited Elements + Pro) load extra CSS/JS on every page; keep only what widgets actually use | Plugins, after checking each template |
| 5 | Test WP Rocket "Delay JavaScript execution" | Biggest speed gain left; must be tested because it can break menus and coupon reveal pop-ups | WP Rocket > File Optimization, then click through header menu and a coupon |
| 6 | Hostinger CDN caching of HTML | Responses show `hcdn BYPASS` and `max-age=0`; median response 784 ms | hPanel > Performance > CDN |
| 7 | GA4 | No GA4 property for this site in the connected account | Add devsynxoffical@gmail.com to the property, or create one via Site Kit |
| 8 | Bing Webmaster Tools | ChatGPT search and Copilot use Bing's index | Import from Search Console, submit sitemap |

## 4. SEO plan (technical and on-page)

**Month 1 (January 2027)**
1. Finish section 3 items.
2. Rewrite the weakest early posts (IDs 189 to 384). Several read like spun text ("on the hand", "how durable they're the features"), which hurts quality signals. Start with NOBL vs Samsonite (1,021 impressions) and Hoka vs Brooks.
3. Refresh year-specific posts in the first week of January: update "2026" in titles, H1s and content to 2027 only where the content is actually updated.
4. Internal linking: every review and comparison links to its coupon store page, and every coupon store links back to the related review. Example: MandM review to MandM coupon store to MandM Cyber Steals and back.
5. Add an "Updated on" date and author box with credentials to every post (Article schema already includes the author).

**Month 2 (February)**
1. Coupon store pages: add 150 to 300 words of unique content each (how to use the code, delivery and returns summary, best time to buy, FAQ). These pages rank 30 to 70 now because they are thin.
2. Build out the 3 strongest clusters (section 6).
3. Fix "Related Reads" in the Texas Roadhouse post: those titles must link to real posts or be written.

**Month 3 (March)**
1. Quarterly crawl audit and Search Console review (`scripts/crawl_audit.py`).
2. Prune or merge posts with no impressions after 90 days.
3. Core Web Vitals pass after add-on clean-up.

## 5. AEO plan (answer engines: AI Overviews, featured snippets, People Also Ask, voice)

1. **Answer first**: every post opens with a 40 to 60 word direct answer (the "Quick answer" box). Done for 5; roll out to all comparison, review and "is X legit" posts.
2. **Question headings**: use the exact question people search as H2/H3 ("Is MandM Direct legit?", "How many people does a Texas Roadhouse family meal feed?"), answered in the first sentence below.
3. **Comparison tables**: every "X vs Y" post gets a summary table (price, durability, warranty, best for). Tables are lifted into AI answers and snippets.
4. **FAQ sections** built from real Search Console questions (we already have them in `data/gsc_page_query_2026-12-20.json`).
5. **Lists with numbers**: prices, sizes, dates, percentages. Answer engines prefer specific facts.
6. **Freshness**: visible updated date, monthly review of coupon and price pages.

## 6. GEO plan (generative engines: ChatGPT, Perplexity, Gemini, Copilot)

1. **llms.txt**: live and now accurate (Yoast). Keep the homepage description current; it feeds the summary.
2. **Entity clarity**: one consistent description of Wander & Styles across the About page, Organization schema, Instagram bio and any directory listing. Add sameAs links for every real profile.
3. **Author authority**: author pages for Eva Morgan and Syed Muneeb Ali with a photo, expertise and social links (Yoast author schema supports Instagram, LinkedIn and others).
4. **Cite sources**: reviews cite Trustpilot, Feefo and official policy pages inline (started today). LLMs prefer pages that show where facts come from.
5. **Original data**: publish things only this site has, for example "we tested 50 MandMDirect codes: how many worked" or average discount per store. Original data gets cited.
6. **Be mentioned where LLMs read**: Reddit and Quora answers on "is X legit" and coupon questions, inclusion in "best UK voucher sites" lists, digital PR.
7. **Bing**: Bing Webmaster Tools plus IndexNow for fast indexing (ChatGPT search depends on Bing).
8. **Track AI visibility**: OpenSEO AI visibility tracker for prompts like "is mandm direct legit", "nobl vs samsonite", "best uk discount code sites" (needs credits).

## 7. Content plan (topic clusters)

Each cluster: coupon store page (money page) + review + comparison + sale guide + FAQ-style posts.

| Cluster | Existing | Next articles |
|---|---|---|
| MandMDirect | Coupon store, review, Cyber Steals | MandMDirect sale dates and best time to buy; MandMDirect returns explained; MandMDirect vs Sports Direct |
| Dunelm | Coupon store | Is Dunelm good quality? review; Dunelm sale dates; Dunelm vs IKEA |
| Paula's Choice | Coupon store (182 impressions, pos 60) | Best Paula's Choice products; Paula's Choice vs The Ordinary; Is Paula's Choice worth it? |
| Huckberry | Deals post, MeatEater post | Huckberry review: is it legit?; best Huckberry jackets; Huckberry sale dates |
| Luggage | NOBL vs Samsonite, NOBL store | NOBL Travel review; best carry-on luggage under $200; Samsonite vs Away |
| Running and activewear | Hoka vs Brooks, Gymshark vs Lululemon, P.E Nation vs Athleta | Hoka vs Brooks for standing all day (query exists); best running shoes for beginners; Lululemon vs Alo |
| Restaurant menus | Texas Roadhouse, Panda Express, Peet's | Texas Roadhouse menu with prices; Texas Roadhouse Early Dine; Panda Express family meal |
| UK travel | loveholidays, On the Beach, Hostelworld, Hotels.com vs Booking.com | Is On the Beach legit?; loveholidays vs Jet2holidays; TUI vs loveholidays |
| Celebrity fashion | 7 trend posts | Monthly trend roundups; "how to copy" posts per celebrity look |

**Pace**: 8 to 12 articles a month plus 4 refreshes. Process: `docs/content-sop.md`.

## 8. Authority and links

- 5 to 10 quality links a month: guest posts on UK fashion, travel and deals blogs; digital PR around original data; unlinked brand mentions.
- Partner pages: ask brands with coupon stores (affiliate partners) for a link from their "where to find our codes" or press page.
- Pinterest for fashion and travel posts (strong referral and discovery channel).

## 9. Targets and reporting

| Metric | Now (5 weeks) | Target end of March 2027 |
|---|---|---|
| Monthly impressions | about 7,000 | 25,000+ |
| Monthly clicks | about 110 | 800+ |
| CTR | 1.6% | 3%+ |
| Pages with clicks | 32 | 60+ |
| Top 10 keywords | not measured (no credits) | tracked weekly once rank tracking has credits |

Targets depend on publishing pace and links; they are goals, not guarantees.

Reporting: weekly Search Console check, monthly report in `reports/`, every change logged in `docs/tracker.md`.

## 10. Tools status

| Tool | Status |
|---|---|
| Search Console | Connected to OpenSEO, data flowing |
| WordPress API | Connected (application password), Yoast and WP Rocket abilities available |
| OpenSEO credits | 0: needed for keyword volume, rank tracking, backlinks, AI visibility |
| Semrush API units | 0 |
| GA4 | Not connected |
