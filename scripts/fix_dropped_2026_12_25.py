"""2026-12-25 (user request): work on pages that dropped in GSC (4-13 Dec vs 15-24 Dec)
and pages ranking on page 1-2 with 0 clicks. Dry run by default; --apply writes.

Per post: quick-answer box for AEO, spun-intro rewrites, visible citation tokens
("pedestrian", "thestar" ...) turned into readable "(Source: ...)" links, broken link
removal, heading fixes, Yoast title/description where the old one did not match the
queries the page gets.
"""
import sys, re
from urllib.parse import urlparse
from common import wp_session
from publish_tr_dunelm import H, P, UL, TABLE, QA, BOX

# classic-editor equivalents
CBOX = lambda t: ('<div class="ws-quick-answer" style="border-left:4px solid #7b3fa0;background:#f7f3fa;'
                  f'padding:16px 20px;margin:20px 0;"><strong>Quick answer:</strong> {t}</div>\n')
def CTABLE(head, rows):
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<figure class="wp-block-table"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></figure>\n'

def ins_before(raw, anchor, new):
    assert raw.count(anchor) == 1, f"anchor not unique/missing: {anchor[:60]!r} ({raw.count(anchor)})"
    return raw.replace(anchor, new + anchor)

def rep(raw, old, new):
    assert raw.count(old) == 1, f"old not unique/missing: {old[:60]!r} ({raw.count(old)})"
    return raw.replace(old, new)

HB = lambda t: f'<!-- wp:heading {{"level":3}} -->\n<h3 class="wp-block-heading">{t}</h3>'

# ---------- citation clean-up -------------------------------------------------------
CITE = re.compile(r'\s*<a ([^>]*?)href="(https?://(?!(?:www\.)?wanderandstyles)[^"]+)"([^>]*)>(?:<span[^>]*>)?([a-z0-9]+)(?:</span>)?</a>')
def fix_citations(raw):
    out, n = [], 0
    pos = 0
    for m in CITE.finditer(raw):
        out.append(raw[pos:m.start()]); pos = m.end()
        host = urlparse(m.group(2)).netloc.removeprefix("www.")
        if host.endswith("pages.dev"):          # low-quality mirror sites: drop the link
            n += 1; continue
        out.append(f' (Source: <a href="{m.group(2)}" target="_blank" rel="noopener nofollow">{host}</a>)'); n += 1
    out.append(raw[pos:])
    new = "".join(out)
    new = re.sub(r'\)\s*\(Source: ', ', ', new)          # merge back-to-back sources
    new = re.sub(r'\s*<span dir="auto">yorkshireeveningpost</span>(?!</a>)', '', new)
    return new, n

# ---------- per-post edits ----------------------------------------------------------
def p214(r):  # celebrity trends (classic). pos 2-4, 0 clicks: answer the exact AI-style queries
    box = CBOX("The biggest celebrity fashion trends for 2026 are <strong>sequins, metallic fabrics and feather trims</strong> for evenings, "
               "plus <strong>quiet luxury, oversized tailoring and streetwear</strong> for every day. To make the statement trends look modern, "
               "wear one standout texture at a time and keep the rest of the outfit simple.")
    r = ins_before(r, '<h2 dir="ltr">Which Celebrity Trends Are Big in 2026?</h2>', box + "\n")
    sec = ('<h3 dir="ltr">How to Wear Sequins, Metallics and Feathers So They Look Modern</h3>\n'
           '<p dir="ltr">Party season is where these trends show up most. The difference between modern and dated is usually how much you wear at once.</p>\n'
           + CTABLE(["Trend", "Looks modern", "Looks dated"], [
               ["Sequins", "Tonal or matte sequins on one piece (slip dress, blazer, straight trousers) with simple shoes", "Head-to-toe multicolour sequins with heavy jewellery"],
               ["Metallics", "One metallic piece in silver, gold or gunmetal with black, white or camel basics", "Several metallic pieces in different tones at once"],
               ["Feathers", "Feather trim on a hem, cuff or neckline", "Full feather pieces mixed with other bold textures"]])
           + '<p dir="ltr"><strong>Trending party fabrics for 2026:</strong> sequins, metallic and lamé finishes and feather trims, alongside classic party fabrics such as satin and velvet. '
             'Pick one as the focus of the outfit and keep everything else matte and plain.</p>\n\n')
    return ins_before(r, '<h3 dir="ltr">Key Takeaways</h3>', sec)

