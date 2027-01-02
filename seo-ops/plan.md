# SEO recovery plan: wanderandstyles.com (Day 0, 2 January 2027)

Status: waiting for owner approval. Sources: full crawl of 100 URLs (seo-ops/audit/crawl.json, findings.json),
GSC via OpenSEO (3 months query x page, 28 days pages, in seo-ops/data/), Lighthouse mobile on 6 URLs,
keyword volumes from the 23 Dec 2026 research (data/keyword_map.csv). Nothing in this plan has been done on the live site yet.

## 1. Where the site stands

- 28 days (3 to 30 Dec): 96 clicks, 9,664 impressions, CTR 0.99%, average position 19.9 (owner figures, matches API).
- Impressions by page type (28 days): blog 5,764, reviews 1,336, comparisons 1,245, coupon stores 1,040, categories 379.
- Half of all impressions come from 5 URLs: Nike Black Friday (1,898), Texas Roadhouse (814), NOBL vs Samsonite (592),
  MandM review (580), MandM coupon store (557).
- Biggest CTR leaks: Nike page 1,898 impressions for 2 clicks (position 20.9, seasonal intent now gone);
  celebrity trends 440 impressions at position 3.3 for 4 clicks; Hostelworld review 519 impressions, 0 clicks.
- 97 of 100 crawled URLs are indexable. No tag archives exist (/tag/ returns 404), so the tag noindex rule has nothing to apply to.

## 2. Technical findings

| # | Finding | Evidence | Fix | Needs approval? |
|---|---|---|---|---|
| T1 | MetForm form URL in the sitemap (/metform-form/contactpageform/, no H1, no canonical, no description) | metform-form-sitemap.xml | Yoast: set MetForm forms to "not in search results" | Yes (sitemap generator setting) |
| T2 | 3 internal links to a 404 page /stores/huckberry-promo-codes/ on /top-huckberry-deals-on-mens-clothing-outdoor-gear/, one with anchor "Click Here" | crawl | Option A: owner creates a Huckberry coupon store with verified codes and links are pointed there. Option B: I remove the 2 sentences and the button. "huckberry coupons" had 78 impressions in 3 months at position 60, so A has value. | Yes (owner choice) |
| T3 | 7 coupon category pages have zero internal links from any page | crawl | Add a "Browse by category" list on /vouchers/ | No (content edit), will do in the daily loop |
| T4 | Category archives are thin: /category/fashion/, /travel/, /hotels/, /lifestyle/ share 78 to 82% text and have 99 to 155 unique words | shingle check | Write a 150 to 250 word intro per category (7.4) | No |
| T5 | Coupon store pages share 41 to 46% template text (Burberry, Dunelm, MandM) | shingle check | Unique intro and a verified codes table per store, only with codes the owner verifies | Owner input needed (codes) |
| T6 | Airline personal item pages share 59 to 62% text, 366 to 417 unique words each | shingle check | Add unique airline facts (from owner or official policy pages) and cut repeated boilerplate; not doorway pages but close to thin | No, but facts must come from owner or official sources |
| T7 | Mobile speed: home 77 (LCP 4.6 s), Dunelm sale dates 68 (LCP 9.1 s); other money pages 85 to 93 | Lighthouse mobile | Home: featured image served at 1600 px to a 388 px slot (about 2.9 MB waste), set a smaller image size in the Elementor posts widget. All pages: about 320 KB unused JS and 450 to 600 ms render blocking, needs WP Rocket delay JS and remove unused CSS | Yes (theme/plugin settings) |
| T8 | No FAQPage schema anywhere; Article, BreadcrumbList, Organization, Person present on posts | schema inventory | Add FAQPage with visible FAQs in the striking-distance step | No |
| T9 | Coupon store and coupon category template has an image with empty src and no alt | crawl | Template fix in Hawk Coupons | Yes (theme) |
| T10 | Author avatar thumbnails in the author box are JPEG (150 px) | crawl | Minor; convert 2 avatars to WebP | No, low priority |
| T11 | llms.txt is Yoast auto-generated and lists only 5 items per section, not the money pages | /llms.txt | Either keep Yoast and accept it, or replace with a curated file (needs Yoast setting off plus a file upload) | Yes |
| T12 | Titles over 60 characters: 0. Descriptions over 160: 0. Missing H1: 0 (except the MetForm URL). Canonicals all self-referencing. robots.txt allows all crawlers including AI bots; sitemap valid. | crawl | None | n/a |

## 3. Cannibalisation

| Query group | Pages competing | Decision |
|---|---|---|
| mandm direct discount code / promo code | /coupon-store/mandmdirect/ (main) and /mandm-direct-cyber-steals/ | Prompt 7.2 asks cyber-steals to point to the coupon store. Recommended: 301 /mandm-direct-cyber-steals/ to /coupon-store/mandmdirect/ (22 impressions, 2 clicks in 28 days, seasonal page). Alternative: keep it and add a prominent link plus canonical to the store. **Needs approval (redirect).** |
| is mandm direct legit / mandm review | review only | Fine. Review page owns "legit/review", store owns "discount code". |
| nobl luggage reviews | /nobl-luggage-review/ and NOBL vs Samsonite | Low volume; different intent. Keep, cross-link. |
| Nike model questions | Nike page only (category page picks a few) | Fine. |

## 4. Proposed clusters (7.1)

**Cluster 1: Travel and luggage** (main money: NOBL, luggage sizes, booking sites)
- Hub: /category/travel/ (new intro) plus /personal-item-size-by-airline/ as the luggage sub-hub.
- Pages: NOBL vs Samsonite, NOBL review, /coupon-store/nobl-travel/, 5 airline personal item pages, Hostelworld review,
  Hotels.com vs Booking.com, On the Beach deals, Loveholidays review, earplugs guide, backpack guide,
  UK ETA, EU Entry/Exit System, International Driving Permit, UK passport fees.
