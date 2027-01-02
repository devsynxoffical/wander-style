"""2027-01-02: restore Texas Roadhouse Yoast title (pre 2026-12-26 version; position fell 10.5 -> 27 after change),
Dunelm title for January sale CTR (pos 7.6, 0 clicks), new UK ETA guide (GOV.UK /eta) with 2 unique WebP images."""
import os, sys, io, json
sys.path.insert(0, os.path.dirname(__file__))
from common import wp_session
from publish_tr_dunelm import H, P, UL, TABLE, QA, BOX
from add_images import image_block, upload, assert_unique
from daily_2026_12_26 import add_link
from PIL import Image
W = "https://wanderandstyles.com/"
G = lambda p, t: f'<a href="https://www.gov.uk/{p}" rel="nofollow noopener" target="_blank">{t}</a>'
SNAP = os.path.join(os.path.dirname(__file__), "..", "data", "snapshots", "2027-01-02"); os.makedirs(SNAP, exist_ok=True)
IMG = "/tmp/claude-0/s/808697379859/scratchpad/newimg"

def snap(s, b, pid):
    json.dump(s.get(f"{b}/wp-json/wp/v2/posts/{pid}", params={"context": "edit"}).json(), open(os.path.join(SNAP, f"post_{pid}.json"), "w"))

def up(s, b, key, fn, title, alt):
    im = Image.open(os.path.join(IMG, key + ".png")).convert("RGB"); im = im.resize((1600, round(im.height * 1600 / im.width)))
    buf = io.BytesIO(); im.save(buf, "WEBP", quality=82, method=6)
    mid, url = upload(s, b, buf.getvalue(), fn, alt, "", title); return mid, url, im.size

def eta(img):
    return (
      P(f"Visiting the UK in 2027 from the USA, Canada, Australia or Europe? Most visitors now need a UK Electronic Travel Authorisation (ETA) before they fly. This guide covers the cost, who needs one, how to apply and how long it lasts, based on GOV.UK's {G('eta','official ETA guidance')} (checked 2 January 2027).")
      + BOX.format("A UK ETA costs <strong>£20</strong>, is applied for online or in the <strong>UK ETA app</strong>, and usually comes back <strong>within a day</strong> (up to 3 working days). It lasts <strong>2 years</strong> or until your passport expires, for <strong>unlimited trips of up to 6 months</strong>. Every traveller needs one, including babies and children. British and Irish citizens do not.")
      + H("UK ETA at a Glance", 2)
      + TABLE(["Question", "Answer (GOV.UK)"], [
          ["Cost", "£20 per person, no refunds"], ["Where to apply", "UK ETA app or GOV.UK online"],
          ["Decision time", "Usually within 1 day, up to 3 working days"], ["Validity", "2 years or until passport expires"],
          ["Stay length", "Up to 6 months per visit"], ["Children", "Yes, each traveller needs one"]])
      + H("Who Needs a UK ETA?", 2)
      + P("GOV.UK says you usually need an ETA rather than a visa if you are from Europe, the USA, Australia, Canada or certain other countries. You also need one if you pass through passport control at a UK airport on the way somewhere else.")
      + UL(["<strong>You do not need one</strong> if you have a British or Irish passport, a UK visa, or permission to live, work or study in the UK (including settled or pre-settled status).",
            "<strong>Airside transit:</strong> not needed if you stay airside and do not pass through UK border control.",
            "<strong>Dual British or Irish citizens</strong> cannot get an ETA and should travel on their British or Irish passport."])
      + H("How to Apply for a UK ETA", 2)
      + UL(["<strong>What you need:</strong> the passport you will travel with, an email address, and a credit card, debit card, Apple Pay or Google Pay.",
            "<strong>On the app:</strong> scan your passport and your face with your phone camera. You can apply for others travelling with you.",
            "<strong>Online:</strong> upload a photo of the passport and a photo of the applicant's face that meets the digital photo rules.",
            "<strong>Wait for the email</strong> with your 16-digit ETA reference before you travel. Your ETA is linked to your passport, so you only show the passport at the border."])
      + img
      + H("What You Can and Cannot Do With an ETA", 2)
      + P("You can visit for tourism, see family and friends, go on a business trip or do short-term study for up to 6 months. You cannot work for a UK company, claim benefits, live in the UK through repeated visits, or marry in the UK on an ETA.")
      + H("Avoid Fake ETA Websites", 2)
      + P("GOV.UK warns that other websites may charge more and that applying through them will not get you a faster decision. Use only the official UK ETA app or the GOV.UK service.")
      + H("Planning Your Trip", 2)
      + P(f"Travelling on from the UK to Europe? See our <a href=\"{W}eu-entry-exit-system-etias/\">EU Entry/Exit System and ETIAS guide</a>. Check bag limits in the <a href=\"{W}personal-item-size-by-airline/\">personal item size by airline</a> chart, and compare stays in <a href=\"{W}hotels-com-vs-booking-com-the-complete-2027-comparison/\">Hotels.com vs Booking.com</a>.")
      + H("FAQs", 2)
      + QA("How much does a UK ETA cost?", "£20 per person, according to GOV.UK. Refunds are not given after you apply.")
      + QA("Do US citizens need a UK ETA?", "Yes. GOV.UK says visitors from the USA usually need an ETA rather than a visa.")
      + QA("How long does a UK ETA take?", "Usually within a day, but it can take up to 3 working days.")
      + QA("How long is a UK ETA valid?", "2 years or until your passport expires, whichever is sooner, for as many visits as you like.")
      + QA("Do children need a UK ETA?", "Yes. Every traveller needs one, including babies and children.")
      + H("Final Thoughts", 2)
      + P("Apply at least a few working days before you fly, use only the official app or GOV.UK, and make sure the passport you apply with is the one you travel on."))

