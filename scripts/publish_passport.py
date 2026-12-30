"""2026-12-30: UK passport fees guide. Facts from GOV.UK content API (passport-fees, renew-adult-passport, get-a-passport-urgently, apply-first-adult-passport), fetched 2026-12-30."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import wp_session
from publish_tr_dunelm import H, P, UL, TABLE, QA, BOX
from add_images import image_block

W = "https://wanderandstyles.com/"
G = lambda p, t: f'<a href="https://www.gov.uk/{p}" rel="nofollow noopener" target="_blank">{t}</a>'
def body(img):
    return (
      P(f"Renewing your passport before a 2027 trip? This guide lists every UK passport fee, the urgent Fast Track and Premium prices, and what you need to apply, based on GOV.UK's {G('passport-fees','passport fees page')} and related guidance (checked 30 December 2026). Fees can change, so confirm on GOV.UK before you pay.")
      + BOX.format("A standard adult UK passport costs <strong>£102 online</strong> or <strong>£115.50 by paper form</strong>, for new applications and renewals in the UK. A child passport is £66.50 online. If you need it fast, <strong>1 week Fast Track costs £192</strong> and the <strong>1 day Premium service costs £239.50</strong> (adult renewals only).")
      + H("UK Passport Fees 2027", 2)
      + TABLE(["Passport", "Apply online", "Paper form"], [
          ["Adult (16+) standard 34-page", "£102", "£115.50"],
          ["Adult (16+) 54-page frequent traveller", "£116", "£129.50"],
          ["Child (under 16) standard 34-page", "£66.50", "£80"],
          ["Child (under 16) 54-page frequent traveller", "£80.50", "£94"],
          ["Born on or before 2 September 1929", "Free", "Free"]])
      + P("You cannot get a refund if you cancel or are not entitled to a passport. Supporting documents come back free by second class post, or for about £5 extra by secure delivery.")
      + H("Urgent Passport Fees: Fast Track and Premium", 2)
      + TABLE(["Service", "Adult (54-page)", "Child", "Speed"], [
          ["1 week Fast Track", "£192 (£206)", "£156.50", "1 week"],
          ["1 day Premium", "£239.50 (£253.50)", "N/A", "4 hours"]])
      + UL(["<strong>Appointments:</strong> the earliest Fast Track appointment is the day after you apply; the earliest Premium appointment is 2 days after. You can book up to 3 weeks ahead.",
            "<strong>Not for first passports:</strong> first adult passports must use the standard service.",
            "<strong>Already applied?</strong> GOV.UK says paying for an urgent passport will not speed up an application in progress, and you will be charged a £34.50 admin fee.",
            "<strong>Emergencies:</strong> for urgent medical treatment or a seriously ill or bereaved family member, GOV.UK says to call the Passport Adviceline."])
      + img
      + H("How to Renew Your Passport", 2)
      + UL(["<strong>Online (£102):</strong> you need a digital photo, a credit or debit card and your current passport.",
            "<strong>Paper form (£115.50):</strong> pick one up at a Post Office with Check and Send, or call the Passport Adviceline.",
            "<strong>Send your old passport:</strong> you will need to send it with your application, plus any valid passports from other countries (or colour copies of every page).",
            "<strong>New number:</strong> your new passport will not have the same number as your old one, so GOV.UK advises not to book travel until you have it."])
      + H("How Much Time Do You Need Left on Your Passport?", 2)
      + P(f"It depends on where you are going. GOV.UK says to check the {G('foreign-travel-advice','entry requirements')} for each country. Burgundy passports and those with 'European Union' on the cover can still be used while they are valid for travel.")
      + H("Plan Your 2027 Trips", 2)
      + P(f"Once your passport is sorted, plan your time off with our <a href=\"{W}uk-bank-holidays-2027/\">UK bank holidays 2027</a> guide, check bag limits in the <a href=\"{W}personal-item-size-by-airline/\">personal item size by airline</a> chart, and compare stays in our <a href=\"{W}hotels-com-vs-booking-com-the-complete-2027-comparison/\">Hotels.com vs Booking.com comparison</a>.")
      + H("FAQs", 2)
      + QA("How much is a UK passport renewal in 2027?", "£102 online or £115.50 by paper form for an adult standard passport, according to GOV.UK.")
      + QA("How much is a child passport?", "£66.50 online or £80 by paper form for a standard child passport.")
      + QA("What is the fastest way to get a UK passport?", "The 1 day Premium service: your passport is ready to collect 4 hours after your appointment. It costs £239.50 and is only for adult renewals.")
      + QA("How much is a Fast Track passport?", "£192 for an adult and £156.50 for a child, with the passport delivered by courier 1 week after your appointment.")
      + QA("Is a first adult passport more expensive?", "No. It costs the same £102 online or £115.50 by paper form, but you cannot use the urgent services for a first adult passport.")
      + H("Final Thoughts", 2)
      + P("Apply online to pay the lowest fee, renew well before you book flights, and keep the urgent services as a backup. Always confirm the current fee on GOV.UK before you apply."))

if __name__ == "__main__":
    s, b = wp_session()
    m = s.get(f"{b}/wp-json/wp/v2/media/2328").json(); md = m["media_details"]
    img = image_block(2328, m["source_url"], "Bags at an airport gate ready for an international trip", "", md["width"], md["height"])
    slug = "uk-passport-fees"
    ex = s.get(f"{b}/wp-json/wp/v2/posts", params={"slug": slug, "status": "any", "context": "edit"}).json()
    data = {"title": "UK Passport Fees 2027: Renewal, Child, Fast Track and Premium Costs", "slug": slug, "content": body(img),
            "status": "publish", "categories": [12], "author": 2, "featured_media": 2337,
            "excerpt": "Every UK passport fee in one place."}
    r = s.post(f"{b}/wp-json/wp/v2/posts" + (f"/{ex[0]['id']}" if ex else ""), json=data, timeout=60)
    pid = r.json()["id"]; print(pid, r.status_code, r.json().get("link"))
    yt = "UK Passport Fees 2027: Renewal £102, Fast Track & Premium"
    yd = "UK passport renewal costs £102 online or £115.50 by post. Child £66.50, Fast Track £192, 1 day Premium £239.50. All 2027 fees from GOV.UK in one table."
    assert len(yt) <= 60, len(yt)
    r = s.post(f"{b}/wp-json/wp-abilities/v1/abilities/yoast-seo/update-post-seo-data/run", json={"input": {"post_id": pid, "seo_title": yt, "meta_description": yd}})
    print("yoast", r.status_code, len(yt), len(yd))
