# Daily SEO runbook: wanderandstyles.com

Run once a day. Each run: check data, do the next 2 to 3 backlog items, log, commit, report.

## Target: 2,000 impressions per day (client goal, set 2026-12-25)

Baseline: about 350/day (week of Dec 16-22, 2026). Milestones: 700/day by 2027-01-31, 1,200/day by 2027-02-28, 2,000/day by 2027-03-31.
Every daily run reports the last 7-day daily average against 2,000 in the tracker.

Levers, in priority order:
1. Lift page-2 pages to page 1 (Nike 18.7, MandM review 14.7, jackets 16.1, Gymshark 11.3, Texas Roadhouse 10.5): expand the content to match top-ranking pages, fix titles, add internal links from 3+ related posts.
2. Publish 3 new posts per week on proven-demand topics the site already wins: restaurant menus and family meals (Olive Garden, Chili's, Outback, LongHorn), retailer sale calendars (Nike, Next, Zara, UGG, North Face), "is X legit" reviews (Shein, Temu), luggage and carry-on size guides.
3. Seasonal pages 4-6 weeks ahead: Valentine's Day gifts and outfits (publish by Jan 5), Presidents Day sales (by Jan 20), spring fashion trends 2027 (by Feb 1), Easter and spring break travel (by Feb 15).
4. UK coupon stores (MandM, Dunelm, Paula's Choice) sit at positions 40-70: manual refresh in WP (Hawk Coupons is not editable via REST).
5. Every new post: quick answer box, FAQ, table, AI image section, 3+ internal links, Yoast title under 60 chars, IndexNow ping.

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
