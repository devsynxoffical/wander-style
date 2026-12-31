"""2026-12-31: IDP guide and holiday entitlement guide. Facts from GOV.UK content API (driving-abroad, holiday-entitlement-rights), fetched 2026-12-31."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import wp_session
from publish_tr_dunelm import H, P, UL, TABLE, QA, BOX
from add_images import image_block
W = "https://wanderandstyles.com/"
G = lambda p, t: f'<a href="https://www.gov.uk/{p}" rel="nofollow noopener" target="_blank">{t}</a>'

IDP_ROWS = [
 ["Spain (incl. Balearic and Canary Isles)", "No (photocard licence)", "1949"],
 ["France", "No", "1968"], ["Italy", "No (photocard licence)", "1968"], ["Greece", "No", "1968"],
 ["Portugal", "No, up to 185 days (photocard)", "1968"], ["Ireland", "No", "1949"],
 ["Croatia", "No (UK photocard)", "1968"], ["Cyprus", "No, up to 30 days (UK photocard)", "1949"],
 ["Iceland", "No (photocard licence)", "1949"],
 ["United States", "Check the state; may be needed to hire a car", "1949"],
 ["Canada", "Listed", "1949"], ["Australia", "Listed", "1949"], ["New Zealand", "Listed", "1949"],
 ["Japan", "Listed", "1949"], ["Thailand", "Listed", "1968"], ["United Arab Emirates", "Listed", "1968"],
 ["Turkey", "Listed", "1968"], ["Egypt", "Listed", "1949"], ["Morocco", "Listed", "1968"],
 ["Mexico", "Listed", "1926"], ["South Africa", "Listed", "1968"], ["India", "Listed", "1949"]]

def idp(img):
    return (
      P(f"Hiring a car abroad in 2027? This guide explains when UK drivers need an international driving permit (IDP), which type each popular destination uses, what it costs and what else to take, based on GOV.UK's {G('driving-abroad','driving abroad guidance')} (checked 31 December 2026). Rules change, so check GOV.UK and your hire company before you travel.")
      + BOX.format("An IDP costs <strong>£5.50</strong> and is sold in person at certain PayPoint shops. You <strong>do not need one in the EU, Switzerland, Norway, Iceland or Liechtenstein</strong> if you have a UK photocard licence. For many other countries, such as the USA, Japan, Australia and Thailand, GOV.UK lists the IDP type to get: 1926, 1949 or 1968.")
      + H("Do You Need an International Driving Permit?", 2)
      + P("It depends on the country and how long you stay. You must always carry your UK driving licence as well as any IDP. If you still have a paper licence, GOV.UK says to update it to a photocard or get an IDP.")
      + H("IDP Requirements by Country", 2)
      + P("'Listed' means GOV.UK lists an IDP type for that country. Where GOV.UK gives a specific note (for example a time limit), it is shown. Always confirm with your hire company too.")
      + TABLE(["Country", "IDP needed?", "IDP type"], IDP_ROWS)
      + H("How to Get an IDP", 2)
      + UL(["<strong>Cost:</strong> £5.50.", "<strong>Where:</strong> in person at certain shops with PayPoint.",
            "<strong>Who can apply:</strong> you must live in Great Britain or Northern Ireland, have a full UK driving licence and be 18 or over.",
            "<strong>How long it lasts:</strong> a 1926 or 1949 permit lasts 12 months; a 1968 permit lasts 3 years or until your UK licence expires, whichever is first.",
            "<strong>More than one country?</strong> You may need more than one type of IDP."])
      + img
      + H("What Else to Take When Driving Abroad", 2)
      + UL(["Your valid UK photocard driving licence.", "Your log book (V5C) and insurance certificate if you take your own car.",
            "A VE103 certificate if you take a hired or leased UK vehicle abroad.",
            "A licence check code if your hire company asks for your driving record: you can get one up to 21 days before your trip.",
            "Country-specific kit: GOV.UK notes many countries require a reflective jacket and warning triangle, and some European cities need emission stickers."])
      + H("Plan the Rest of Your Trip", 2)
      + P(f"Check your passport with our <a href=\"{W}uk-passport-fees/\">UK passport fees 2027</a> guide, plan time off with the <a href=\"{W}uk-bank-holidays-2027/\">UK bank holidays 2027</a>, and compare stays in our <a href=\"{W}hotels-com-vs-booking-com-the-complete-2027-comparison/\">Hotels.com vs Booking.com</a> guide.")
      + H("FAQs", 2)
      + QA("How much is an international driving permit in the UK?", "£5.50, bought in person at certain PayPoint shops.")
      + QA("Do I need an IDP to drive in Spain or France?", "No, GOV.UK says you do not need an IDP in Spain or France. Check whether your car hire company asks for one.")
      + QA("Do I need an IDP to drive in the USA?", "GOV.UK says to check with the individual state, and you may need both your licence and a 1949 IDP to hire a car in the US.")
      + QA("How long is an IDP valid?", "12 months for a 1926 or 1949 permit, and 3 years (or until your licence expires) for a 1968 permit.")
      + H("Final Thoughts", 2)
      + P("For Europe, a UK photocard licence is usually enough. For long-haul trips, check GOV.UK's country table, buy the right IDP at a PayPoint shop before you go, and confirm with your hire company."))

def hol(img):
    return (
      P(f"How much annual leave are you entitled to in 2027? This guide covers UK statutory holiday entitlement, part-time leave, bank holidays and carry-over rules, based on GOV.UK's {G('holiday-entitlement-rights','holiday entitlement guidance')} (checked 31 December 2026).")
      + BOX.format("Almost all UK workers are entitled to <strong>5.6 weeks' paid holiday a year</strong>. For someone working 5 days a week, that is <strong>at least 28 days</strong>, and employers <strong>can include bank holidays</strong> in that 28. Statutory paid holiday is capped at 28 days, even for people working 6 days a week.")
      + H("Statutory Holiday Entitlement 2027", 2)
      + TABLE(["Days worked per week", "Minimum paid leave (5.6 x days)"],
              [["5 days", "28 days"], ["4 days", "22.4 days"], ["3 days", "16.8 days"], ["2 days", "11.2 days"], ["1 day", "5.6 days"], ["6 days", "28 days (cap)"]])
      + P(f"These figures follow GOV.UK's 5.6-week rule for regular hours (for example 3 days x 5.6 = 16.8 days). Use the {G('calculate-your-holiday-entitlement','GOV.UK holiday entitlement calculator')} for your exact situation.")
      + H("Are Bank Holidays Included?", 2)
      + P(f"Bank holidays do not have to be given as paid leave. An employer can choose to include them in your 28 days. In England and Wales there are 8 bank holidays in 2027: see the dates in our <a href=\"{W}uk-bank-holidays-2027/\">UK bank holidays 2027</a> guide, which also shows how to turn 23 days of leave into 53 days off.")
      + img
      + H("Irregular Hours and Part-Year Workers", 2)
      + P("For leave years starting on or after 1 April 2024, irregular-hours and part-year workers build up holiday at 12.07% of the hours worked in each pay period, rounded up to the nearest hour if 0.5 or more. GOV.UK's example: 30 hours worked earns 4 hours of leave (30 x 12.07% = 3.621).")
      + H("Starting a Job Part Way Through the Year", 2)
      + P("You get part of the year's leave. Under an accrual system you build up one-twelfth of your leave each month: on 28 days a year, that is 7 days after 3 months (28 / 12 x 3).")
      + H("Can You Carry Over Annual Leave?", 2)
      + UL(["<strong>Your contract decides</strong> how many days you can carry over.", "If you get 28 days, you can carry over a maximum of 8 days.",
            "If you could not take leave because of parental leave, you can carry it over.",
            "If you were off sick, you can carry over up to 20 of 28 days (regular hours) or up to 28 days (irregular hours or part-year).",
            "You can carry over your whole entitlement if you were not given a reasonable chance to take it, or were not told you would lose it."])
      + H("Holiday Pay", 2)
      + P("You are entitled to a week's pay for each week of statutory leave. For regular hours and fixed pay that is your normal weekly pay; for shifts and irregular hours it is based on an average over the previous 52 weeks in which you were paid.")
      + H("FAQs", 2)
      + QA("How many days annual leave am I entitled to in the UK?", "At least 28 days if you work 5 days a week (5.6 weeks), which can include bank holidays.")
      + QA("How much holiday do part-time workers get?", "5.6 times the days worked per week, for example 16.8 days for a 3-day week.")
      + QA("Do bank holidays count as annual leave?", "They can. Employers may include bank holidays in the 28-day statutory minimum.")
      + QA("How much leave can I carry over?", "On 28 days' entitlement, up to 8 days, unless your contract allows more on top of the minimum or special rules apply.")
      + H("Final Thoughts", 2)
      + P("Check your contract for your leave year and whether bank holidays are included, then plan your 2027 breaks early. Contact Acas or your employer if you think your entitlement is not being met."))

def pub(s, b, slug, title, yt, yd, content, feat, excerpt):
    ex = s.get(f"{b}/wp-json/wp/v2/posts", params={"slug": slug, "status": "any", "context": "edit"}).json()
    r = s.post(f"{b}/wp-json/wp/v2/posts" + (f"/{ex[0]['id']}" if ex else ""), json={"title": title, "slug": slug, "content": content, "status": "publish", "categories": [12], "author": 2, "featured_media": feat, "excerpt": excerpt}, timeout=60)
    pid = r.json()["id"]; print(pid, r.status_code, r.json().get("link"))
    assert len(yt) <= 60, (yt, len(yt))
    print(" yoast", s.post(f"{b}/wp-json/wp-abilities/v1/abilities/yoast-seo/update-post-seo-data/run", json={"input": {"post_id": pid, "seo_title": yt, "meta_description": yd}}).status_code, len(yt), len(yd))
    return pid

def mimg(s, b, mid, alt):
    m = s.get(f"{b}/wp-json/wp/v2/media/{mid}").json(); md = m["media_details"]
    return image_block(mid, m["source_url"], alt, "", md["width"], md["height"])

if __name__ == "__main__":
    s, b = wp_session()
    pub(s, b, "international-driving-permit", "International Driving Permit (IDP) 2027: Which Countries Need One?",
        "International Driving Permit 2027: Countries, Cost £5.50",
        "Do you need an international driving permit? IDP rules by country from GOV.UK, the £5.50 cost, where to buy one and how long 1926, 1949 and 1968 permits last.",
        idp(mimg(s, b, 2339, "Planning a trip and booking travel on a laptop")), 2085, "IDP rules by country, cost and validity.")
    pub(s, b, "uk-holiday-entitlement", "UK Holiday Entitlement 2027: How Many Days Annual Leave Do You Get?",
        "UK Holiday Entitlement 2027: 28 Days, Part-Time & Carry Over",
        "UK workers get 5.6 weeks' paid holiday: 28 days on a 5-day week, 16.8 days on 3 days. Bank holidays, part-time leave and carry-over rules from GOV.UK.",
        hol(mimg(s, b, 2298, "Planning time off and checking a booking on a phone")), 2090, "Statutory leave, part-time and carry-over rules.")
