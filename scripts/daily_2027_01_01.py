"""2027-01-01: MandM review title test (pos 5.9 for 'mandmdirect', 0 clicks), comparisons category intro
(ranks 5-10 for brooks vs gymshark / brooks vs lululemon), EES + ETIAS guide from GOV.UK guidance/eu-entryexit-system (updated 2026-12-18)."""
import os, sys, json, datetime
sys.path.insert(0, os.path.dirname(__file__))
from common import wp_session
from publish_tr_dunelm import H, P, UL, TABLE, QA, BOX
from add_images import image_block
from daily_2026_12_26 import add_link
W = "https://wanderandstyles.com/"
G = lambda p, t: f'<a href="https://www.gov.uk/{p}" rel="nofollow noopener" target="_blank">{t}</a>'
SNAP = os.path.join(os.path.dirname(__file__), "..", "data", "snapshots", "2027-01-01")

def snap(s, b, kind, id_):
    os.makedirs(SNAP, exist_ok=True)
    j = s.get(f"{b}/wp-json/wp/v2/{kind}/{id_}", params={"context": "edit"}).json()
    json.dump(j, open(os.path.join(SNAP, f"{kind}_{id_}.json"), "w"))

def ees(img):
    sch = "Austria, Belgium, Bulgaria, Croatia, Czechia, Denmark, Estonia, Finland, France, Germany, Greece, Hungary, Iceland, Italy, Latvia, Liechtenstein, Lithuania, Luxembourg, Malta, Netherlands, Norway, Poland, Portugal, Romania, Slovakia, Slovenia, Spain, Sweden and Switzerland"
    return (
      P(f"Travelling to Europe on a UK passport in 2027? The EU's Entry/Exit System (EES) is now live and ETIAS is expected later in 2027. This guide explains what changes at the border, based on GOV.UK's {G('guidance/eu-entryexit-system','EU Entry/Exit System guidance')} (updated 18 December 2026).")
      + BOX.format("EES is <strong>free</strong> and needs <strong>no action before you travel</strong>. On your first Schengen trip you may be asked for <strong>fingerprints and a photo</strong> at the border, replacing passport stamps. Your record lasts <strong>3 years</strong>. ETIAS is expected in <strong>2027</strong> with a fee expected to be <strong>€20</strong>, but it has <strong>not launched yet</strong>: any site selling it now is doing so fraudulently, says GOV.UK.")
      + H("What Is the EU Entry/Exit System (EES)?", 2)
      + P("EES is the EU's digital border system. It records when non-EU visitors, including British citizens, enter and leave the Schengen area, and it has replaced manual passport stamping.")
      + TABLE(["Question", "Answer (GOV.UK)"], [
          ["Cost", "Free"], ["Do I apply in advance?", "No, registration happens at the border"],
          ["What is collected", "Fingerprints and a photo"], ["How long the record lasts", "3 years"],
          ["Stay limit", "90 days in any 180-day period"], ["Ireland and Cyprus", "Not in Schengen, EES does not apply"]])
      + H("Which Countries Use EES?", 2)
      + P(f"The Schengen area: {sch}.")
      + img
      + H("Where You Register: Dover, Eurotunnel, Eurostar and Airports", 2)
      + UL(["<strong>Port of Dover:</strong> checks happen before you leave the UK, at a dedicated processing area at the Western Docks.",
            "<strong>Eurotunnel Le Shuttle (Folkestone):</strong> a purpose-built area with self-service kiosks, before departure.",
            "<strong>Eurostar (London St Pancras):</strong> you may be asked to use self-service kiosks before the ticket gates.",
            "<strong>Flights and other ferries:</strong> you register on arrival in your destination country.",
            "<strong>Expect queues:</strong> GOV.UK says checks may take longer, so allow extra time, especially for connecting flights."])
      + H("What Is ETIAS and When Does It Start?", 2)
      + P("ETIAS (European Travel Information and Authorisation System) is a separate pre-travel authorisation. GOV.UK says the EU is expected to introduce it in 2027 and will announce the start date first. Once live, UK passport holders without a visa or residence permit will need to apply online, give personal and trip details, and pay a fee expected to be €20. No action is needed yet, and you should only ever apply on the official EU website.")
      + H("EES vs ETIAS", 2)
      + TABLE(["", "EES", "ETIAS"], [
          ["Status", "Live now", "Expected in 2027"], ["When", "At the border", "Online, before travel"],
          ["Cost", "Free", "Expected €20"], ["Validity", "3 years", "To be confirmed by the EU"]])
      + H("Visiting the UK? The UK ETA", 2)
      + P(f"It works the other way too: most non-British visitors to the UK, including from Europe and the USA, need a UK {G('eta','electronic travel authorisation (ETA)')}, which costs £20 per person, children included. British and Irish citizens do not need one.")
      + H("Before You Go", 2)
      + P(f"Check your passport with our <a href=\"{W}uk-passport-fees/\">UK passport fees 2027</a> guide, see if you need an <a href=\"{W}international-driving-permit/\">international driving permit</a>, and plan dates with the <a href=\"{W}uk-bank-holidays-2027/\">UK bank holidays 2027</a>.")
      + H("FAQs", 2)
      + QA("Do I need to do anything before travelling for EES?", "No. GOV.UK says you do not need to provide any information before travelling; you register at the border.")
      + QA("How much does EES cost?", "Nothing. EES registration is free.")
      + QA("Is ETIAS required yet?", "No. It is expected in 2027, and GOV.UK warns that any website selling ETIAS now is doing so fraudulently.")
      + QA("How much will ETIAS cost?", "The fee is expected to be €20.")
      + QA("Does EES apply in Ireland or Cyprus?", "No, neither is in the Schengen area.")
      + H("Final Thoughts", 2)
      + P("For 2027 trips to Europe, allow extra border time for EES, keep track of the 90/180-day rule, and ignore anyone selling ETIAS before the EU announces its launch."))