def p1908(r):  # MandM review (blocks). Move coupons below the quick answer so the answer is the first thing users and Google see
    start = r.index('<!-- wp:paragraph -->\n<p>Want even more savings?')
    end = r.index('<!-- wp:paragraph -->\n<p></p>\n<!-- /wp:paragraph -->\n\n', start) + len('<!-- wp:paragraph -->\n<p></p>\n<!-- /wp:paragraph -->\n\n')
    coupons = r[start:end].replace('<!-- wp:paragraph -->\n<p></p>\n<!-- /wp:paragraph -->\n\n', '')
    r = r[:start] + r[end:]
    qa_end = r.index('<!-- /wp:html -->', r.index('ws-quick-answer')) + len('<!-- /wp:html -->\n\n')
    glance = (TABLE(["MandM Direct at a glance", ""], [
        ["What it is", "UK online discount retailer for fashion, footwear and sportswear"],
        ["Based in", "Leominster, Herefordshire, UK"],
        ["Discounts", "Brands at up to 75% off RRP"],
        ["Trustpilot", "4.5 out of 5 from over 115,000 reviews (at time of writing)"],
        ["Watch out for", "Return postage costs and sizing that varies by brand"]]))
    return r[:qa_end] + glance + coupons + r[qa_end:]

def p380(r):  # Transparent Labs vs AG1 (classic)
    box = CBOX("<strong>AG1</strong> is the better pick if you want an all-in-one daily drink with vitamins, minerals, probiotics and enzymes in one scoop. "
               "<strong>Transparent Labs Greens</strong> is the better pick if you want a simpler, fully disclosed formula focused on fibre-based gut health "
               "at a lower monthly cost (roughly $30 to $60 a month versus about $80 to $100 for AG1).")
    r = ins_before(r, '<h2><b>What Is AG1?</b></h2>', box)
    r = rep(r, 'In 2026 both AG1 and Transparent Labs are greens powders but they have different purposes.AG1 and Transparent Labs serve goals. They are both options if you are looking for greens powders.',
            'AG1 and Transparent Labs are both good greens powders, but they are built for different goals.')
    r = re.sub(r'<strong>Looking to save money on AG1\?.*?</strong>\n\n', '', r, flags=re.S)  # link pointed to a 404
    faq = ('<h2>FAQs: Transparent Labs Greens vs AG1</h2>\n'
           '<p><strong>Is Transparent Labs Greens better than AG1?</strong><br>It depends on your goal. Transparent Labs is better for a clean, transparent label and value. AG1 is better if you want one product to replace a multivitamin, probiotic and greens powder.</p>\n'
           '<p><strong>Which is cheaper, AG1 or Transparent Labs?</strong><br>Transparent Labs is usually cheaper, at roughly $30 to $60 a month depending on deals, compared with about $80 to $100 a month for AG1.</p>\n'
           '<p><strong>Which is better for gut health?</strong><br>Transparent Labs focuses on prebiotic fibre for long-term gut health. AG1 combines probiotics, prebiotics and digestive enzymes for broader digestive support.</p>\n'
           '<p><strong>Is AG1 third-party tested?</strong><br>Yes. AG1 is NSF Certified for Sport, which is why it is popular with athletes.</p>\n')
    return ins_before(r, '<h2><b>Final Verdict</b></h2>', faq)

