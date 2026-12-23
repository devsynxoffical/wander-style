"""Content clean-up and AEO answer boxes. Dry run unless --apply.

1. Remove writer placeholders like [Add your own ...] left in published posts.
2. Turn bare citation chips (<a>feefo</a><a>feefo</a>) into one "(source: Feefo)" link.
3. Add the missing space after a full stop between sentences (text only, not URLs).
4. Insert a "Quick answer" box before the first main section of key posts.
Originals: data/snapshots/<date>/posts.json
"""
import re
import sys

from common import wp_get_all, wp_session

QUICK = {
    1908: "Yes. MandM Direct is a legitimate UK discount retailer based in Leominster, Herefordshire, with a Trustpilot score of 4.5 out of 5 from over 115,000 reviews. Delivery and customer service are well rated. The main downsides are return postage costs and sizing that varies between brands. Our rating: 4.4 out of 5.",
    359: "Samsonite is the better choice for durability, features and warranty, so it suits frequent and international travellers. NOBL Travel wins on price and suits occasional travellers who want modern, stylish luggage for less. On design, it is a tie.",
    382: "Choose Hoka if you want maximum cushioning and comfort. Choose Brooks if you care most about durability, support and overall value. For beginners, the Hoka Clifton and the Brooks Ghost are both excellent first picks.",
    2176: "A Texas Roadhouse family meal includes a protein, a salad, two large sides, rolls and cinnamon butter, with enough food for three to five people and often leftovers. It is good value for groups. If you are eating alone or want the full restaurant experience, a dine-in deal like Early Dine may suit you better.",
    2105: "Yes, if you shop with a plan. The best Nike Black Friday value is in older Air Max colorways, running shoes and seasonal apparel, not the newest releases. Pick your model and size early, check the price history and compare sellers before you buy.",
}
BOX = ('<div class="ws-quick-answer" style="border-left:4px solid #5b2a86;background:#f7f3fa;'
       'padding:16px 20px;margin:24px 0;border-radius:4px;"><p style="margin:0;"><strong>Quick answer:</strong> {}</p></div>\n')

PLACEHOLDER = re.compile(r"(<p[^>]*>\s*)?\[(?:Add|Insert)[^\]]*\](\s*</p>)?", re.I)
CHIPS = re.compile(r"\s*((?:<a [^>]*href=\"([^\"]+)\"[^>]*>\s*(feefo|trustpilot)\s*</a>\s*)+)", re.I)
SPACE = re.compile(r"(?<=[a-z])\.(?=[A-Z][a-z])")
FIRST_SECTION = re.compile(r"(?:<!-- wp:heading[^>]*-->\s*)?<h[23][^>]*>(?!\s*(?:<[^>]+>\s*)*Introduction)", re.I)


def fix_text_nodes(html):
    parts = re.split(r"(<[^>]+>)", html)
    return "".join(p if p.startswith("<") else SPACE.sub(". ", p) for p in parts)


def transform(pid, raw):
    notes = []
    new, n = PLACEHOLDER.subn("", raw)
    if n:
        notes.append(f"placeholders:{n}")

    def chip(m):
        url, name = m.group(2), m.group(3).capitalize()
        return f' (source: <a href="{url}" target="_blank" rel="noopener nofollow">{name}</a>)'
    new, n = CHIPS.subn(chip, new)
    if n:
        notes.append(f"citations:{n}")
    before = new
    new = fix_text_nodes(new)
    if new != before:
        notes.append("spacing")
    if pid in QUICK and "ws-quick-answer" not in new:
        m = FIRST_SECTION.search(new, 50)
        if m:
            box = BOX.format(QUICK[pid])
            if "<!-- wp:" in new:
                box = "<!-- wp:html -->\n" + box + "<!-- /wp:html -->\n\n"
            new = new[:m.start()] + box + new[m.start():]
            notes.append("quick-answer")
    return new, notes


def main():
    apply = "--apply" in sys.argv
    s, base = wp_session()
    for p in wp_get_all(s, base, "posts", {"context": "edit"}):
        if p["meta"].get("_elementor_edit_mode") == "builder":
            continue
        new, notes = transform(p["id"], p["content"]["raw"])
        if not notes:
            continue
        print(("APPLY " if apply else "DRY ") + str(p["id"]), p["slug"][:45], notes)
        if apply:
            r = s.post(f"{base}/wp-json/wp/v2/posts/{p['id']}", json={"content": new}, timeout=60)
            print("   ", r.status_code)


if __name__ == "__main__":
    main()
