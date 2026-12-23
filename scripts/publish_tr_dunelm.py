"""2026-12-23: Texas Roadhouse menu/Early Dine sections + new Dunelm sale dates post.
Dry run by default; --apply writes."""
import sys, json, re
from common import wp_session, ROOT

H = lambda t, l=3: f'<!-- wp:heading {{"level":{l}}} -->\n<h{l} class="wp-block-heading">{t}</h{l}>\n<!-- /wp:heading -->\n\n'
P = lambda t: f'<!-- wp:paragraph -->\n<p>{t}</p>\n<!-- /wp:paragraph -->\n\n'
def UL(items):
    li = "\n\n".join(f"<!-- wp:list-item -->\n<li>{i}</li>\n<!-- /wp:list-item -->" for i in items)
    return f'<!-- wp:list -->\n<ul class="wp-block-list">{li}</ul>\n<!-- /wp:list -->\n\n'
def TABLE(head, rows):
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<!-- wp:table -->\n<figure class="wp-block-table"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></figure>\n<!-- /wp:table -->\n\n'
def QA(q, a): return P(f"<strong>{q} </strong><br>{a}")
BOX = ('<!-- wp:html -->\n<div class="ws-quick-answer" style="border-left:4px solid #7b3fa0;background:#f7f3fa;padding:16px 20px;margin:20px 0;">'
       '<strong>Quick answer:</strong> {}</div>\n<!-- /wp:html -->\n\n')

TR_MENU = (H("Texas Roadhouse Menu With Prices")
 + P("If you are ordering individual meals instead of a family pack, these are typical price ranges for popular items on the Texas Roadhouse menu. Prices are set by each restaurant, so expect your local menu to differ.")
 + TABLE(["Menu item", "Typical price range"], [
     ["6 oz USDA Choice Sirloin", "$14.49 to $16.99"],
     ["Ft. Worth Ribeye (10 oz)", "$20.99 to $23.99"],
     ["Fall-Off-The-Bone Ribs (half slab)", "$18.99 to $20.49"],
     ["Fall-Off-The-Bone Ribs (full slab)", "$24.49 to $26.49"],
     ["Slow-Roasted Prime Rib (12 oz)", "$24.99 to $28.99"],
     ["Early Dine sirloin or chicken plates", "about $9.99 to $14.99"]])
 + P("Price ranges are based on published 2026 menu price trackers and are approximate. Check the Texas Roadhouse app or your local restaurant for exact prices before you order.")
 + H("Texas Roadhouse Early Dine: Times and Prices")
 + BOX.format("Early Dine is a dine-in discount on selected entrées, usually Monday to Thursday in the late afternoon (around 3pm to 6pm). Most Early Dine plates cost about $9.99 to $14.99. Hours and items vary by restaurant.")
 + UL(["<strong>When:</strong> usually Monday to Thursday, late afternoon. Some locations end seating earlier, so check your restaurant's hours.",
       "<strong>What:</strong> smaller portions of favourites such as sirloin, ribs and chicken, each with sides.",
       "<strong>Where:</strong> dine-in only at participating restaurants, not for to-go or family meal orders.",
       "<strong>Price:</strong> roughly $9.99 to $14.99 per plate, depending on the item and location."])
 + P("Early Dine is the cheapest way to eat a steak dinner at Texas Roadhouse if you can eat before the evening rush. For a group of four or more eating at home, a family meal usually works out cheaper per person."))

TR_FAQ = (QA("What time is Texas Roadhouse Early Dine?", "Early Dine usually runs Monday to Thursday in the late afternoon, roughly 3pm to 6pm. Times vary by restaurant, so check with your local location.")
 + QA("How much is a steak at Texas Roadhouse?", "A 6 oz sirloin typically costs about $14.49 to $16.99, and a 10 oz ribeye about $20.99 to $23.99, depending on the restaurant."))

def texas(s, b, apply):
    p = s.get(f"{b}/wp-json/wp/v2/posts/2176", params={"context": "edit"}).json()
    raw = p["content"]["raw"]
    if '<h3 class="wp-block-heading">Texas Roadhouse Menu With Prices</h3>' in raw:
        print("TR already updated"); return
    anchor = '<!-- wp:heading {"level":3} -->\n<h3 class="wp-block-heading">Dine-In Deals to Compare</h3>'
    fin = '<!-- wp:heading {"level":3} -->\n<h3 class="wp-block-heading">Final Thoughts</h3>'
    assert raw.count(anchor) == 1 and raw.count(fin) == 1
    new = raw.replace(anchor, TR_MENU + anchor).replace(fin, TR_FAQ + fin)
    new = new.replace("discounted dinners on weekday early evenings, typically in the $9.99 to $14.99 range",
                      'discounted dinners on weekday afternoons, typically $9.99 to $14.99 (see times and prices above)')
    print("TR +", len(new) - len(raw), "chars")
    if apply:
        r = s.post(f"{b}/wp-json/wp/v2/posts/2176", json={"content": new}, timeout=60); print("TR content", r.status_code)
        r = s.post(f"{b}/wp-json/wp-abilities/v1/abilities/yoast-seo/update-post-seo-data/run", json={"input": {"post_id": 2176,
              "seo_title": "Texas Roadhouse Family Meal & Menu Prices (Early Dine)",
              "meta_description": "Texas Roadhouse menu with prices, family meal packs from about $29.99, Early Dine times and deals, and how many people each family meal feeds."}}, timeout=60)
        print("TR yoast", r.status_code)