def p434(r):  # Summit Racing (blocks). pos ~5, 0 clicks
    box = BOX.format("Summit Racing is a legitimate and well-known performance auto parts retailer with a very large catalog and good brand choice. "
                     "Recent reviews are more mixed on customer service and order problems, so check stock, fitment and the return terms on the product page before you pay.")
    return ins_before(r, HB("Quick Verdict"), box)

def p381(r):  # P.E Nation vs Athleta (classic). AI-style queries about Athleta jackets/flannel price vs other brands
    box = CBOX("Athleta is the better all-round choice for comfort, performance and value, with frequent sales. "
               "P.E Nation is the better choice for bold, fashion-led athleisure, but it usually costs more for similar pieces.")
    r = ins_before(r, '<h2><strong>Brand Overview</strong></h2>', box)
    sec = ('<h2><strong>How Do Athleta Jackets and Flannels Compare on Price?</strong></h2>\n'
           '<p>Athleta jackets and flannel shirts sit in the premium activewear price range, similar to other performance-led brands and usually below fashion-led labels such as P.E Nation. '
           'What you pay for is technical fabric (stretch, water resistance on some jackets, soft brushed flannel) and inclusive sizing. To get the best value:</p>\n'
           '<ul>\n<li>Compare the fabric details and care label, not just the price, when you look at other brands.</li>\n'
           '<li>Check Athleta\'s sale section, because the brand runs frequent promotions.</li>\n'
           '<li>Buy seasonal pieces such as jackets and flannels at the end of the season, when they are most often reduced.</li>\n</ul>\n')
    return ins_before(r, '<h2><strong>Frequently Asked Questions</strong></h2>', sec)

def p384(r):  # Gymshark vs Lululemon (classic)
    box = CBOX("<strong>Gymshark</strong> is the better value pick for gym training and lifting, with most pieces costing about half the price of Lululemon. "
               "<strong>Lululemon</strong> wins on fabric quality, comfort and durability, and is better for yoga, running and everyday wear.")
    r = ins_before(r, '<h2 dir="ltr">What Is Gymshark?</h2>', box)
    sec = ('<h3 dir="ltr">Gymshark vs Lululemon for Men: Matching Sets and Sweatpants</h3>\n'
           '<p dir="ltr"><strong>Matching sets:</strong> Gymshark sets (tees, shorts and joggers from the same collection) are the cheaper way to get a coordinated gym look. '
           'Lululemon\'s men\'s pieces, such as the Metal Vent Tech shirts and Pace Breaker shorts, cost more but are made to be worn outside the gym too.</p>\n'
           '<p dir="ltr"><strong>Sweatpants and joggers:</strong> choose Gymshark for training and a fitted look on a budget. Choose Lululemon, for example the ABC pants, if you want one pair for travel, work and the weekend.</p>\n')
    r = ins_before(r, '<h2 dir="ltr">FAQ: Gymshark vs Lululemon</h2>', sec)
    r = r.replace('🏆 ', '').replace('🏆', '').replace('👉 ', '').replace('👉', '')
    return r

def p326(r):  # watches under $200 (blocks). Dropped pos 15.8 -> 35.4
    box = BOX.format("For most men the best all-round watch under $200 is the <strong>Citizen Eco-Drive Chandler</strong> (solar, no battery changes) or the "
                     "<strong>Casio G-Shock DW5600</strong> for toughness. For a dress watch pick the <strong>Orient Bambino</strong>, and for an automatic, the <strong>Seiko 5 Sports</strong>. "
                     "Prices change often, and some models, such as the Seiko 5 Sports, can sell above $200 at full price, so wait for a sale.")
    r = ins_before(r, HB("Quick Picks"), box)
    faq = (H("FAQs: Watches Under $200")
           + QA("What is the best watch under $200?", "There is no single best watch. The Citizen Eco-Drive Chandler is the easiest to own, the G-Shock DW5600 is the toughest, and the Orient Bambino is the best dress watch in this range.")
           + QA("Is an automatic or quartz watch better under $200?", "Quartz is more accurate and needs less care. An automatic, such as the Seiko 5 Sports or Orient Bambino, is the choice if you want a mechanical movement and do not mind small daily time differences.")
           + QA("What are the best-reviewed men's watches under $200?", "The Casio G-Shock DW5600, Casio Duro, Timex Waterbury, Orient Bambino and Citizen Eco-Drive models are among the most often recommended affordable watches.")
           + QA("How much water resistance do I need?", "50m is fine for hand washing and rain. Choose 100m or more if you want to swim with the watch."))
    return ins_before(r, HB("Final Thoughts"), faq)

