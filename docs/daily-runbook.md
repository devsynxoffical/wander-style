# Daily SEO runbook: wanderandstyles.com

Run once a day. Each run: check data, do the next 2 to 3 backlog items, log, commit, report.

## Target: 2,000 impressions per day by 2027-01-16 (client goal; deadline moved up on 2026-12-26)

Baseline: about 350/day (Dec 17-23, 2026). Sprint milestones (7-day daily average in Search Console): 800/day by 2027-01-02, 1,400/day by 2027-01-09, 2,000/day by 2027-01-16.
Every daily run reports the last 7-day daily average against 2,000 in the tracker.

Sprint rules (until the target is hit):
- Publish 3 new posts every day (about 60 in 3 weeks). New pages on low-competition, proven-demand topics are what moved Texas Roadhouse from 28 to 579 impressions a week.
- Each new post: quick answer box, question H2s, table, FAQs, 3+ internal links (and 2 links into it from older posts), Yoast title under 60, IndexNow ping, featured image + 1 in-content image. The old-post image backlog pauses until the target is hit.
- Every day also: one CTR or page-2 fix on an existing post using its real Search Console queries.

Topic queue (work top down, skip anything already published):
1. Restaurant menus and family meals: Olive Garden family meal, Chili's 3 for Me and family meals, Outback family meal, LongHorn Steakhouse menu prices, Cracker Barrel family meal, Applebee's family meal, Red Lobster menu prices, Golden Corral prices, Cheesecake Factory menu, Dunkin menu prices, Starbucks menu prices.
2. Airline personal item and carry-on sizes: one guide per airline (United, American, Delta, Southwest, Spirit, Frontier, JetBlue, Alaska, Allegiant) plus a comparison hub. Facts from the airlines' own pages.
3. Sale calendars: Nike January sale, Lululemon We Made Too Much, Zara sale dates, UGG sale, North Face sale, Next sale dates (UK), John Lewis sale (UK), M&S sale (UK), Boots offers (UK).
4. Seasonal: Valentine's Day outfits, Valentine's dinner deals at chain restaurants, Presidents Day sales 2027, Super Bowl food deals 2027, spring break packing list, Easter brunch.
5. "Is X legit" reviews: Shein, Temu, Cider, Halara, Quince.

## 1. Check (every day)
1. Search Console via OpenSEO (`get_search_console_performance`, site `sc-domain:wanderandstyles.com`), last 7 days vs previous 7, by page and query. Save to `data/gsc/YYYY-MM-DD.json`.
2. Note: new queries with 20+ impressions, pages that dropped 3+ positions, pages at position 8 to 20 (striking distance), CTR under 1% with 200+ impressions.
3. Any striking-distance page or low-CTR page goes to the top of the backlog (title/description rewrite, answer box, FAQ from its real queries).

## 2. Work rules
- Snapshot a post's raw content to `data/snapshots/YYYY-MM-DD/` before editing it.
- Facts (prices, dates, specs, policies) come from the official source where reachable, otherwise give ranges and say "typically". Never claim hands-on testing.
- Titles max 60 characters, descriptions 120 to 160.
- Every new post: quick-answer box, question H2s, a table where useful, FAQs, 2+ internal links (to its coupon store and a related post), Yoast title and description, one H1.
- Images (client rule, 2026-12-25): every new or updated post and page gets a featured image (1200x630 or larger) and an in-content image section: one image after the intro or quick answer and one per 300-400 words, placed under a section heading, full content width, with descriptive alt text and a short caption. Source: AI images from Porter Metrics (creative.generate, profile image.text, 16:9, about $0.07 each; never Higgsfield). Prompts are generic scenes only (no real people, no logos, no branded products) and live in `data/image_plan_ai.json` (built by `scripts/image_plan_ai.py`). Record each finished asset_url with `scripts/save_url.py IDX=URL`, then run `python3 scripts/add_images.py apply_ai` to upload, add alt text and place them (placed items are tracked in `data/image_placed_ai.json`). Generate one image per call: parallel calls crash the session. Never copy brand or product photos from other sites.
- Image backlog: each daily run, generate and place the next 15 pending items in `data/image_plan_ai.json` until all are placed.
- Check new or changed pages on mobile (390 px screenshot), fix layout problems.
- Log every change in `docs/tracker.md`, commit and push to `claude/inspiring-mccarthy-7ytspm`.
- Coupon store pages (`hawk_store`) cannot be edited through the API: add those tasks to the manual list in the report.