if __name__ == "__main__":
    s, b = wp_session()
    Y = f"{b}/wp-json/wp-abilities/v1/abilities/yoast-seo/update-post-seo-data/run"
    # 1. MandM title test
    snap(s, b, "posts", 1908)
    print("mandm title", s.post(f"{b}/wp-json/wp/v2/posts/1908", json={"title": "MandM Direct Review 2027: Is MandMDirect Legit and Worth Buying From?"}).status_code)
    yt = "MandM Direct Review 2027: Legit? Delivery, Returns & Codes"; assert len(yt) <= 60
    print("mandm yoast", s.post(Y, json={"input": {"post_id": 1908, "seo_title": yt, "meta_description": "Is MandM Direct legit? Our 2027 MandMDirect review covers genuine brands, prices, delivery times, returns, customer service and where to find discount codes."}}).status_code)
    # 2. comparisons category intro
    snap(s, b, "categories", 8)
    d = ("Side-by-side brand comparisons that answer one question: which is better for you? We compare quality, comfort, durability, price and value. "
         "Searching Brooks vs Gymshark or Brooks vs Lululemon? Brooks is a running shoe specialist, so start with Hoka vs Brooks for shoes and Gymshark vs Lululemon for activewear. "
         "Also see NOBL vs Samsonite, Hotels.com vs Booking.com and Transparent Labs vs AG1.")
    print("category", s.post(f"{b}/wp-json/wp/v2/categories/8", json={"description": d}).status_code)
    # 3. EES guide
    m = s.get(f"{b}/wp-json/wp/v2/media/2335").json(); md = m["media_details"]
    img = image_block(2335, m["source_url"], "Travellers with luggage at a European airport", "", md["width"], md["height"])
    slug = "eu-entry-exit-system-etias"
    ex = s.get(f"{b}/wp-json/wp/v2/posts", params={"slug": slug, "status": "any", "context": "edit"}).json()
    r = s.post(f"{b}/wp-json/wp/v2/posts" + (f"/{ex[0]['id']}" if ex else ""), json={"title": "EU Entry/Exit System and ETIAS 2027: What UK Travellers Need to Know", "slug": slug, "content": ees(img), "status": "publish", "categories": [12], "author": 2, "featured_media": 2331, "excerpt": "EES and ETIAS explained for UK passport holders."}, timeout=60)
    pid = r.json()["id"]; print(pid, r.status_code, r.json().get("link"))
    yt = "EU Entry/Exit System & ETIAS 2027: UK Traveller Guide"; assert len(yt) <= 60
    print("yoast", s.post(Y, json={"input": {"post_id": pid, "seo_title": yt, "meta_description": "EES is live: free fingerprint and photo registration at the Schengen border, valid 3 years. ETIAS expected in 2027 at €20. What UK travellers need to know."}}).status_code)
    L = f"{W}{slug}/"
    add_link(2350, r"FAQs", f'<p>Heading to Europe? Read what the <a href="{L}">EU Entry/Exit System and ETIAS</a> mean for UK passport holders.</p>')
    add_link(2355, r"FAQs", f'<p>Driving into Europe via Dover or Eurotunnel? See our <a href="{L}">EES and ETIAS guide</a> for the new border checks.</p>')
    add_link(2346, r"Bank Holiday Sales in 2027", f'<p>Going to Europe over a long weekend? Allow extra border time: see our <a href="{L}">EU Entry/Exit System guide</a>.</p>')
