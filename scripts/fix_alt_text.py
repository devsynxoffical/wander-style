"""Fill empty media alt text from descriptive file titles, or from the parent post's title
when the file name is generic. Skips unattached generic images. Dry run unless --apply."""
import html, json, re, sys
from common import wp_get_all, wp_session
s, base = wp_session()
apply = "--apply" in sys.argv
GENERIC = re.compile(r"placeholder|web_photo_editor|chatgpt|^img[_-]?\d|screenshot|^image\d*$|^dsc|pexels|unsplash|premium|photo-|\d{5,}|\.(jpe?g|png|webp)", re.I)


def is_generic(t):
    words = [w for w in re.findall(r"[A-Za-z]{3,}", t)]
    return bool(GENERIC.search(t)) or len(words) < 2
parents = {}
def parent_title(pid):
    if pid not in parents:
        r = s.get(f"{base}/wp-json/wp-abilities/v1/abilities/yoast-seo/get-post-seo-data/run",
                  params={"input[post_id]": pid}, timeout=30)
        d = r.json() if r.ok else {}
        d = d[0] if isinstance(d, list) else d
        parents[pid] = html.unescape(d.get("post_title") or "")
    return parents[pid]
for m in wp_get_all(s, base, "media", {"context": "edit", "_fields": "id,alt_text,title,post"}):
    if (m["alt_text"] or "").strip():
        continue
    t = html.unescape(m["title"]["raw"] or "").strip()
    if not t or is_generic(t):
        alt = parent_title(m["post"]) if m["post"] else ""
    else:
        alt = re.sub(r"_\s", ": ", t).replace("_", " ")
        if " " not in alt:
            alt = alt.replace("-", " ")
        alt = re.sub(r"\s+", " ", alt).strip()
    if not alt or not m["post"] and is_generic(alt) or re.search(r"[0-9a-f]{8}|\d{5,}|\.(jpe?g|png)|,\w+,", alt) or alt in ("Home", "Careers"):
        continue
    print(("APPLY " if apply else "DRY ") + str(m["id"]), "->", alt)
    if apply:
        r = s.post(f"{base}/wp-json/wp/v2/media/{m['id']}", json={"alt_text": alt}, timeout=30)
        if not r.ok: print("   FAIL", r.status_code)
