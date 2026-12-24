"""2026-12-24: NOBL luggage review post + accurate warranty line in NOBL vs Samsonite (359).
Facts from nobltravel.com product page and product JSON, read 2026-12-24."""
import sys, re
from common import wp_session, ROOT
from publish_tr_dunelm import H, P, UL, TABLE, QA, BOX

STORE = "https://wanderandstyles.com/coupon-store/nobl-travel/"
VS = "https://wanderandstyles.com/nobl-travel-vs-samsonite-durability-features-price-compared/"
SRC = '<a href="https://nobltravel.com/products/carry-on-all-in-one" rel="noopener nofollow" target="_blank">NOBL product page</a>'
TITLE = "NOBL Luggage Review: Is the All-in-One Carry-On Worth It?"
BODY = (BOX.format("NOBL luggage is a good value tech-friendly carry-on if you pay the sale price (about $249 to $299 for the All-in-One). You get a polycarbonate shell, 360&deg; spinner wheels, a USB-C port, a laptop pocket and a lifetime limited warranty. It is heavier than many rivals at 10.9 lbs, and the very high &ldquo;compare at&rdquo; prices should be ignored.")
 + P(f"NOBL Travel sells feature-packed hard-shell suitcases directly online, and its All-in-One Carry-On is the bag most people search for. In this review we look at NOBL's published specs, prices, warranty terms and what buyers say, so you can decide if it is the right suitcase for you. Specs and prices below were checked on the {SRC} on 24 December 2026.")
 + H("NOBL All-in-One Carry-On: Key Specs", 2)
 + TABLE(["Spec", "NOBL All-in-One Carry-On"], [
     ["Price (sale)", "$279 in most colours, $299 in Jet Black"],
     ["Exterior size", '21.0" &times; 15.6" &times; 9.5" (without wheels)'],
     ["Interior size", '19.9" &times; 14.0" &times; 7.7"'],
     ["Weight", "10.9 lbs"],
     ["Capacity", "38 litres (NOBL says 5 to 7 day trips)"],
     ["Shell and frame", "Polycarbonate shell, aluminium frame"],
     ["Wheels", "360&deg; spinner wheels"],
     ["Lock", "TSA-approved (Travel Sentry) combination lock, zipperless"],
     ["Tech and extras", 'USB and USB-C charging port, front laptop pocket (up to 16"), cup and phone holder, passport sleeve, water-resistant toiletry pocket'],
     ["Warranty", "Lifetime limited warranty against manufacturing defects"],
     ["Returns", "100 days on unused items"]])
 + H("NOBL Luggage Prices", 2)
 + P("NOBL lists most products with a &ldquo;compare at&rdquo; price about three times higher than the selling price (for example $846 next to $279). Because the bags are almost always sold at the lower price, judge NOBL on the selling price, not the discount.")
 + TABLE(["NOBL bag", "Typical selling price"], [
     ["Carry-On: All-in-One (19&quot; / Mini)", "$249"],
     ["Carry-On: All-in-One (Expandable)", "$259"],
     ["Carry-On: All-in-One", "$279 to $299"],
     ["Carry-On: All-in-One Classic / Wide Handle", "$289"],
     ["Gloss Carry-On: All-in-One", "$319"],
     ["Check-In: All-in-One (Expandable)", "$335"],
     ["Carry-On + Check-In set", "$565"]])
 + P(f"Prices change often, especially around holidays. Check our <a href=\"{STORE}\">NOBL Travel discount codes</a> before you buy.")
 + H("What We Like", 2)
 + UL(["<strong>Built-in tech:</strong> the USB and USB-C port lets you charge at the gate if you add a power bank.",
       "<strong>Laptop access:</strong> the front pocket fits laptops up to 16 inches, which makes security checks quicker.",
       "<strong>Zipperless TSA lock:</strong> a frame closure with no main zipper to split or snag.",
       "<strong>Small extras that help:</strong> cup holder, phone mount, passport sleeve and hooks for shopping bags.",
       "<strong>Long trial and warranty:</strong> 100-day returns on unused items and a lifetime limited warranty."])
 + H("What to Consider", 2)
 + UL(["<strong>Weight:</strong> 10.9 lbs empty is heavy for a carry-on, which matters on airlines with cabin weight limits.",
       "<strong>Size with wheels:</strong> NOBL's measurements do not include wheels, so check the total height against your airline's carry-on limit before you fly.",
       "<strong>Warranty limits:</strong> normal wear, cosmetic damage and accidental damage are not covered, and you need proof of purchase.",
       "<strong>Battery not included:</strong> the USB port needs a separate power bank.",
       "<strong>Reference pricing:</strong> the large &ldquo;was&rdquo; prices make discounts look bigger than they are."])
 + H("Is NOBL Luggage Good Quality?", 2)
 + P("On paper, yes: a polycarbonate shell on an aluminium frame, spinner wheels and a zipperless lock are features usually found on more expensive suitcases. NOBL's own site shows over 100,000 reviews with a very high average, but those are collected by the brand. Independent buyer feedback is more mixed, with some reviewers reporting problems with latches and wheels, so keep your receipt in case you need to claim.")
 + H("NOBL vs Other Carry-On Brands", 2)
 + P(f"Compared with premium brands such as Samsonite, NOBL costs less and has more built-in features, while Samsonite has a longer track record and a wider repair network. Read our full <a href=\"{VS}\">NOBL Travel vs Samsonite comparison</a> for durability, features and warranty side by side.")
 + H("Who Should Buy NOBL Luggage?", 2)
 + UL(["Frequent flyers who carry a laptop and want fast access at security",
       "Travellers who like built-in organisation and charging",
       "Buyers who want a hard-shell carry-on for under $300 with a long return window"])
 + P("It is a weaker choice if you fly airlines with strict cabin weight limits or want the lightest possible bag.")
 + H("FAQs", 2)
 + QA("Is NOBL luggage worth it?", "For most travellers, yes at the sale price of about $249 to $299. You get premium-style features and a lifetime limited warranty, but the bag is heavier than many rivals.")
 + QA("How much does NOBL luggage cost?", "The All-in-One Carry-On sells for $279 in most colours ($299 in Jet Black), smaller versions start at $249 and check-in sizes start around $315.")
 + QA("Does NOBL luggage have a warranty?", "Yes. NOBL suitcases come with a lifetime limited warranty against manufacturing defects. Normal wear, cosmetic damage and accidental damage are excluded.")
 + QA("What is NOBL's return policy?", "NOBL accepts returns on unused items within 100 days.")
 + QA("Is the NOBL All-in-One Carry-On airline approved?", "NOBL sells it as an airline-approved carry-on size, but its listed measurements do not include wheels. Always check your airline's size and weight limits.")
 + QA("How heavy is the NOBL carry-on?", "The All-in-One Carry-On weighs 10.9 lbs empty and holds 38 litres.")
 + P("<em>Specs and prices are taken from NOBL's website on 24 December 2026 and can change. This review is based on published specs, terms and buyer feedback.</em>"))

