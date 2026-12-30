"""Daily run 2026-12-30: inbound links to /uk-bank-holidays-2027/."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from daily_2026_12_26 import add_link
U = "https://wanderandstyles.com/uk-bank-holidays-2027/"
if __name__ == "__main__":
    ids = [int(x) for x in sys.argv[1:]]
    add_link(2320, r"FAQs", f'<p>Planning time off for a trip? See the <a href="{U}">UK bank holidays 2027</a> dates and leave planner.</p>')
    add_link(ids[0], r"Frequently Asked Questions", f'<p>Booking a long weekend? Check the <a href="{U}">UK bank holidays 2027</a> first, with a plan to turn 23 days of leave into 53 days off.</p>')
    add_link(ids[1], r"FAQ|Final Thoughts", f'<p>Many sales line up with long weekends: see the <a href="{U}">UK bank holidays 2027</a> dates.</p>')
# Also run on 2026-12-30: links into /uk-passport-fees/ from 2346 (before "Bank Holiday Sales in 2027") and 2087 (before FAQs).
