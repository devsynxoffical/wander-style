"""2026-12-26: new seasonal post, Valentine's Day gift ideas 2027 (publish ahead of the season)."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from common import wp_session
from publish_tr_dunelm import H, P, UL, TABLE, QA, BOX

SLUG = "valentines-day-gift-ideas"
TITLE = "Valentine's Day Gift Ideas 2027: Gifts for Him and Her by Budget"
YT = "Valentine's Day Gift Ideas 2027: For Him & Her by Budget"
YD = "Valentine's Day 2027 is Sunday 14 February. Gift ideas for him and her under $25, $50 and $100, last-minute options and how to order in time."
L = lambda u, t: f'<a href="https://wanderandstyles.com/{u}/">{t}</a>'

body = (
 P("Valentine's Day 2027 falls on <strong>Sunday, 14 February</strong>. A weekend date means more dinners out and more gifts given in person, so restaurants book up early and popular items sell out in the first week of February. This guide groups gift ideas by who you are buying for and how much you want to spend, with a short plan for ordering in time.")
 + BOX.format("The best Valentine's Day gifts in 2027 are personal rather than expensive: a planned experience (a dinner, a day trip or a class), something they will use daily (a quality bag, scarf, fragrance or skincare set), or a small gift with a handwritten note. Set a budget first, then order by early February because 14 February 2027 is a Sunday.")
 + H("When Is Valentine's Day 2027?", 2)
 + P("Valentine's Day is always 14 February. In 2027 it is a <strong>Sunday</strong>, so many couples will celebrate over the weekend of 12 to 14 February. Plan around these dates:")
 + TABLE(["Date", "What to do"], [
     ["By 15 January", "Book restaurants or a weekend stay for 12 to 14 February"],
     ["By 1 February", "Order personalised or engraved gifts (these often take 7 to 14 days)"],
     ["By 7 February", "Last safe week for standard delivery from most online stores"],
     ["10 to 12 February", "Use next-day delivery or click and collect"],
     ["13 to 14 February", "Experiences, gift cards, flowers and local shops"]])
 + H("Valentine's Day Gift Ideas for Her", 2)
 + P("Think about what she already loves and upgrade it. A better version of something used every day usually lands better than a novelty item.")
 + UL(["<strong>A quality everyday bag or scarf:</strong> a leather crossbody, tote or cashmere-blend scarf in a neutral colour she will wear for years.",
       "<strong>Skincare or fragrance:</strong> a set from a brand she already uses is safer than guessing a new scent. See our " + L("coupon-store/paulas-choice", "Paula's Choice discount codes") + " if she likes simple, effective skincare.",
       "<strong>Jewellery:</strong> small gold or silver pieces (huggie earrings, a fine chain) suit most styles.",
       "<strong>An outfit for the date itself:</strong> for ideas, see our " + L("winter-outfits-christmas-dinner-new-years-eve", "winter dinner outfit guide") + ".",
       "<strong>An experience:</strong> a spa morning, a cooking class or tickets to a show."])
 + H("Valentine's Day Gift Ideas for Him", 2)
 + P("Practical gifts with a quality upgrade work well for most men. Pick something he will use weekly, not a gadget that ends up in a drawer.")
 + UL(["<strong>A classic jacket:</strong> a denim, bomber or field jacket in a neutral colour. Our guide to the " + L("the-best-classic-jackets-for-men-that-never-go-out-of-style", "best casual jackets for men") + " covers the styles that last.",
       "<strong>A watch:</strong> a solid automatic or quartz watch does not need to be expensive. See the " + L("best-watches-for-men-under-200-a-buying-guide", "best watches for men under $200") + ".",
       "<strong>Trainers or gym kit:</strong> if he trains, quality activewear is always used. Compare brands in " + L("gymshark-vs-lululemon-2026-which-is-the-best-activewear-brand", "Gymshark vs Lululemon") + ".",
       "<strong>Travel gear for a trip together:</strong> a good carry-on or weekender bag, for example from our " + L("nobl-luggage-review", "NOBL luggage review") + ".",
       "<strong>A steak dinner:</strong> a booked table or a family-style meal at home; see " + L("texas-roadhouse-family-meals", "Texas Roadhouse family meal prices") + "."])
 + H("Valentine's Gifts by Budget", 2)
 + TABLE(["Budget", "For her", "For him"], [
     ["Under $25", "Candle, hand cream set, framed photo, handwritten letter", "Socks or a beanie, favourite snacks, a book, a playlist and a note"],
     ["$25 to $50", "Silk scrunchies and scarf, skincare mini set, flowers and chocolates", "Leather wallet or cardholder, grooming kit, cinema tickets and dinner"],
     ["$50 to $100", "Small gold-plated jewellery, a fragrance, a cashmere-blend scarf", "Classic cap and scarf set, quality trainers, a watch under $100"],
     ["$100 and up", "A leather bag, a spa day, a weekend away", "A jacket, a watch, a carry-on suitcase, a weekend away"]])
 + P("Prices are typical ranges, not quotes from a specific store. Check current prices and delivery dates before you order.")
 + H("Last-Minute Valentine's Gift Ideas", 2)
 + P("If it is already 12 or 13 February, skip anything that needs shipping and choose one of these:")
 + UL(["A digital gift card for a shop or restaurant they love, with a printed note",
       "Tickets to a film, concert, comedy night or exhibition",
       "A booked experience: brunch, a spa slot or a class for two",
       "Flowers and chocolates from a local shop (order the day before for 14 February)",
       "A planned day out: a walk, a picnic and dinner you cook together"])
 + H("How to Choose a Valentine's Gift They Will Love", 2)
 + UL(["<strong>Set a budget first.</strong> It narrows the choice and avoids last-minute overspending.",
       "<strong>Listen for hints.</strong> Things they mention wanting, replacing or admiring are the safest picks.",
       "<strong>Upgrade, do not replace.</strong> A better version of something they use daily feels thoughtful.",
       "<strong>Check sizes and returns.</strong> For clothing and shoes, keep the receipt and choose stores with easy returns.",
       "<strong>Add a note.</strong> A few handwritten lines often mean more than the gift itself."])
 + H("Where to Find Valentine's Day Deals", 2)
 + P("Many fashion, beauty and jewellery retailers run Valentine's promotions in late January and early February, usually 10% to 25% off selected gift sets or free gift wrapping. Sign up to a store's newsletter for a first-order code and check our " + L("coupon-store/paulas-choice", "Paula's Choice") + " and " + L("coupon-store/mandmdirect", "MandM Direct") + " coupon pages before you pay. For more ideas, see our " + L("gift-guide-fashion-gifts-inspired-by-viral-celebrity-outfits", "fashion gift guide") + " and " + L("best-gifts-for-dog-owners-chewy-picks", "gifts for dog owners") + ".")
 + H("FAQs", 2)
 + QA("What day is Valentine's Day 2027?", "Valentine's Day 2027 is on Sunday, 14 February.")
 + QA("How much should I spend on a Valentine's Day gift?", "There is no right amount. Most people spend between $25 and $100. A thoughtful gift with a note matters more than the price.")
 + QA("What is a good Valentine's gift for a new relationship?", "Keep it small and personal: a book they mentioned, flowers, a dinner or an experience you can share. Avoid expensive jewellery early on.")
 + QA("When should I order Valentine's gifts online?", "Order personalised gifts by 1 February and standard items by 7 February 2027. After 10 February, use next-day delivery, click and collect or a gift card.")
 + QA("What can I give on Valentine's Day that is not flowers?", "A planned experience, a quality everyday accessory, skincare or fragrance they already use, or a handwritten letter with a small gift.")
 + H("Final Thoughts", 2)
 + P("Valentine's Day 2027 is a Sunday, so plan early, set a budget and choose something personal. A booked dinner, a useful upgrade to something they love, or a small gift with a heartfelt note will beat an expensive guess every time.")
)

if __name__ == "__main__":
    s, b = wp_session()
    ex = s.get(f"{b}/wp-json/wp/v2/posts", params={"slug": SLUG, "status": "any", "context": "edit"}).json()
    data = {"title": TITLE, "slug": SLUG, "content": body, "status": "publish", "categories": [33], "author": 2,
            "excerpt": "Valentine's Day 2027 is Sunday 14 February. Gift ideas for him and her by budget, last-minute ideas and order dates."}
    if ex:
        r = s.post(f"{b}/wp-json/wp/v2/posts/{ex[0]['id']}", json=data, timeout=60)
    else:
        r = s.post(f"{b}/wp-json/wp/v2/posts", json=data, timeout=60)
    pid = r.json()["id"]; print("post", pid, r.status_code, r.json().get("link"))
    r = s.post(f"{b}/wp-json/wp-abilities/v1/abilities/yoast-seo/update-post-seo-data/run",
               json={"input": {"post_id": pid, "seo_title": YT, "meta_description": YD}}, timeout=60)
    print("yoast", r.status_code, len(YT), len(YD))
