"""Remove the in-content H1 from posts whose Elementor single template already prints the title as H1.
Only touches posts not built with Elementor, and only the first <h1>. Dry run unless --apply.
Originals are in data/snapshots/<date>/posts.json."""
import re, sys
from common import wp_get_all, wp_session
s, base = wp_session()
apply = "--apply" in sys.argv
H1 = re.compile(r"\s*<h1[^>]*>.*?</h1>\s*", re.S)
for p in wp_get_all(s, base, "posts", {"context": "edit"}):
    raw = p["content"]["raw"]
    if p["meta"].get("_elementor_edit_mode") == "builder" or "<h1" not in raw:
        continue
    m = H1.search(raw)
    new = raw[:m.start()] + "\n" + raw[m.end():]
    print(("APPLY " if apply else "DRY ") + str(p["id"]), re.sub("<[^>]+>", "", m.group(0)).strip()[:70])
    if apply:
        r = s.post(f"{base}/wp-json/wp/v2/posts/{p['id']}", json={"content": new}, timeout=60)
        print("   ", r.status_code, "<h1" in r.json()["content"]["raw"])