- Off-cluster but adjacent: UK bank holidays 2027 and UK holiday entitlement. Keep, link into travel, publish no more of this type.

**Cluster 2: UK shopping deals and brand reviews**
- Hub: /vouchers/ (add category list, T3) plus /category/shopping/.
- Pages: MandM coupon store, MandM review, Dunelm coupon store, Dunelm sale dates, Burberry, Paula's Choice, I Love Wallpaper,
  Texas Roadhouse UK store, Summit Racing review, Nike sale page, Huckberry deals and Huckberry x MeatEater, watches under 200, gadget buying guides.

**Cluster 3: Fashion and activewear**
- Hub: /category/fashion/ (new intro) plus /category/comparisons/.
- Pages: Gymshark vs Lululemon, Hoka vs Brooks, P.E Nation vs Athleta, classic jackets, men's essentials, capsule wardrobe,
  celebrity trends, winter outfits, red carpet, best dressed, street style, Transparent Labs vs AG1 (fitness, weak fit).

**Food menus and beauty: keep, publish no more**
- Texas Roadhouse family meals (814 impressions), Peet's menu (391), Panda Express (198), soft glam (262), makeup pages, recipes, Valentine's and Chewy gift guides.
- Question for owner: move these to another site later, or keep them here? Until you answer, I only maintain them.

## 5. Site-specific fixes (7.2) and when they can run

| Task | URL | Earliest date (7-day rule) | Blocker |
|---|---|---|---|
| Nike page becomes evergreen "Nike sale dates 2027", same URL | /nike-black-friday-sale/ | 2027-01-04 | Nike site not readable here; dates will come from the page's own past data plus [[TODO: owner input]] where missing |
| Dunelm January 2027 update and FAQ schema | /dunelm-sale-dates/ | 2027-01-09 | Title done 2 Jan; content update after the lock |
| MandM verified codes table | /coupon-store/mandmdirect/ | now | Owner must supply verified codes; Hawk store content is not editable via REST, so owner or FTP/admin edit |
| MandM cyber-steals to coupon store | /mandm-direct-cyber-steals/ | now | Approval for redirect |
| 15 makeup hacks: title for "15 simple makeup tips" (position 6.1, 64 impressions, 0 clicks) | /15-makeup-hacks-every-beginner-should-know/ | now | None |
| Celebrity trends: stronger title (position 3.3, 440 impressions, CTR 0.9%) | /top-celebrity-fashion-trends-of-2026-sequins-metallics-feathers/ | now | None |
| Texas Roadhouse menu and price table with date checked, FAQ | /texas-roadhouse-family-meals/ | 2027-01-09 | texasroadhouse.com not readable here; prices need owner check or a date-stamped source |

## 6. Merge, noindex, 410, redirect

- Merge: none proposed.
- Noindex: none beyond T1 (MetForm).
- 410: none. No page is worthless enough to remove; weak pages get improved first.
- Redirect: /mandm-direct-cyber-steals/ to /coupon-store/mandmdirect/ (approval).
- URL changes: none. 2026 URLs stay (7.3).

## 7. Missing pages (1 per day, only from an approved list)

Only topics where I can cite a source readable from here (GOV.UK) or owner data. Proposed order:
1. UK hand luggage liquid rules at airports (Cluster 1, GOV.UK hand luggage restrictions)
2. GHIC vs EHIC: health cover in Europe (Cluster 1, GOV.UK/NHS)
3. UK duty free allowances when returning from abroad (Cluster 1, GOV.UK)
4. Online shopping refunds and the 14-day cooling-off period in the UK (Cluster 2, GOV.UK consumer rights)
5. Travelling to Europe: passport validity rules (Cluster 1, GOV.UK foreign travel advice)
6. Gymshark sale dates (Cluster 3) [[TODO: owner input: past sale dates; gymshark.com is not readable here]]
7. NOBL carry-on vs Samsonite carry-on sizes table (Cluster 1) [[TODO: owner input: product dimensions]]

## 8. Keyword map

seo-ops/keywords.csv: 55 researched keywords with volume/KD/intent (23 Dec data) plus 58 GSC queries with 20+ impressions in 3 months.
Fresh volumes and the competitor check (top 5 for 10 buyer keywords) are blocked: both OpenSEO accounts and Semrush have no credits left.
The 10 buyer keywords queued for that check: mandmdirect discount code, dunelm discount code, nobl luggage, nobl vs samsonite,
paulas choice discount code, burberry discount code, huckberry promo code, nike discount code, hostelworld review, gymshark vs lululemon.

## 9. What I need from the owner

1. Approve or reject: T1 MetForm sitemap setting, T7 WP Rocket/Elementor settings, T9 template fix, T11 llms.txt, the MandM cyber-steals redirect.
2. T2 Huckberry: create a Huckberry coupon store (A) or remove the links (B)?
3. Approve the clusters and the new page list in section 7 (or edit it).
4. Food and beauty pages: keep here or move later?
5. Search Console exports into seo-ops/data/ (Queries, Pages, Countries, Devices, 3 months) and the Page indexing lists
   (Not indexed reasons with URLs). The API gives me queries and pages, but not Page indexing or Countries/Devices via this tool.
6. Verified coupon codes for MandM, Dunelm, Paula's Choice (with the date you checked them).
7. Credits for keyword volumes and SERP checks, or accept that the competitor check waits.
