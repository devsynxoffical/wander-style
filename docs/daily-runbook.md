# Daily SEO runbook: wanderandstyles.com

Run once a day. Each run: check data, do the next 2 to 3 backlog items, log, commit, report.

## 1. Check (every day)
1. Search Console via OpenSEO (`get_search_console_performance`, site `sc-domain:wanderandstyles.com`), last 7 days vs previous 7, by page and query. Save to `data/gsc/YYYY-MM-DD.json`.
2. Note: new queries with 20+ impressions, pages that dropped 3+ positions, pages at position 8 to 20 (striking distance), CTR under 1% with 200+ impressions.
3. Any striking-distance page or low-CTR page goes to the top of the backlog (title/description rewrite, answer box, FAQ from its real queries).

## 2. Work rules
- Snapshot a post's raw content to `data/snapshots/YYYY-MM-DD/` before editing it.
- Facts (prices, dates, specs, policies) come from the official source where reachable, otherwise give ranges and say "typically". Never claim hands-on testing.
- Titles max 60 characters, descriptions 120 to 160.
- Every new post: quick-answer box, question H2s, a table where useful, FAQs, 2+ internal links (to its coupon store and a related post), Yoast title and description, one H1.
- Check new or changed pages on mobile (390 px screenshot), fix layout problems.
- Log every change in `docs/tracker.md`, commit and push to `claude/inspiring-mccarthy-7ytspm`.
- Coupon store pages (`hawk_store`) cannot be edited through the API: add those tasks to the manual list in the report.

## 3. Backlog (top first; remove an item when done)
| # | Task | Target keyword (volume) | Type |
|---|---|---|---|
| 0a | Nike Black Friday post (743 imp, CTR 0.1%): turn into evergreen "Nike sale dates and discount codes" with answers to the "is the Nike X worth buying" queries | nike discount code (22.2k UK), nike sale | Update |
| 0b | MandM review: ranks 6 for "mandmdirect" (91 imp, 0 clicks). If CTR still 0 by 2027-01-01, test a new title | mandmdirect | Watch |
| 2 | Lululemon vs Alo comparison | lululemon vs alo (3.6k US) | New post |
| 3 | Is Huckberry legit? review + how to get a Huckberry promo code | huckberry promo code (5.4k US), is huckberry legit (390) | New post |
| 4 | MandM Direct returns explained | mandm direct returns (5.4k UK) | New post |
| 5 | Soft glam makeup step-by-step | soft glam makeup (9.9k US) | New post |
| 6 | Update existing /best-watches-for-men-under-200-a-buying-guide/ (pos 35): answer box, table, FAQs | best watches under 200 (1.6k US) | Update |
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
- Featured images for /dunelm-sale-dates/ and /nobl-luggage-review/.
- Earlier list: MetForm noindex, Facebook link, category H1, Elementor add-ons, Delay JS test, Hostinger CDN, GA4, Bing Webmaster Tools.
