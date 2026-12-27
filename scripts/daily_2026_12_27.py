"""Daily run 2026-12-27: Hostelworld title for its real queries, links into the new airline guides."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import wp_session
from daily_2026_12_26 import add_link, yoast  # reuse helpers (snapshots go to that run's folder name pattern)

yoast(2181, "Hostelworld Review: Is Hostelworld Legit and Reliable?",
      "Is Hostelworld legit and reliable? How the deposit and fees work, cancellation rules, pros and cons, and tips to book hostels safely and save money.")
A = "https://wanderandstyles.com/american-airlines-personal-item-size/"
D = "https://wanderandstyles.com/delta-personal-item-size/"
J = "https://wanderandstyles.com/jetblue-personal-item-size/"
para = (f'<p>Check your airline\'s size limits before you pack: see our guides to the <a href="{A}">American Airlines personal item size</a>, '
        f'<a href="{D}">Delta personal item size</a> and <a href="{J}">JetBlue personal item size</a>.</p>')
add_link(2253, r"FAQ|Final Thoughts|Verdict", para)
add_link(359, r"<b>Final Verdict", para)