def p379(r):  # 15 makeup hacks (classic). "15 simple makeup tips" pos 6. Spun intro rewritten
    old = r[:r.index('<h2><b>1. Always Start With Moisturized Skin</b></h2>')]
    new = ('<span style="font-weight: 400;">Makeup can feel overwhelming when you are starting out. There are a lot of products, tools and techniques, and it is hard to know what actually makes a difference. '
           'The good news is that a few simple habits do most of the work. These 15 beginner makeup tips will help you get a smoother, longer-lasting look and avoid the most common mistakes.</span>\n'
           + CBOX("The most useful makeup tips for beginners are: moisturise first, use a little primer, match foundation on your jawline, apply it with a damp sponge, "
                  "set only where you get shiny, fill brows with light strokes, blend eyeshadow well and finish with setting spray. Using less product usually looks better."))
    r = r.replace(old, new, 1)
    return r

def p378(r):  # soft glam (classic). Spun intro rewritten, FAQ heading level fixed
    i = r.index('<h2><b>Step 1: Prep Your Skin</b></h2>')
    new = ('<span style="font-weight: 400;">Soft glam is one of the most popular makeup looks because it looks polished without looking heavy. '
           'It focuses on smooth skin, softly blended neutral eyeshadow, defined lashes, natural brows and a nude or rosy lip. You can wear it to work, a wedding or a night out. '
           'This step-by-step soft glam makeup tutorial shows you how to create the look at home.</span>\n'
           + CBOX("Soft glam makeup is a polished but natural look: even, glowing skin, warm neutral eyeshadow blended softly into the crease, "
                  "lifted lashes, groomed brows and a nude, pink or rosy lip. To create it, prep your skin, use a light foundation, add soft contour and blush, "
                  "blend matte browns on the lids with a touch of shimmer, then set everything.")
           + '<h2><b>What Is Soft Glam Makeup?</b></h2>\n'
           '<span style="font-weight: 400;">Soft glam sits between natural makeup and full glam. Skin looks smooth but still like skin, eyeshadow stays in soft browns, taupes and champagne shades, '
           'and the face is gently sculpted with bronzer and blush instead of heavy contour. The aim is to look put together and a little elevated, while still looking like yourself.</span>\n'
           '<span style="font-weight: 400;"><strong>Soft glam vs full glam:</strong> full glam uses fuller coverage, stronger contour, bold eyeshadow or a cut crease, false lashes and a statement lip. '
           'Soft glam keeps every step lighter and more blended.</span>\n')
    r = new + r[i:]
    r = r.replace('<h2><b>What is the difference between soft glam and full glam makeu', '<h3><b>What is the difference between soft glam and full glam makeu', 1)
    r = re.sub(r'(<h3><b>What is the difference between soft glam and full glam makeu[^<]*</b>)</h2>', r'\1</h3>', r, count=1)
    return r

def p2181(r):  # Hostelworld (blocks) 133 imp pos 16.5
    box = BOX.format("Yes, Hostelworld is a legitimate and safe site for booking hostels. It has run since 1999. You usually pay a deposit of about 10% to 15% when you book "
                     "and the rest at the hostel. Watch for the non-refundable booking fee and pick a flexible option if your plans might change.")
    return ins_before(r, HB("Quick Verdict"), box)

