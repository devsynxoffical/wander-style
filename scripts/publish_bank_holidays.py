"""2026-12-30: UK bank holidays 2027 + leave planner. Dates from https://www.gov.uk/bank-holidays.json (fetched 2026-12-30); weekdays computed."""
import os, sys, json, datetime, urllib.request
sys.path.insert(0, os.path.dirname(__file__))
from common import wp_session
from publish_tr_dunelm import H, P, UL, TABLE, QA, BOX
from add_images import image_block

W = "https://wanderandstyles.com/"
SRC = '<a href="https://www.gov.uk/bank-holidays" rel="nofollow noopener" target="_blank">GOV.UK bank holidays page</a>'
data = json.load(urllib.request.urlopen("https://www.gov.uk/bank-holidays.json"))
def rows(k):
    out = []
    for e in data[k]["events"]:
        if e["date"].startswith("2027"):
            d = datetime.date.fromisoformat(e["date"])
            t = e["title"].replace("\u2019", "'")
            if e.get("notes"): t += f" ({e['notes'].lower()})"
            out.append([d.strftime("%A %-d %B 2027"), t])
    return out
d = lambda s: datetime.date.fromisoformat(s)
fmt = lambda s: d(s).strftime("%a %-d %b")
PLANS = [  # (holiday, leave days to book, first day off, last day off, leave count)
 ("Easter", "Mon 22 to Thu 25 Mar and Tue 30 Mar to Fri 2 Apr", "2027-03-20", "2027-04-04", 8),
 ("Early May", "Tue 4 to Fri 7 May", "2027-05-01", "2027-05-09", 4),
 ("Spring bank holiday", "Tue 1 to Fri 4 June", "2027-05-29", "2027-06-06", 4),
 ("Summer bank holiday", "Tue 31 Aug to Fri 3 Sep", "2027-08-28", "2027-09-05", 4),
 ("Christmas and New Year", "Wed 29 to Fri 31 Dec", "2027-12-25", "2028-01-03", 3)]
plan_rows, tot_leave, tot_off = [], 0, 0
for name, book, a, b, n in PLANS:
    off = (d(b) - d(a)).days + 1; tot_leave += n; tot_off += off
    plan_rows.append([name, book, f"{n}", f"{fmt(a)} to {fmt(b)} ({off} days)"])
assert d("2027-12-25").weekday() == 5 and d("2028-01-03").weekday() == 0

