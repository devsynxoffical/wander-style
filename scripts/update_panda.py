"""2026-12-24: Panda Express post 2184 - in-store vs delivery prices, Family Meal section, FAQ, SEO title."""
import sys
from common import wp_session
from publish_tr_dunelm import H, P, UL, TABLE, QA, BOX

OLD_TABLE_START = '<figure class="wp-block-table"><table class="has-fixed-layout"><thead><tr><th>Meal</th><th>Approx. Price Range</th>'
NEW_TABLE = TABLE(["Meal", "In restaurant (typical)", "Delivery apps (typical)"], [
    ["Bowl (1 side + 1 entr&eacute;e)", "$8.50 to $9.60", "$10 to $11"],
    ["Plate (1 side + 2 entr&eacute;es)", "$10.30 to $11.60", "$12.60 to $13.50"],
    ["Bigger Plate (1 side + 3 entr&eacute;es)", "$12.50 to $13.50", "$15 to $15.75"],
    ["Family Meal", "about $45 (range $35 to $55)", "$49 to $53 or more"],
    ["Panda Cub Kids Meal", "about $8.50", "higher on apps"],
    ["Party bundle (12 to 16 people)", "about $140 to $150", "not always available"]])
FAMILY = (H("Panda Express Family Meal: What You Get and Price")
  + BOX.format("A Panda Express Family Meal includes 3 large entr&eacute;es and 2 large sides and feeds about 3 to 5 people. It usually costs around $45 in the restaurant, with most locations between $35 and $55, and more on delivery apps.")
  + UL(["<strong>What is included:</strong> 3 large entr&eacute;es of your choice and 2 large sides (chow mein, fried rice, white or brown steamed rice, or super greens).",
        "<strong>How many it feeds:</strong> about 3 to 5 people, often with leftovers.",
        "<strong>Premium entr&eacute;es:</strong> dishes such as Honey Walnut Shrimp cost extra per large portion.",
        "<strong>Value:</strong> for 4 people it works out cheaper per person than 4 separate plates.",
        "<strong>How to order:</strong> in the restaurant, on the Panda Express app or website for pickup, or through delivery apps."]))
FAQ = QA("How much is a Panda Express family meal?", "Most Panda Express family meals cost about $45 in the restaurant, with prices from roughly $35 to $55 depending on the location. Delivery apps usually charge more.")

def main(apply):
    s, b = wp_session()
    raw = s.get(f"{b}/wp-json/wp/v2/posts/2184", params={"context": "edit"}).json()["content"]["raw"]
    if "Panda Express Family Meal: What You Get and Price" in raw:
        print("already done"); return
    i = raw.find(OLD_TABLE_START); i = raw.rfind("<!-- wp:table -->", 0, i); j = raw.find("<!-- /wp:table -->", i) + len("<!-- /wp:table -->\n\n")
    assert i > 0 and j > i
    new = raw[:i] + NEW_TABLE + raw[j:]
    ent = '<!-- wp:heading {"level":3} -->\n<h3 class="wp-block-heading">Panda Express Entrées</h3>'
    fin = '<!-- wp:heading {"level":3} -->\n<h3 class="wp-block-heading">Final Thoughts</h3>'
    assert new.count(ent) == 1 and new.count(fin) == 1
    new = new.replace(ent, FAMILY + ent).replace(fin, FAQ + fin)
    new = new.replace("A plate typically costs between $12.60 and $13.50, though prices vary by location and are often higher on delivery apps.",
                      "A plate typically costs about $10.30 to $11.60 in the restaurant and $12.60 to $13.50 on delivery apps. Prices vary by location.")
    print("+", len(new) - len(raw), "chars")
    if apply:
        print("content", s.post(f"{b}/wp-json/wp/v2/posts/2184", json={"content": new}, timeout=60).status_code)
        r = s.post(f"{b}/wp-json/wp-abilities/v1/abilities/yoast-seo/update-post-seo-data/run", json={"input": {"post_id": 2184,
            "seo_title": "Panda Express Menu With Prices & Family Meal Guide",
            "meta_description": "Panda Express menu with prices: bowl, plate, bigger plate and family meal costs in the restaurant vs delivery apps, plus the best combos."}}, timeout=60)
        print("yoast", r.status_code)

if __name__ == "__main__":
    main("--apply" in sys.argv)
