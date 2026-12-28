# Change log

| Date | Area | Change | URLs | Expected effect |
|---|---|---|---|---|
| 2026-12-23 | Setup | Workspace, pipeline, scripts created; OpenSEO project created | - | - |
| 2026-12-23 | Audit | First crawl audit (84 URLs), findings in reports/initial-audit-2026-12-23.md | all | Baseline |
| 2026-12-23 | GSC | Search Console bound to OpenSEO project; baseline saved | - | Data source |
| 2026-12-23 | Snapshot | Full restorable snapshot before changes | data/snapshots/2026-12-23/ | Rollback |
| 2026-12-23 | On-page | 68 SEO titles/descriptions via Yoast (39 posts, 10 pages, 9 stores, 10 categories) | data/seo_meta_changes_2026-12-23.csv | CTR up, no truncation |
| 2026-12-23 | On-page | 7 coupon category titles/descriptions | data/seo_meta_changes_coupon_categories.csv | Index coupon hubs |
| 2026-12-23 | On-page | Duplicate H1 removed from 23 posts | scripts/fix_duplicate_h1.py | One H1 per page |
| 2026-12-23 | Images | Alt text on 33 media items | scripts/fix_alt_text.py | Image search, accessibility |
| 2026-12-23 | Content | Placeholders removed, citations fixed, spacing fixed, 5 quick-answer boxes | scripts/content_fixes.py | Quality, AEO |
| 2026-12-23 | Categories | Intro descriptions on 11 categories | data/category_descriptions_2026-12-23.json | Thin archive fix |
| 2026-12-23 | Schema | Organization: name, logo, Instagram | Yoast site representation | Entity clarity |
| 2026-12-23 | GEO | llms.txt regenerated | /llms.txt | AI summary accuracy |
| 2026-12-23 | Index | /store.uk.co/ (empty, 404) set to draft | page 1421 | Clean sitemap |
| 2026-12-23 | Content | Texas Roadhouse post: menu-with-prices table, Early Dine section with quick answer, 2 FAQs; new SEO title | post 2176, scripts/publish_tr_dunelm.py | Target "texas roadhouse menu with prices" (90.5k US), "early dine" (27.1k) |
| 2026-12-23 | Content | New post: Dunelm Sale Dates 2027 (676 words, calendar table, FAQs, 3 links to Dunelm store) | post 2248, content/dunelm-sale-dates.html | Target "dunelm sale" (60.5k UK) |
| 2026-12-24 | Content | Panda Express post: in-store vs delivery price table, Family Meal section with quick answer, FAQ, new SEO title | post 2184, scripts/update_panda.py | "panda express menu with prices" (27.1k), "family meal" (18.1k) |
| 2026-12-24 | Content | New post: NOBL Luggage Review (850 words, specs from nobltravel.com, pricing, warranty, FAQs) | post 2253, content/nobl-luggage-review.html | "nobl luggage" (110k US), "nobl travel" (9.9k) |
| 2026-12-24 | Content | NOBL vs Samsonite: accurate NOBL warranty/returns line + link to review | post 359 | Accuracy, internal links |
| 2026-12-24 | Process | Daily runbook and backlog | docs/daily-runbook.md | Daily execution |
| 2026-12-25 | GSC | Daily pull: last 7 days 11 clicks / 2,309 imp (CTR 0.48%) vs prev 7: 23 / 1,944 (1.18%) | data/gsc/2026-12-25.json | Monitoring |
| 2026-12-25 | Content | Jackets post: casual-jackets answer box, occasion table, 4 FAQs, title "Best Casual Jackets for Men: 7 Classic Styles" | post 332, scripts/daily_2026_12_25.py | "best men's casual jackets" pos 10.9 |
| 2026-12-25 | Content | Hoka vs Brooks: heading hierarchy fixed, emoji lists to real lists, "standing all day" section with answer box, model price table, softened durability claim, new title | post 382 | "hoka vs brooks" (6.6k US) |
| 2026-12-25 | Content | Nike post reframed year-round: new title/H1 "Nike Sales and Discount Codes: Black Friday and Year-Round Deals", sale calendar, member/student/military offers, "worth buying on sale" table for AF1, Dunk, Jordan, Air Max, A'One/A'Two, ACG, 5 FAQs. URL unchanged | post 2105, scripts/update_nike.py | 743 imp/7d at 0.1% CTR; "nike discount code" (22.2k UK) |
| 2026-12-25 | Recovery | Dropped and page-2 pages: quick-answer boxes on 13 posts (celebrity trends, MandM review, Transparent Labs vs AG1, Summit Racing, P.E Nation vs Athleta, Gymshark vs Lululemon, watches under $200, makeup hacks, soft glam, Hostelworld, Peet's, winter trends, Loveholidays); MandM answer moved above coupons + at-a-glance table; spun intros rewritten (makeup hacks, soft glam); new sections (party trends table, Gymshark men's sets, Athleta pricing, AG1 FAQs, watch FAQs); broken AG1 link removed; 59 raw citation words ("pedestrian", "thestar", "hotels" ...) turned into "(Source: ...)" links across 5 posts, pages.dev links dropped; 4 Yoast titles/descriptions | scripts/fix_dropped_2026_12_25.py, snapshots in data/snapshots/2026-12-25 | GSC 4-13 Dec vs 15-24 Dec; recheck 2027-01-08 |
| 2026-12-25 | Image sections (AI, Porter Metrics) | 16 of 94 planned images live: featured + 2 in-content on NOBL (2253) and Dunelm (2248), 2 in-content on 2190, 2187, 2184, 2181 and 2176. Rest queued in the daily runbook (15/day). | Mobile check OK on NOBL |
| 2026-12-26 | Daily run | 7-day avg 346 impressions/day (Dec 17-23) vs 245 prior week; target 2,000/day by 2027-01-16. Texas Roadhouse Yoast title/description rewritten for CTR (pos 9.7, 142 imp, 0 clicks). Internal links into jackets guide from 323, 320, 422 and into Texas Roadhouse from Panda Express. New post: /valentines-day-gift-ideas/ (2308) with featured + 1 AI image. Runbook switched to 3-week sprint (3 posts/day). | Mobile check below |
| 2026-12-27 | Daily run (sprint day 2) | Impressions 536/day on Dec 25 and 26 (record; 7-day avg 354). New Dunelm sale dates post: 379 impressions in 3 days at position 8.1. Published 3 airline guides from official airline pages: /american-airlines-personal-item-size/ (2314), /delta-personal-item-size/ (2315), /jetblue-personal-item-size/ (2316); linked from NOBL review and NOBL vs Samsonite. Hostelworld Yoast title rewritten for "is hostelworld legit/reliable". Airline images queued (Porter timed out). | Pending images |
| 2026-12-28 | Daily run (sprint day 3) | 7-day impressions 3,031 (433/day) vs 2,104 (301/day), +44%; record day Dec 26 at 652. Published /frontier-personal-item-size/ (2319, facts from Frontier bag options page) and hub /personal-item-size-by-airline/ (2320); all airline guides now cross-link to the hub. CTR titles: NOBL vs Samsonite (359), Summit Racing (434). Hub linked from Hostelworld review. Featured image on 2314; other airline images in progress. | Images pending |
