"""Daily run 2026-12-25: jackets post (striking distance 'best men's casual jackets') + Hoka vs Brooks rewrite."""
import sys, re
from common import wp_session
from publish_tr_dunelm import H, P, UL, TABLE, QA, BOX

def jackets(raw):
    if "ws-quick-answer" in raw: return None
    box = BOX.format("The best casual jackets for men are a denim jacket, a bomber, a field jacket and a Harrington for everyday wear, a leather jacket for evenings, and a wool overcoat or puffer for winter. Start with one versatile piece in a neutral colour such as navy, olive, black or tan.")
    i = raw.find("<!-- /wp:paragraph -->") + len("<!-- /wp:paragraph -->\n\n")
    raw = raw[:i] + box + raw[i:]
    table = (H("Best Men's Casual Jackets by Occasion", 2)
      + TABLE(["Occasion", "Best casual jacket", "Wear it with"], [
          ["Weekend and errands", "Denim jacket or bomber", "T-shirt, chinos or jeans, trainers"],
          ["Office casual", "Harrington or field jacket", "Oxford shirt, chinos, loafers or clean trainers"],
          ["Evening out", "Leather jacket", "Dark jeans, knitwear, boots"],
          ["Travel", "Field jacket", "Layers underneath, comfortable trousers"],
          ["Cold weather", "Wool overcoat or puffer", "Knitwear, scarf, boots"]]))
    anchor = '<!-- wp:heading -->\n<h2 class="wp-block-heading"><strong>How to Choose the Right Jacket</strong></h2>'
    faq = (H("FAQs", 2)
      + QA("What is the most versatile casual jacket for men?", "A navy or olive field jacket, or a classic denim jacket. Both work with jeans and chinos and can be layered in colder months.")
      + QA("What casual jacket goes with everything?", "A dark denim jacket or a black or navy bomber. Neutral colours are the easiest to match.")
      + QA("Which men's jackets never go out of style?", "The denim jacket, leather jacket, bomber, field jacket, Harrington, wool overcoat and puffer have all stayed popular for decades.")
      + QA("How many jackets does a man need?", "Three covers most needs: a light casual jacket (denim or bomber), a smarter layer (Harrington or field jacket) and a warm winter coat."))
    fin = '<!-- wp:heading -->\n<h2 class="wp-block-heading"><strong>Final Thoughts</strong></h2>'
    assert raw.count(anchor) == 1 and raw.count(fin) == 1
    return raw.replace(anchor, table + anchor).replace(fin, faq + fin)

STAND = ('<h2>Hoka vs Brooks for Standing All Day</h2>\n'
 '<div class="ws-quick-answer" style="border-left:4px solid #7b3fa0;background:#f7f3fa;padding:16px 20px;margin:20px 0;"><strong>Quick answer:</strong> For standing all day, Hoka is usually the better pick if you want maximum cushioning, especially the Bondi. Brooks is the better pick if you need more support or have flat feet, especially the Adrenaline GTS or the cushioned Glycerin.</div>\n'
 '<ul>\n<li><strong>Hoka Bondi:</strong> Hoka\'s most cushioned everyday shoe, popular with nurses, retail and warehouse workers who stand for long shifts.</li>\n'
 '<li><strong>Hoka Clifton:</strong> lighter than the Bondi with plenty of cushioning, a good all-round choice for walking and standing.</li>\n'
 '<li><strong>Brooks Glycerin:</strong> Brooks\' softest neutral shoe, with a slightly roomier fit than most Hoka models.</li>\n'
 '<li><strong>Brooks Adrenaline GTS:</strong> a stability shoe with guide rails, a good choice if your feet roll inward (overpronation) or you have flat feet.</li>\n</ul>\n'
 '<p>Tips for long shifts: choose a size with a thumb\'s width of space at the toe, replace shoes when the midsole starts to feel flat, and rotate two pairs if you can. If you have ongoing foot or back pain, ask a podiatrist about support or insoles.</p>\n\n<hr />\n\n')

