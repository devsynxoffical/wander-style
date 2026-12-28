"""Daily run 2026-12-28: CTR titles on page-1 pages with 0 clicks, links into the airline hub."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from daily_2026_12_26 import add_link, yoast

if __name__ == "__main__":
    # NOBL vs Samsonite: position 6.5, 160 impressions, 0 clicks (Dec 21-27)
    yoast(359, "NOBL vs Samsonite: Which Luggage Lasts Longer? (2027)",
          "NOBL vs Samsonite compared on durability, warranty, weight and price, with a clear winner in each round. See which carry-on is worth buying in 2027.")
    # Summit Racing review: position 6.5, 58 impressions, 0 clicks
    yoast(434, "Summit Racing Review 2027: Is It Legit? Pros, Cons, Shipping",
          "Is Summit Racing legit? Our 2027 review covers prices, shipping speed, returns and customer service complaints, with pros, cons and who it suits best.")
    H = "https://wanderandstyles.com/personal-item-size-by-airline/"
    add_link(2181, r"FAQ|Final Thoughts|Conclusion|Verdict",
             f'<p>Flying to your hostel? Check the <a href="{H}">personal item size by airline</a> chart before you pack.</p>')
