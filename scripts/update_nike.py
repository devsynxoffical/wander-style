"""2026-12-25: Nike post 2105 -> year-round Nike sale + discount code guide (keeps Black Friday content and URL)."""
import sys
from common import wp_session
from publish_tr_dunelm import H, P, UL, TABLE, QA

MODELS = (H("Is the Nike Air Force 1, Dunk, Jordan 1 or Air Max Worth Buying on Sale?")
 + P("Many shoppers ask whether a specific Nike shoe is worth buying in a sale and whether it is cheaper on Nike.com or at other retailers. The pattern below is a guide based on how these lines are usually discounted. Always compare the price on Nike.com with at least two other retailers before you buy.")
 + TABLE(["Nike line", "How often it is discounted", "Worth buying on sale?"], [
     ["Air Force 1", "Rarely on core white and black pairs; seasonal colours sometimes", "Only if you find a colour you like; the classic white pair seldom drops much"],
     ["Dunk Low / Dunk High", "Seasonal colourways often reduced", "Yes for general-release colours; hyped pairs rarely go on sale"],
     ["Air Jordan 1 (Low, Mid, High)", "Mids and Lows more often than Highs", "Yes for Mid and Low colourways; Highs are usually full price at launch"],
     ["Newer Air Jordans (for example 11, 12, 41)", "Retro releases rarely; older performance models more often", "Buy retros at retail; wait for sales on performance models"],
     ["Air Max (1, 90, Plus, Dn)", "Older colourways often discounted", "Usually yes: Air Max is one of the most frequently reduced lines"],
     ["Signature basketball (A'One, A'Two)", "New models rarely at launch, earlier colourways later", "Worth it once a colourway has been out for a few months"],
     ["ACG (Moc, Mountain Fly, Air Mada, Lowcate)", "Seasonal; often reduced at the end of autumn and winter", "Good value in end-of-season sales"]])
 + P("<strong>Nike.com or another retailer?</strong> Nike.com has the widest size range and member offers. Other retailers sometimes discount the same shoe more, especially on older colourways. Check the price, delivery cost and return terms at both."))

CAL = (H("Nike Sale Calendar: When Does Nike Have Sales?")
 + P("Nike does not publish its sale dates in advance, but its biggest sales usually follow the same yearly pattern:")
 + TABLE(["When", "Sale", "What to expect"], [
     ["Late December to January", "End-of-season and post-holiday sale", "Winter apparel, older colourways"],
     ["Late May (US)", "Memorial Day sale", "Running shoes and summer apparel"],
     ["June to July", "Summer end-of-season sale", "Spring and summer lines"],
     ["August to early September", "Back to school / Labor Day (US)", "Shoes, backpacks, kids' ranges"],
     ["Mid to late November", "Black Friday and Cyber Monday", "The widest range of markdowns of the year"],
     ["All year", "Nike.com sale section", "Ongoing markdowns on older stock"]])
 + H("Nike Discount Codes and Member Offers")
 + UL(["<strong>Free Nike Membership:</strong> members get access to member-only offers, early access to some sales and free standard shipping (the minimum order varies by country).",
       "<strong>Birthday offer:</strong> members usually receive a birthday discount by email during their birthday month.",
       "<strong>Students, teachers, military and first responders:</strong> in the US, Nike offers 10% off after ID verification, which requires a Nike Membership.",
       "<strong>One code per order:</strong> Nike promo codes usually cannot be combined, apart from free shipping codes.",
       "<strong>Check the code terms:</strong> many codes exclude Jordan releases, new launches and some sale items."]))

FAQ = (H("FAQs")
 + QA("When is the next Nike sale?", "After Black Friday and Cyber Monday, the next big Nike sale is usually the end-of-season sale in late December and January. In the US, Memorial Day in late May is the next major sale.")
 + QA("Does Nike have a student discount?", "Yes, in the US Nike offers 10% off for verified students, teachers, military and first responders. You need a free Nike Membership to use it.")
 + QA("Is it better to buy Nike on Black Friday or Cyber Monday?", "Black Friday usually has the widest selection, while Cyber Monday can add extra online markdowns on what is left. If you want a specific size, buy on Black Friday.")
 + QA("Are Nike Black Friday deals actually cheaper than the rest of the year?", "Often yes for older colourways, running shoes and apparel. Core classics such as the white Air Force 1 rarely drop much, even on Black Friday.")
 + QA("Can you use a Nike promo code on sale items?", "Sometimes. Check each code's terms, because many exclude sale items, new launches and Jordan releases."))

def main(apply):
    s, b = wp_session()
    raw = s.get(f"{b}/wp-json/wp/v2/posts/2105", params={"context": "edit"}).json()["content"]["raw"]
    if "Nike Sale Calendar: When Does Nike Have Sales?" in raw:
        print("already done"); return
    a1 = '<!-- wp:heading {"level":3} -->\n<h3 class="wp-block-heading">How to Spot'
    a2 = '<!-- wp:heading {"level":3} -->\n<h3 class="wp-block-heading">Tips to Save More</h3>'
    a3 = '<!-- wp:heading {"level":3} -->\n<h3 class="wp-block-heading">My Final Verdict on N'
    assert all(raw.count(a) == 1 for a in (a1, a2, a3))
    new = raw.replace(a1, MODELS + a1).replace(a2, CAL + a2).replace(a3, FAQ + a3)
    print("+", len(new) - len(raw))
    if apply:
        r = s.post(f"{b}/wp-json/wp/v2/posts/2105", json={"content": new, "title": "Nike Sales and Discount Codes: Black Friday and Year-Round Deals"}, timeout=60)
        print("content", r.status_code)
        print("yoast", s.post(f"{b}/wp-json/wp-abilities/v1/abilities/yoast-seo/update-post-seo-data/run", json={"input": {"post_id": 2105,
            "seo_title": "Nike Discount Codes & Sales: Black Friday and Year-Round",
            "meta_description": "When Nike has sales, how to get Nike discount codes and member offers, and which shoes are worth buying on sale, from Air Force 1 to Air Max."}}, timeout=60).status_code)

if __name__ == "__main__":
    main("--apply" in sys.argv)