## 3. Backlog (top first; remove an item when done)
| # | Task | Target keyword (volume) | Type |
|---|---|---|---|
| 0b | MandM review: ranks 6 for "mandmdirect" (91 imp, 0 clicks). If CTR still 0 by 2027-01-01, test a new title | mandmdirect | Watch |
| 2 | Lululemon vs Alo comparison | lululemon vs alo (3.6k US) | New post |
| 3 | Is Huckberry legit? review + how to get a Huckberry promo code | huckberry promo code (5.4k US), is huckberry legit (390) | New post |
| 4 | MandM Direct returns explained | mandm direct returns (5.4k UK) | New post |
| 5 | Soft glam makeup step-by-step | soft glam makeup (9.9k US) | New post |
| 7 | Update existing /best-earplugs-for-small-ears-complete-buying-guide-2026/ (pos 27), link Loop store | earplugs for small ears (880 US) | Update |
| 8 | On the Beach post: "Is On the Beach legit?" section + FAQs | is on the beach legit (480 UK) | Update |
| 9 | Gymshark vs Lululemon: add answer box, table, FAQs | gymshark vs lululemon (210 US) | Update |
| 10 | Answer box + FAQs on remaining review and comparison posts, 2 per day | various | Update |
| 11 | Rewrite one early spun-text post per day (IDs 189 to 384) | quality | Update |
| 12 | Celebrity trends: monthly roundup for January 2027 | celebrity fashion trends | New post |

## 4. Weekly and monthly
- Monday: `scripts/crawl_audit.py`, fix new issues.
- 1st of month: monthly report PDF (`scripts/build_monthly_plan_pdf.py` style), refresh year in titles where content changed.
- January first week: update "2026" to "2027" in titles only where the content is refreshed.

## 5. Manual tasks for the client (repeat in reports until done)
- Upload IndexNow key file `a06e417a5a4f42c5b5b534cf9009e7b2.txt` (content: the same key) to the site root.
- Create coupon stores: Gymshark, Nike, Huckberry, Jet2holidays, loveholidays, On the Beach.
- Dunelm store: link to /dunelm-sale-dates/ and fix "About Dunelm" grammar. NOBL store: link to /nobl-luggage-review/.
- MandM Direct coupon store (/coupon-store/mandmdirect/): clicks fell 14 to 4 and position 31 to 38 (4-13 Dec vs 15-24 Dec). Remove expired codes, add current ones, add 150+ words (delivery, returns, student discount) and link to the MandM review. Same for the Paula's Choice store (124 imp, position 59).
- Earlier list: MetForm noindex, Facebook link, category H1, Elementor add-ons, Delay JS test, Hostinger CDN, GA4, Bing Webmaster Tools.

## Image source status (2026-12-28)
Porter Metrics `creative.generate` returned NO_BALANCE after 9 images on 2026-12-28. Until the client tops up Porter credits or approves another source, new posts reuse suitable images already in the WordPress media library. Never Higgsfield.

## Source-accessible topic queue (added 2026-12-30)
Official sources reachable from this environment: GOV.UK (www.gov.uk, content API at /api/content/<slug>), the US airline sites already used (aa.com, delta.com, jetblue.com, flyfrontier.com). Next: UK school holiday planning is council-level (skip); GOV.UK topics with travel demand: Global Health Insurance Card (GHIC), EU Entry/Exit System and ETIAS guidance for UK travellers, driving abroad and IDPs, UK minimum wage and holiday entitlement 2027 (statutory leave calculator), child passport.

## Image rules (from 2027-01-01, user instruction, mandatory)
1. One image, one post. Never reuse a media library image on another post (featured or in-content). Call add_images.assert_unique(s, b, mid, pid) before assigning. If no generator has credits, publish the post text and flag the images as pending; do not borrow another post's image.
2. Every upload is WebP (add_images.upload converts automatically; max width 1600, quality 82).
3. Filename, media title and alt text must describe that post's topic (no Gemini_Generated_Image_*, no other post's names).
4. Image sources: Porter creative.generate (credits renew monthly); never Higgsfield directly. Vercel AI Gateway needs a card on file (403); vidIQ has too few credits.
5. After image work, run the reuse audit (fix_images_2027_01_01.audit) and expect zero reused media and zero JPEG/PNG in posts.
