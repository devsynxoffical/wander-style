"""WARNING: re-running overwrites post content and removes placed images; patch live content instead.
2026-12-27: airline carry-on and personal item size guides. Facts from the airlines' own baggage pages (fetched 2026-12-27)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from common import wp_session
from publish_tr_dunelm import H, P, UL, TABLE, QA, BOX

L = lambda u, t: f'<a href="https://wanderandstyles.com/{u}/">{t}</a>'
SRC = lambda url, name: f'<a href="{url}" rel="nofollow noopener" target="_blank">{name}</a>'
SLUGS = {"aa": "american-airlines-personal-item-size", "dl": "delta-personal-item-size", "b6": "jetblue-personal-item-size", "f9": "frontier-personal-item-size"}
HUB = "personal-item-size-by-airline"
def others(me):
    names = {"aa": "American Airlines", "dl": "Delta", "b6": "JetBlue", "f9": "Frontier"}
    o=[L(SLUGS[k], f"{names[k]} personal item size") for k in SLUGS if k != me]
    return ", ".join(o[:-1]) + " and " + o[-1] + " guides, or the full " + L(HUB, "personal item size by airline") + " chart"

COMMON_TIPS = UL([
  "<strong>Measure the bag packed, not empty.</strong> A soft backpack can grow 2 to 3 inches once it is full.",
  "<strong>Include wheels and handles.</strong> Airlines measure the outside of the bag, including anything that sticks out.",
  "<strong>Use the airport sizer if unsure.</strong> Gate agents use the sizer box, so a bag that fits there will not cause problems.",
  "<strong>Keep essentials in the personal item.</strong> If your carry-on has to be gate-checked, medicine, chargers and documents stay with you.",
  "<strong>Wear your bulkiest layer.</strong> A coat or jacket worn on board does not count toward your allowance."])

def build(me):
    if me == "aa":
        name, title, yt = "American Airlines", "American Airlines Personal Item Size and Carry-On Rules (2027)", "American Airlines Personal Item Size: 18 x 14 x 8 in (2027)"
        yd = "American Airlines personal items can be up to 18 x 14 x 8 inches (45 x 35 x 20 cm); carry-ons up to 22 x 14 x 9 inches. What fits and what doesn't count."
        quick = "On American Airlines your personal item must fit under the seat in front of you and should not exceed <strong>18 x 14 x 8 inches (45 x 35 x 20 cm)</strong>. Your carry-on bag can be up to <strong>22 x 14 x 9 inches (56 x 36 x 23 cm)</strong> including wheels and handles. You can bring 1 personal item and 1 carry-on."
        table = TABLE(["Item", "Maximum size", "Where it goes"], [
            ["Personal item", "18 x 14 x 8 in (45 x 35 x 20 cm)", "Under the seat in front of you"],
            ["Carry-on bag", "22 x 14 x 9 in (56 x 36 x 23 cm), incl. wheels and handles", "Overhead bin or under the seat"],
            ["Soft-sided garment bag", "51 in total (130 cm), length + width + height", "Overhead bin"]])
        what = UL(["A purse or small handbag", "A laptop bag or slim backpack", "A tote bag", "Any bag that fits the 18 x 14 x 8 inch limit and slides under the seat"])
        extra = UL(["Diaper bags (1 per child)", "A breast pump and a small soft-sided cooler of breast milk", "Child safety seats and strollers", "Medical or mobility devices"])
        extra_intro = "American says these items do not count as your personal item or carry-on:"
        src = SRC("https://www.aa.com/i18n/travel-info/baggage/carry-on-baggage.jsp", "American Airlines carry-on bags page")
        faqs = (QA("What is the American Airlines personal item size?", "18 x 14 x 8 inches (45 x 35 x 20 cm). It must fit under the seat in front of you.")
              + QA("Is a backpack a personal item on American Airlines?", "Yes, if it fits within 18 x 14 x 8 inches and under the seat. A large hiking backpack counts as your carry-on.")
              + QA("What size carry-on does American Airlines allow?", "Up to 22 x 14 x 9 inches (56 x 36 x 23 cm), including wheels and handles. It must also fit the airport sizer.")
              + QA("Does a diaper bag count as a personal item on American?", "No. American allows one diaper bag per child in addition to your personal item and carry-on."))
    elif me == "dl":
        name, title, yt = "Delta", "Delta Personal Item Size and Carry-On Rules (2027)", "Delta Personal Item Size and Carry-On Limits (2027 Guide)"
        yd = "Delta allows 1 carry-on (22 x 14 x 9 in, 45 linear inches) and 1 personal item that fits under the seat. What counts, what's free and packing tips."
        quick = "Delta lets every passenger bring <strong>1 carry-on bag and 1 personal item free</strong>. The carry-on can be up to <strong>22 x 14 x 9 inches (56 x 35 x 23 cm)</strong>, or 45 linear inches, including wheels and handles. Delta does not publish fixed dimensions for the personal item: it must fit under the seat in front of you, like a purse, laptop bag or small backpack."
        table = TABLE(["Item", "Maximum size", "Where it goes"], [
            ["Personal item", "No fixed size: must fit under the seat in front of you", "Under the seat"],
            ["Carry-on bag", "22 x 14 x 9 in (56 x 35 x 23 cm), max 45 linear in (114 cm)", "Overhead bin"],
            ["Under-seat space (guide)", "A bag around 17 to 18 x 13 to 14 x 8 in fits most Delta seats", "Rule of thumb, not a Delta limit"]])
        what = UL(["A purse, briefcase or camera bag", "A small backpack, belt bag or fanny pack", "A laptop bag (computers cannot be checked unless security tells you to)", "Any item of similar or smaller size"])
        extra = UL(["Child safety seats and strollers", "Assistive and medical devices", "Coats and umbrellas", "Duty-free purchases in a reasonable amount"])
        extra_intro = "Delta lists some items as free to carry on in addition to your usual allowance, such as:"
        src = SRC("https://www.delta.com/us/en/baggage/carry-on-baggage", "Delta carry-on baggage page")
        faqs = (QA("What is the Delta personal item size?", "Delta does not set fixed dimensions. The personal item must fit under the seat in front of you; a bag of about 17 to 18 x 13 to 14 x 8 inches usually fits.")
              + QA("What size carry-on does Delta allow?", "Up to 22 x 14 x 9 inches (56 x 35 x 23 cm), with a combined total of no more than 45 linear inches, including wheels and handles.")
              + QA("Can I bring a backpack and a carry-on on Delta?", "Yes. A small backpack counts as your personal item, so you can bring it plus one carry-on bag for free.")
              + QA("Does Delta weigh carry-on bags?", "Delta's carry-on page gives size limits, not a general weight limit for domestic flights. You must be able to lift the bag into the overhead bin."))
    elif me == "f9":
        name, title, yt = "Frontier", "Frontier Personal Item Size, Carry-On and Bag Rules (2027)", "Frontier Personal Item Size: 18 x 14 x 8 in (2027 Guide)"
        yd = "Frontier includes 1 free personal item up to 18 x 14 x 8 inches and 35 lb. Carry-ons (24 x 16 x 10 in) cost extra. Sizes, weights and fees explained."
        quick = "Every Frontier fare includes <strong>1 free personal item up to 18 x 14 x 8 inches and 35 lb</strong>, including handles, wheels and straps. It must fit under the seat. A <strong>carry-on bag (up to 24 x 16 x 10 inches, 35 lb) costs extra</strong> unless it comes with your bundle or Elite status, and it is cheapest when you add it at booking. Frontier checks personal item size at boarding."
        table = TABLE(["Item", "Maximum size", "Weight", "Included?"], [
            ["Personal item", "18 x 14 x 8 in", "35 lb", "Yes, on every fare"],
            ["Carry-on bag", "24 x 16 x 10 in", "35 lb", "Paid, or in a bundle"],
            ["Checked bag", "62 linear in", "40 lb", "Paid, or in some bundles"]])
        what = UL(["A purse or small backpack", "A laptop bag", "Any bag within 18 x 14 x 8 inches that fits under the seat"])
        extra = UL(["Coats", "Canes and crutches", "Portable oxygen concentrators and respiratory devices", "Assistive devices"])
        extra_intro = "Frontier says these items are exempt from carry-on charges:"
        src = SRC("https://www.flyfrontier.com/travel/travel-info/bag-options/", "Frontier bag options page")
        faqs = (QA("What is the Frontier personal item size?", "18 x 14 x 8 inches including handles, wheels and straps, up to 35 lb. One is included with every ticket.")
              + QA("Is a carry-on free on Frontier?", "No. A carry-on (up to 24 x 16 x 10 inches) is a paid add-on unless your bundle or Elite tier includes it. Prices vary by route and date and are lowest at booking.")
              + QA("Does Frontier check personal item size?", "Yes. Frontier says the size of your personal item is checked during boarding, and larger items are charged.")
              + QA("Which Frontier bundles include a carry-on?", "The Economy, Premium and Business bundles include a carry-on bag, according to Frontier's bag options page."))
    else:
        name, title, yt = "JetBlue", "JetBlue Personal Item Size and Carry-On Rules (2027)", "JetBlue Personal Item Size: 17 x 13 x 8 in (2027 Guide)"
        yd = "JetBlue personal items can be up to 17 x 13 x 8 inches; carry-ons up to 22 x 14 x 9 inches with no weight limit. What fits and packing tips."
        quick = "On JetBlue your personal item must not exceed <strong>17 x 13 x 8 inches (43.2 x 33 x 20.3 cm)</strong> and must go under the seat in front of you. Your carry-on can be up to <strong>22 x 14 x 9 inches (55.9 x 35.6 x 22.9 cm)</strong> including wheels and handles. JetBlue allows 1 carry-on and 1 personal item on all fares, with no carry-on weight limit."
        table = TABLE(["Item", "Maximum size", "Where it goes"], [
            ["Personal item", "17 x 13 x 8 in (43.2 x 33 x 20.3 cm)", "Under the seat in front of you"],
            ["Carry-on bag", "22 x 14 x 9 in (55.9 x 35.6 x 22.9 cm), incl. wheels and handles", "Overhead bin or under the seat"],
            ["Weight limit", "None, but you must be able to lift it", "Overhead bin"]])
        what = UL(["A purse or briefcase", "A small backpack", "A laptop bag", "Any similar bag within 17 x 13 x 8 inches"])
        extra = UL(["Assistive devices", "Duty-free items in a reasonable and limited amount", "One diaper bag for a lap infant", "A coat, umbrella or infant car seat"])
        extra_intro = "JetBlue says these items do not count toward the carry-on limit:"
        src = SRC("https://www.jetblue.com/help/carry-on-bags", "JetBlue carry-on bags help page")
        faqs = (QA("What is the JetBlue personal item size?", "17 x 13 x 8 inches (43.2 x 33 x 20.3 cm). It must fit under the seat in front of you.")
              + QA("Does JetBlue allow a carry-on on all fares?", "Yes. JetBlue's help page says each customer can bring one carry-on bag and one personal item on all fares.")
              + QA("Does JetBlue weigh carry-on bags?", "No. JetBlue has no weight limit for carry-on bags, but you must be able to lift the bag into the overhead bin.")
              + QA("Is a backpack a personal item on JetBlue?", "Yes, if it is within 17 x 13 x 8 inches. A larger backpack counts as your carry-on."))
    body = (
      P(f"Packing light on {name} is easy once you know the limits. This guide covers the {name} personal item size, the carry-on size, what counts as a personal item and which items you can bring for free, based on {src} (checked December 2026). Rules can change, so check your booking before you fly.")
      + BOX.format(quick)
      + H(f"{name} Personal Item and Carry-On Size Limits", 2) + table
      + H(f"What Counts as a Personal Item on {name}?", 2) + what
      + H("Items That Do Not Count Toward Your Allowance", 2) + P(extra_intro) + extra
      + H("Tips to Avoid Gate Check Fees", 2) + COMMON_TIPS
      + H("Bags That Fit These Limits", 2)
      + P("Most standard US carry-on suitcases are built to 22 x 14 x 9 inches. For a one-bag setup, compare options in our " + L("nobl-luggage-review", "NOBL luggage review") + " and " + L("nobl-travel-vs-samsonite-durability-features-price-compared", "NOBL vs Samsonite comparison") + ". Flying another airline too? See our " + others(me) + ".")
      + H("FAQs", 2) + faqs
      + H("Final Thoughts", 2)
      + P(f"Stick to the published sizes, measure your bag packed, and keep essentials in your personal item. That way you avoid surprise fees at the gate and get on board faster on {name}."))
    return title, yt, yd, body

def hub():
    rows=[["American Airlines", "18 x 14 x 8 in (45 x 35 x 20 cm)", "22 x 14 x 9 in", "Yes", L(SLUGS["aa"], "Guide")],
          ["Delta", "No fixed size (must fit under seat)", "22 x 14 x 9 in (45 linear in)", "Yes", L(SLUGS["dl"], "Guide")],
          ["JetBlue", "17 x 13 x 8 in", "22 x 14 x 9 in", "Yes, all fares", L(SLUGS["b6"], "Guide")],
          ["Frontier", "18 x 14 x 8 in, 35 lb", "24 x 16 x 10 in, 35 lb", "No, paid add-on", L(SLUGS["f9"], "Guide")]]
    quick=("Most US airlines allow a personal item of about <strong>17 to 18 x 13 to 14 x 8 inches</strong> that fits under the seat. "
           "The smallest published limit in this chart is JetBlue at <strong>17 x 13 x 8 inches</strong>, so a bag that size fits all four airlines. "
           "Standard carry-ons are <strong>22 x 14 x 9 inches</strong>; Frontier allows a larger 24 x 16 x 10 inch carry-on but charges for it.")
    body=(P("Personal item and carry-on limits differ from airline to airline, and a bag that passes on one flight can be charged on the next. This chart compares the published limits of major US airlines, taken from each airline's own baggage page (checked December 2026). Always check your booking before you fly.")
      + BOX.format(quick)
      + H("Personal Item and Carry-On Size Chart", 2)
      + TABLE(["Airline", "Personal item", "Carry-on", "Carry-on included?", "Details"], rows)
      + H("What Size Personal Item Fits Every Airline?", 2)
      + P("If you fly several airlines, pack to the smallest limit. A soft bag of 17 x 13 x 8 inches or less meets every published limit in this chart and squeezes under most seats even on Delta, which sets no fixed size.")
      + H("How to Measure Your Bag", 2) + COMMON_TIPS
      + H("Bags Worth a Look", 2)
      + P("For a carry-on built to the standard 22 x 14 x 9 inch size, see our " + L("nobl-luggage-review", "NOBL luggage review") + " and " + L("nobl-travel-vs-samsonite-durability-features-price-compared", "NOBL vs Samsonite comparison") + ". Booking a stay too? Read our " + L("hotels-com-vs-booking-com-the-complete-2027-comparison", "Hotels.com vs Booking.com comparison") + ".")
      + H("FAQs", 2)
      + QA("What is the standard personal item size?", "There is no single standard. Among the airlines in this chart, published limits range from 17 x 13 x 8 inches (JetBlue) to 18 x 14 x 8 inches (American and Frontier).")
      + QA("What is the standard carry-on size in the US?", "22 x 14 x 9 inches including wheels and handles is the limit at American, Delta and JetBlue. Frontier allows 24 x 16 x 10 inches for a fee.")
      + QA("Which airlines charge for a carry-on?", "In this chart, Frontier charges for a carry-on unless your bundle or Elite status includes it. American, Delta and JetBlue include one carry-on and one personal item.")
      + QA("Is a backpack a personal item?", "Yes, if it fits the airline's personal item size and goes under the seat. Larger backpacks count as a carry-on.")
      + H("Final Thoughts", 2)
      + P("Pack to the smallest limit you will face, measure your bag when it is full, and add a paid carry-on at booking if your airline charges for one. That keeps gate fees off your trip."))
    return ("Personal Item Size by Airline: 2027 Comparison Chart", "Personal Item Size by Airline: 2027 Chart (US Airlines)",
            "Personal item and carry-on size limits for American, Delta, JetBlue and Frontier in one chart, from each airline's own baggage page. Pack to fit all.", body)

if __name__ == "__main__":
    s, b = wp_session()
    which = sys.argv[1:] or ["aa", "dl", "b6", "f9", "hub"]
    for me in which:
        title, yt, yd, body = hub() if me == "hub" else build(me)
        assert len(yt) <= 60, (yt, len(yt))
        slug = HUB if me == "hub" else SLUGS[me]
        ex = s.get(f"{b}/wp-json/wp/v2/posts", params={"slug": slug, "status": "any", "context": "edit"}).json()
        data = {"title": title, "slug": slug, "content": body, "status": "publish", "categories": [12], "author": 2,
                "excerpt": "Size limits, what counts and what's free."}
        r = s.post(f"{b}/wp-json/wp/v2/posts" + (f"/{ex[0]['id']}" if ex else ""), json=data, timeout=60)
        pid = r.json()["id"]; print(me, pid, r.status_code, r.json().get("link"))
        r = s.post(f"{b}/wp-json/wp-abilities/v1/abilities/yoast-seo/update-post-seo-data/run",
                   json={"input": {"post_id": pid, "seo_title": yt, "meta_description": yd}}, timeout=60)
        print(" yoast", r.status_code, len(yt), len(yd))