def p2187(r):  # Peet's menu (blocks) 103 imp pos 10.3
    box = BOX.format("The best drinks to order at Peet's are the Baridi cold brew and the Black Tie for iced coffee fans, an oat latte or mocha if you like it sweeter, "
                     "and a simple drip coffee if you want to taste Peet's dark roast. Expect about $3 to $5 for brewed coffee and $5 to $7 for lattes and mochas, depending on location.")
    return ins_before(r, HB("A Quick Look at Peet's Coffee"), box)

def p422(r):  # winter trends (blocks)
    box = BOX.format("The winter fashion trends for 2026 that celebrities wear most are oversized wool coats, faux fur, monochrome outfits, leather jackets, "
                     "chunky knits and quiet luxury basics. The easiest way to copy them is one great coat in camel, charcoal or cream plus a chunky knit.")
    return ins_before(r, HB("1. Oversized Wool Coats Take Center Stage"), box)

def p392(r):  # loveholidays (classic)
    box = CBOX("Yes, Loveholidays is a legitimate UK online travel agency. It has a Trustpilot score of 4.5 out of 5 from more than 266,000 reviews, "
               "and its package holidays are described as ATOL protected. Check the ATOL certificate on your own booking and read the price promise terms before you rely on them.")
    return ins_before(r, '<h2 dir="ltr">Loveholidays Trustpilot Rating</h2>', box + "\n")

EDITS = {214: p214, 1908: p1908, 380: p380, 434: p434, 381: p381, 384: p384, 326: p326,
         379: p379, 378: p378, 2181: p2181, 2187: p2187, 422: p422, 392: p392, 2087: None, 395: None}

YOAST = {
    1908: ("Is MandM Direct Legit? MandMDirect Review, Pros & Cons", None),
    326: ("Best Watches Under $200 for Men: 6 Picks Worth Buying",
          "The best watches for men under $200, from the Casio G-Shock and Citizen Eco-Drive to the Orient Bambino, plus automatic vs quartz and what to check."),
    378: ("Soft Glam Makeup Tutorial: Easy Step-by-Step Guide",
          "How to do soft glam makeup step by step: glowing skin, soft neutral eyes, defined lashes and a nude lip. Plus soft glam vs full glam and mistakes to avoid."),
    380: (None, "Transparent Labs Greens vs AG1 compared: ingredients, gut health, testing and price per month. See which greens powder suits your goals and budget."),
}

def main(apply):
    s, b = wp_session()
    for pid, fn in EDITS.items():
        raw = s.get(f"{b}/wp-json/wp/v2/posts/{pid}", params={"context": "edit"}).json()["content"]["raw"]
        if "ws-quick-answer" in raw and fn and pid != 1908:
            print(pid, "already has quick answer, skipped"); continue
        if pid == 1908 and "MandM Direct at a glance" in raw:
            print(pid, "already done"); continue
        new = fn(raw) if fn else raw
        new, n = fix_citations(new)
        print(pid, f"{len(raw)} -> {len(new)} chars, citations fixed: {n}")
        if apply and new != raw:
            r = s.post(f"{b}/wp-json/wp/v2/posts/{pid}", json={"content": new}, timeout=60)
            print("   content", r.status_code)
    for pid, (t, d) in YOAST.items():
        inp = {"post_id": pid}
        if t: inp["seo_title"] = t; assert len(t) <= 60, t
        if d: inp["meta_description"] = d; assert 120 <= len(d) <= 160, (len(d), d)
        if apply:
            r = s.post(f"{b}/wp-json/wp-abilities/v1/abilities/yoast-seo/update-post-seo-data/run", json={"input": inp}, timeout=60)
            print("yoast", pid, r.status_code)

if __name__ == "__main__":
    main("--apply" in sys.argv)