if __name__ == "__main__":
    s, b = wp_session()
    Y = f"{b}/wp-json/wp-abilities/v1/abilities/yoast-seo/update-post-seo-data/run"
    snap(s, b, 2176)
    print("TR", s.post(Y, json={"input": {"post_id": 2176, "seo_title": "Texas Roadhouse Family Meals: Prices, Servings & Is It Worth It? %%sitename%%",
        "meta_description": "Texas Roadhouse family meals: what's included, how many people they feed, price per person and whether they're worth it. Plus tips to save."}}).status_code)
    snap(s, b, 2248)
    yt = "Dunelm Sale Dates 2027: January Sale & Next Dunelm Sale"; assert len(yt) <= 60
    print("Dunelm", s.post(Y, json={"input": {"post_id": 2248, "seo_title": yt,
        "meta_description": "When is the next Dunelm sale? January sale timing, Summer and Black Friday sale dates, what gets reduced (up to 75% off) and how to save more in 2027."}}).status_code)
    slug = "uk-eta"
    ex = s.get(f"{b}/wp-json/wp/v2/posts", params={"slug": slug, "status": "any", "context": "edit"}).json()
    pid = ex[0]["id"] if ex else None
    fm, fu, _ = up(s, b, "eta_feat", "uk-eta-visitors-arriving-london-airport", "UK ETA for visitors arriving in London", "Tourists with suitcases walking to passport control e-gates at a London airport")
    im, iu, (w, h) = up(s, b, "eta_in", "apply-uk-eta-app-scan-passport", "Applying for a UK ETA on the app", "Traveller scanning a passport photo page with a phone to apply for a UK ETA")
    img = image_block(im, iu, "Traveller scanning a passport photo page with a phone to apply for a UK ETA", "", w, h)
    r = s.post(f"{b}/wp-json/wp/v2/posts" + (f"/{pid}" if pid else ""), json={"title": "UK ETA 2027: Cost, Who Needs One and How to Apply", "slug": slug, "content": eta(img),
        "status": "publish", "categories": [12], "author": 2, "featured_media": fm, "excerpt": "The UK Electronic Travel Authorisation explained."}, timeout=60)
    pid = r.json()["id"]; print(pid, r.status_code, r.json().get("link"))
    for m in (fm, im): assert_unique(s, b, m, pid)
    yt = "UK ETA 2027: £20 Cost, Who Needs One & How to Apply"; assert len(yt) <= 60
    print("yoast", s.post(Y, json={"input": {"post_id": pid, "seo_title": yt, "meta_description": "A UK ETA costs £20, lasts 2 years and covers visits of up to 6 months. Who needs one (US, Canada, EU), how to apply on the app and how long it takes."}}).status_code)
    L = f"{W}{slug}/"
    add_link(2361, r"Before You Go", f'<p>Visiting the UK instead? See our full <a href="{L}">UK ETA guide</a>.</p>')
    add_link(2320, r"FAQs", f'<p>Flying to London? Most US visitors now need a <a href="{L}">UK ETA</a> before boarding.</p>')