OLD_W = "NOBL Travel offers warranty coverage on many products, though coverage and support options may vary depending on the specific collection and retailer."
NEW_W = "NOBL Travel suitcases come with a lifetime limited warranty against manufacturing defects (normal wear, cosmetic and accidental damage are excluded) and a 100-day return window on unused items."

def main(apply):
    s, b = wp_session()
    (ROOT / "content" / "nobl-luggage-review.html").write_text(BODY)
    print("words", len(re.sub("<[^>]+>", " ", BODY).split()))
    raw = s.get(f"{b}/wp-json/wp/v2/posts/359", params={"context": "edit"}).json()["content"]["raw"]
    print("vs warranty line present:", raw.count(OLD_W))
    if not apply: return
    if raw.count(OLD_W) == 1:
        print("359", s.post(f"{b}/wp-json/wp/v2/posts/359", json={"content": raw.replace(OLD_W, NEW_W)}, timeout=60).status_code)
    ex = s.get(f"{b}/wp-json/wp/v2/posts", params={"slug": "nobl-luggage-review", "status": "any", "context": "edit"}).json()
    url = f"{b}/wp-json/wp/v2/posts" + (f"/{ex[0]['id']}" if ex else "")
    d = s.post(url, json={"title": TITLE, "slug": "nobl-luggage-review", "content": BODY, "status": "publish", "author": 2,
                          "categories": [11], "excerpt": "Specs, prices, warranty and who it suits."}, timeout=60).json()
    print("post", d.get("id"), d.get("link"))
    r = s.post(f"{b}/wp-json/wp-abilities/v1/abilities/yoast-seo/update-post-seo-data/run", json={"input": {"post_id": d["id"],
        "seo_title": "NOBL Luggage Review: Is the All-in-One Carry-On Worth It?",
        "meta_description": "NOBL luggage review: All-in-One Carry-On specs, real selling prices, weight, warranty and returns, plus pros, cons and who should buy it."}}, timeout=60)
    print("yoast", r.status_code)

if __name__ == "__main__":
    main("--apply" in sys.argv)
