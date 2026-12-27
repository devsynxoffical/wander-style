"""Daily run 2026-12-26: Texas Roadhouse CTR title, internal links into page-2 posts."""
import os, re, sys, json
sys.path.insert(0, os.path.dirname(__file__))
from common import wp_session

s, b = wp_session()
import datetime
SNAP = os.path.join(os.path.dirname(__file__), "..", "data", "snapshots", datetime.date.today().isoformat())
os.makedirs(SNAP, exist_ok=True)

def yoast(pid, title, desc):
    r = s.post(f"{b}/wp-json/wp-abilities/v1/abilities/yoast-seo/update-post-seo-data/run",
               json={"input": {"post_id": pid, "seo_title": title, "meta_description": desc}}, timeout=60)
    print("yoast", pid, r.status_code, len(title), len(desc))

def add_link(pid, before_heading_regex, para_html):
    raw = s.get(f"{b}/wp-json/wp/v2/posts/{pid}", params={"context": "edit"}).json()["content"]["raw"]
    open(os.path.join(SNAP, f"{pid}.html"), "w").write(raw)
    if para_html.split('href="')[1].split('"')[0] in raw:
        print(pid, "link already present"); return
    block = para_html if "<!-- wp:" not in raw else f"<!-- wp:paragraph -->\n{para_html}\n<!-- /wp:paragraph -->\n\n"
    m = None
    for m in re.finditer(r'(<!-- wp:heading[^>]*-->\s*)?<h[23][^>]*>(?:<strong>)?\s*(' + before_heading_regex + r')', raw, re.I):
        break
    if not m:
        print(pid, "heading not found"); return
    raw = raw[:m.start()] + block + raw[m.start():]
    r = s.post(f"{b}/wp-json/wp/v2/posts/{pid}", json={"content": raw}, timeout=60)
    print("link", pid, r.status_code)

if __name__ == "__main__":
    # 1. Texas Roadhouse: position 9.7, 142 impressions, 0 clicks for "texas roadhouse family meal"
    yoast(2176, "Texas Roadhouse Family Meal Prices 2027: What's Included",
          "Texas Roadhouse family meals cost about $29.99 to $69.99 and feed around 4: protein, salad, 2 sides, rolls and cinnamon butter. Full menu and Early Dine.")

    J = "https://wanderandstyles.com/the-best-classic-jackets-for-men-that-never-go-out-of-style/"
    T = "https://wanderandstyles.com/texas-roadhouse-family-meals/"
    # 2. Internal links into the jackets guide (position 12.7 for "best men's casual jackets")
    add_link(323, r"Final Thoughts|Conclusion|FAQ",
      f'<p>Outerwear is the piece that ties a capsule wardrobe together. See our guide to the <a href="{J}">best casual jackets for men</a> for the seven styles worth owning.</p>')
    add_link(320, r"Final Thoughts|Conclusion|FAQ",
      f'<p>If you are adding just one jacket this year, start with our list of the <a href="{J}">best men\'s casual jackets</a>, from denim and bomber to field jackets.</p>')
    add_link(422, r"Final Thoughts|Conclusion|FAQ",
      f'<p>For men, the easiest winter upgrade is a classic jacket. Our guide to the <a href="{J}">best casual jackets for men</a> covers wool coats, field jackets and leather.</p>')
    # 3. Internal link into Texas Roadhouse from the Panda Express guide
    add_link(2184, r"FAQ|Final Thoughts",
      f'<p>Feeding a bigger group on a budget? Compare these prices with <a href="{T}">Texas Roadhouse family meals</a>, which cost about $29.99 to $69.99 and feed around four.</p>')
