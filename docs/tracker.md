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
