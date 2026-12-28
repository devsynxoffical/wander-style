"""2026-12-28: Nike post 2105, add per-model 'worth buying on sale?' H3 blocks for the model queries GSC shows (Dec 14-28)."""
import os, sys, re, json, datetime
sys.path.insert(0, os.path.dirname(__file__))
from common import wp_session
from publish_tr_dunelm import H, P

M = [
 ("Nike Air Max 90", "One of the most often discounted Air Max models, because Nike releases many general colourways each season. Older colours regularly appear in the Nike.com sale section and at other retailers. Worth buying on sale; skip the launch price unless you want a specific new colour."),
 ("Nike Air Max 1", "Core colourways are restocked often, so discounts on earlier colours are common. Special collaborations rarely drop. Worth it on sale if you like a general-release colourway."),
 ("Nike Air Max Plus", "Bold seasonal colours are frequently marked down, while the most popular black and white pairs hold their price longer. Good value in sales if your size is still available."),
 ("Nike Air Max Dn and Dn8", "Newer Air Max lines. Fresh colourways usually sell at full price at first, and earlier ones are more likely to be reduced later. Compare Nike.com with other retailers, as discounts on these often differ between stores."),
 ("Nike Air Max 95 and 97", "Both see regular markdowns on older colourways. Limited releases rarely drop. Worth buying on sale for everyday pairs."),
 ("Nike Air Force 1", "Core white and black pairs are rarely discounted much because they sell year round. Seasonal colours and special materials go on sale more often. As a gift, the classic white pair is a safe choice even at full price."),
 ("Nike Dunk Low and Dunk High", "General-release Dunks are often reduced, especially Dunk High colourways. Hyped pairs rarely reach the sale section. Check the colourway name, as the same model can be full price in one colour and discounted in another."),
 ("Nike Blazer", "A frequently discounted lifestyle line, especially the Blazer Mid '77 in seasonal colours. A good pick for a sale."),
 ("Nike Cortez", "Classic colours sell steadily, while seasonal ones are often reduced. Worth it on sale if you like the slim, retro fit."),
 ("Air Jordan retros (for example 11 and 12)", "Retro Jordans are rarely discounted at launch and are usually excluded from promo codes. Newer performance Jordans (such as the latest numbered models) are more likely to be reduced later in their run."),
 ("Nike A'One and A'Two", "Signature basketball shoes are rarely reduced at launch. Earlier colourways become more likely to drop after a few months on sale."),
 ("Nike ACG (Moc, Mountain Fly, Air Mada, Lowcate)", "ACG outdoor shoes are seasonal, so end-of-autumn and winter sales are the best time to look. Check sizing reviews, as some ACG models fit differently from Nike's running shoes."),
]
BLOCK = (H("Nike Models: Which Are Worth Buying on Sale?", 2)
  + P("Google shows this page for questions about specific Nike shoes, so here is a model-by-model guide. It describes how these lines are usually discounted, not current prices, which change daily. Before you buy, check the price on Nike.com and at two other retailers, and compare delivery and return terms.")
  + "".join(H(n, 3) + P(t) for n, t in M)
  + P("<strong>Nike.com or another retailer?</strong> Nike.com has the widest size range, member offers and Nike's own returns. Other retailers sometimes reduce the same shoe further, mainly on older colours. The cheapest option is the one with the lowest total after delivery and any return cost."))

if __name__ == "__main__":
    s, b = wp_session()
    r = s.get(f"{b}/wp-json/wp/v2/posts/2105", params={"context": "edit"}).json()
    raw = r["content"]["raw"]
    snap = os.path.join(os.path.dirname(__file__), "..", "data", "snapshots", datetime.date.today().isoformat())
    os.makedirs(snap, exist_ok=True); json.dump({"id": 2105, "raw": raw}, open(os.path.join(snap, "2105.json"), "w"))
    if "Nike Models: Which Are Worth Buying on Sale?" in raw: print("already"); sys.exit()
    m = re.search(r'<!-- wp:heading[^>]*-->\s*<h[23][^>]*>How to Spot a Real Nike Deal', raw)
    assert m, "anchor not found"
    raw = raw[:m.start()] + BLOCK + "\n\n" + raw[m.start():]
    u = s.post(f"{b}/wp-json/wp/v2/posts/2105", json={"content": raw}, timeout=60)
    print("nike", u.status_code)