PRICE = ('<h2>Price Comparison</h2>\n'
 '<table>\n<thead>\n<tr><th>Popular model</th><th>Type</th><th>Typical full price</th></tr>\n</thead>\n<tbody>\n'
 '<tr><td>Hoka Clifton 10</td><td>Neutral, cushioned</td><td>about $145 to $155</td></tr>\n'
 '<tr><td>Hoka Bondi 9</td><td>Neutral, max cushion</td><td>about $170 to $175</td></tr>\n'
 '<tr><td>Brooks Ghost 17</td><td>Neutral, everyday</td><td>about $150</td></tr>\n'
 '<tr><td>Brooks Glycerin 22</td><td>Neutral, max cushion</td><td>about $165</td></tr>\n'
 '<tr><td>Brooks Adrenaline GTS 25</td><td>Stability</td><td>about $155</td></tr>\n'
 '</tbody>\n</table>\n'
 '<p>Prices are typical full prices at major US running retailers in December 2026. Older colours and previous versions are often $30 to $50 cheaper. Overall, Brooks\' core models cost slightly less than Hoka\'s.</p>\n')

def hoka(raw):
    if "Hoka vs Brooks for Standing All Day" in raw: return None
    # heading hierarchy: Brooks sub-sections and Overall Winner are H3
    raw = re.sub(r'<h2>((?:About Brooks|Brooks (?:Comfort|Cushioning|Durability|Performance|Fit|Stability|Pros)))</h2>', r'<h3>\1</h3>', raw)
    raw = raw.replace('<h2>Overall Winner: <strong>Hoka</strong> 🏆</h2>', '<h3>Overall Winner: Hoka</h3>')
    # emoji lists to real lists
    def lists(m):
        items = [x.strip()[1:].strip() for x in m.group(0).strip().split("\n") if x.strip()]
        return "\n<ul>\n" + "".join(f"<li>{x}</li>\n" for x in items) + "</ul>\n"
    raw = re.sub(r'(?:\n[✅❌][^\n]+\n?)+', lists, raw)
    raw = raw.replace("🏆 ", "").replace("🏆", "")
    # price section
    i = raw.find('<h2>Price Comparison</h2>'); j = raw.find('<h3>Price Winner</h3>')
    assert 0 < i < j
    raw = raw[:i] + PRICE + raw[j:]
    raw = raw.replace(PRICE, STAND + PRICE)
    raw = raw.replace("Brooks typically lasts longer and often reaches 500+ miles before replacement.",
                      "Most running shoes from either brand last roughly 300 to 500 miles. Brooks is often reported to hold up a little longer because its foams are firmer.")
    return raw

def main(apply):
    s, b = wp_session()
    for pid, fn, title, desc in (
        (332, jackets, "Best Casual Jackets for Men: 7 Classic Styles",
         "The best casual jackets for men that never go out of style: denim, leather, bomber, field, Harrington, overcoat and puffer, and when to wear each."),
        (382, hoka, "Hoka vs Brooks: Which Is Better for Running and Standing?",
         "Hoka vs Brooks compared on cushioning, support, durability and price, plus which is better for standing all day, walking and running.")):
        raw = s.get(f"{b}/wp-json/wp/v2/posts/{pid}", params={"context": "edit"}).json()["content"]["raw"]
        new = fn(raw)
        if new is None: print(pid, "already done"); continue
        print(pid, "+", len(new) - len(raw), "chars; emoji left:", sum(new.count(e) for e in "✅❌🏆"), "| title", len(title), "desc", len(desc))
        if apply:
            print(" content", s.post(f"{b}/wp-json/wp/v2/posts/{pid}", json={"content": new}, timeout=60).status_code)
            print(" yoast", s.post(f"{b}/wp-json/wp-abilities/v1/abilities/yoast-seo/update-post-seo-data/run",
                  json={"input": {"post_id": pid, "seo_title": title, "meta_description": desc}}, timeout=60).status_code)

if __name__ == "__main__":
    main("--apply" in sys.argv)