def body(feat_url, img):
    return (
      P(f"Planning trips, long weekends or time off in 2027? Here are all the UK bank holidays for 2027 in England and Wales, Scotland and Northern Ireland, taken from the official {SRC}, plus a simple plan to turn {tot_leave} days of annual leave into {tot_off} days off.")
      + BOX.format(f"England and Wales have <strong>8 bank holidays in 2027</strong>. The first is New Year's Day on Friday 1 January, Easter falls on <strong>Good Friday 26 March and Easter Monday 29 March</strong>, and because Christmas Day and Boxing Day fall on a weekend, the substitute days are <strong>Monday 27 and Tuesday 28 December</strong>. Scotland has 9 and Northern Ireland 10.")
      + H("UK Bank Holidays 2027: England and Wales", 2) + TABLE(["Date", "Bank holiday"], rows("england-and-wales"))
      + H("Scotland Bank Holidays 2027", 2)
      + P("Scotland has 2nd January and St Andrew's Day, has its summer bank holiday on the first Monday of August, and does not have Easter Monday as a bank holiday.")
      + TABLE(["Date", "Bank holiday"], rows("scotland"))
      + H("Northern Ireland Bank Holidays 2027", 2)
      + P("Northern Ireland adds St Patrick's Day and the Battle of the Boyne holiday to the England and Wales list.")
      + TABLE(["Date", "Bank holiday"], rows("northern-ireland"))
      + H(f"How to Turn {tot_leave} Days of Leave into {tot_off} Days Off in 2027", 2)
      + P("This plan is for England and Wales and assumes a Monday to Friday working week. Check your own employer's leave rules and how your contract treats bank holidays.")
      + img
      + TABLE(["Holiday", "Book these days", "Leave used", "Time off"], plan_rows)
      + UL(["<strong>Easter is the best value:</strong> two bank holidays mean 8 days of leave gives you 16 days off in a row.",
            "<strong>Christmas 2027 is cheap:</strong> with Christmas on a Saturday, the substitute days fall on Monday and Tuesday, and New Year's Day 2028 is moved to Monday 3 January. Three days of leave covers the whole break.",
            "<strong>In Scotland,</strong> the summer bank holiday is Monday 2 August, so book Tuesday 3 to Friday 6 August for 9 days off from Saturday 31 July."])
      + H("Planning a Trip Around a Bank Holiday", 2)
      + UL(["<strong>Book early:</strong> flights and hotels for Easter and the late May and August weekends are in high demand, so prices usually rise closer to the date.",
            f"<strong>Pack light to save on fees:</strong> check our <a href=\"{W}personal-item-size-by-airline/\">personal item size by airline</a> chart before you fly.",
            f"<strong>Compare where you book:</strong> see our <a href=\"{W}hotels-com-vs-booking-com-the-complete-2027-comparison/\">Hotels.com vs Booking.com comparison</a> and, for budget trips, our <a href=\"{W}hostelworld-review/\">Hostelworld review</a>.",
            "<strong>Consider travelling midweek:</strong> leaving on the Tuesday after a bank holiday weekend is often quieter than the Friday before."])
      + H("Bank Holiday Sales in 2027", 2)
      + P(f"Many UK retailers run sales over bank holiday weekends, especially at Easter and in late May and August. Our <a href=\"{W}dunelm-sale-dates/\">Dunelm sale dates</a> guide covers when the home store usually discounts.")
      + H("FAQs", 2)
      + QA("How many bank holidays are there in 2027?", "8 in England and Wales, 9 in Scotland and 10 in Northern Ireland, according to GOV.UK.")
      + QA("When is Easter 2027 in the UK?", "Good Friday is 26 March 2027 and Easter Monday is 29 March 2027. Easter Monday is not a bank holiday in Scotland.")
      + QA("When are the May bank holidays in 2027?", "The early May bank holiday is Monday 3 May and the spring bank holiday is Monday 31 May 2027.")
      + QA("When is the August bank holiday 2027?", "Monday 30 August 2027 in England, Wales and Northern Ireland, and Monday 2 August 2027 in Scotland.")
      + QA("Why are the Christmas 2027 bank holidays on 27 and 28 December?", "Christmas Day and Boxing Day 2027 fall on a Saturday and Sunday, so the bank holidays move to the following Monday and Tuesday.")
      + H("Final Thoughts", 2)
      + P("Put the 2027 dates in your calendar now and book leave early, especially around Easter. With a little planning, a modest leave allowance can give you several long breaks across the year."))

if __name__ == "__main__":
    s, b = wp_session()
    m = s.get(f"{b}/wp-json/wp/v2/media/2274").json(); md = m["media_details"]
    img = image_block(2274, m["source_url"], "Suitcase in an airport terminal for a bank holiday trip", "", md["width"], md["height"])
    slug = "uk-bank-holidays-2027"
    ex = s.get(f"{b}/wp-json/wp/v2/posts", params={"slug": slug, "status": "any", "context": "edit"}).json()
    data_ = {"title": "UK Bank Holidays 2027: All Dates and How to Get 53 Days Off", "slug": slug, "content": body(None, img),
             "status": "publish", "categories": [12], "author": 2, "featured_media": 2084,
             "excerpt": "All 2027 dates plus a leave planner."}
    r = s.post(f"{b}/wp-json/wp/v2/posts" + (f"/{ex[0]['id']}" if ex else ""), json=data_, timeout=60)
    pid = r.json()["id"]; print(pid, r.status_code, r.json().get("link"), tot_leave, tot_off)
    yt = "UK Bank Holidays 2027: Dates + How to Get 53 Days Off"
    yd = "All UK bank holidays 2027 for England, Wales, Scotland and NI from GOV.UK, plus how to turn 23 days of annual leave into 53 days off. Easter: 26 and 29 March."
    assert len(yt) <= 60
    r = s.post(f"{b}/wp-json/wp-abilities/v1/abilities/yoast-seo/update-post-seo-data/run", json={"input": {"post_id": pid, "seo_title": yt, "meta_description": yd}})
    print("yoast", r.status_code, len(yt), len(yd))