STORE = "https://wanderandstyles.com/coupon-store/dunelm/"
DUN_TITLE = "Dunelm Sale Dates 2027: When Is the Next Dunelm Sale?"
DUN = (BOX.format("Dunelm runs its biggest sales in January (starting on or just after Boxing Day), in summer (usually late June to August) and around Black Friday in November. Discounts reach up to 75% on sale and clearance lines. Between sales, you can still save with a Dunelm discount code or the 10% first-order sign-up offer.")
 + P(f"Dunelm is one of the UK's biggest homeware retailers, and its sales are some of the best times to buy bedding, curtains, furniture and kitchenware. This guide shows when each Dunelm sale usually happens, what gets reduced and how to save more on top. For live offers, see our <a href=\"{STORE}\">Dunelm discount codes</a> page.")
 + H("Dunelm Sale Calendar 2027", 2)
 + P("Dunelm does not publish its sale dates in advance. The dates below are based on when its sales started and ended in recent years, so treat them as a guide.")
 + TABLE(["Sale", "Usual timing", "Typical savings"], [
     ["January Sale", "Late December to mid/late January", "Up to 75% off"],
     ["Spring offers", "March to April", "Garden and home refresh deals"],
     ["Summer Sale", "Late June or July to end of August", "Up to 75% off"],
     ["Black Friday", "Early November to Cyber Monday (9 to 30 Nov in 2026)", "Sitewide deals"],
     ["Clearance", "All year", "Up to 75% off end-of-line items"]])
 + H("When Is the Next Dunelm Sale?", 2)
 + P("The next big Dunelm sale is the Winter Sale. In 2025 the Boxing Day sale ran from 26 December to 18 January, and in 2026 Dunelm started reductions before Christmas. Expect the January 2027 sale to run from late December into mid to late January. After that, the next major event is the Summer Sale, which in 2026 ran from late July to the end of August.")
 + H("What Is Usually Reduced in the Dunelm Sale?", 2)
 + UL(["<strong>Bedding:</strong> duvets, pillows, duvet covers and mattress toppers",
       "<strong>Curtains and blinds:</strong> ready-made curtains, blackout blinds and poles",
       "<strong>Furniture:</strong> sofas, beds, wardrobes and dining sets",
       "<strong>Kitchen and dining:</strong> cookware, dinner sets and small appliances",
       "<strong>Home decor:</strong> rugs, cushions, lighting, mirrors and wall art",
       "<strong>Seasonal stock:</strong> Christmas decorations in January, garden furniture in late summer"])
 + H("How to Save More at Dunelm", 2)
 + UL([f"<strong>Check for a discount code first:</strong> see our <a href=\"{STORE}\">Dunelm voucher codes</a> before you pay.",
       "<strong>Sign up for emails:</strong> new subscribers can get 10% off their first order, and sale start dates are often emailed first.",
       "<strong>Reach the free delivery threshold:</strong> delivery is free on orders over £60, so add a small item if you are close.",
       "<strong>Students:</strong> check whether the student discount applies to sale items.",
       "<strong>Shop clearance early:</strong> the best reductions sell out in the first days of each sale.",
       "<strong>Use click and collect:</strong> collecting in store avoids delivery costs on smaller orders."])
 + H("Is the Dunelm Sale Worth It?", 2)
 + P("Yes, if you are buying bigger items. Furniture, bedding and curtains see the deepest cuts, and the January and Summer sales are when prices are lowest. For everyday items, a discount code or the first-order offer often saves as much as waiting for a sale.")
 + H("FAQs", 2)
 + QA("When does the Dunelm January sale start?", "It usually starts on or just before Boxing Day and runs until mid to late January. Some reductions begin before Christmas.")
 + QA("When is the Dunelm summer sale?", "The Summer Sale usually starts between late June and late July and ends around the end of August.")
 + QA("Does Dunelm do Black Friday?", "Yes. In 2026 Dunelm's Black Friday deals ran from 9 November to Cyber Monday, 30 November.")
 + QA("How much can you save in the Dunelm sale?", "Sale and clearance items are often reduced by up to 75%.")
 + QA("Can you use a discount code in the Dunelm sale?", "Sometimes. Many codes exclude sale items, so check the terms on each code. Our <a href=\"" + STORE + "\">Dunelm discount codes</a> page lists current offers.")
 + P("<em>Sale dates are based on past Dunelm sales and may change. Always check Dunelm's website for confirmed dates and terms.</em>"))

def dunelm(s, b, apply):
    ex = s.get(f"{b}/wp-json/wp/v2/posts", params={"slug": "dunelm-sale-dates", "status": "any", "context": "edit"}).json()
    print("Dunelm post words:", len(re.sub("<[^>]+>", " ", DUN).split()))
    (ROOT / "content" / "dunelm-sale-dates.html").write_text(DUN)
    if not apply: return
    body = {"title": DUN_TITLE, "slug": "dunelm-sale-dates", "content": DUN, "status": "publish", "author": 2, "categories": [32],
            "excerpt": "When the January, Summer and Black Friday sales usually start."}
    url = f"{b}/wp-json/wp/v2/posts" + (f"/{ex[0]['id']}" if ex else "")
    r = s.post(url, json=body, timeout=60); d = r.json(); print("Dunelm post", r.status_code, d.get("id"), d.get("link"))
    r = s.post(f"{b}/wp-json/wp-abilities/v1/abilities/yoast-seo/update-post-seo-data/run", json={"input": {"post_id": d["id"],
          "seo_title": "Dunelm Sale Dates 2027: When Is the Next Dunelm Sale?",
          "meta_description": "When is the next Dunelm sale? Typical dates for the January, Summer and Black Friday sales, what is reduced (up to 75% off) and how to save more."
          }}, timeout=60)
    print("Dunelm yoast", r.status_code, r.text[:150])

if __name__ == "__main__":
    a = "--apply" in sys.argv
    s, b = wp_session()
    texas(s, b, a); dunelm(s, b, a)
