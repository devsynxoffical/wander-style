"""Image sections for posts (client rule 2026-12-25: every post and page needs a featured image
and in-content images with a proper layout).

Source: Pexels API (free for commercial use, no attribution required; we still credit the
photographer in the caption). Images are downloaded, resized to 1200 px wide JPEG, uploaded
to the WordPress media library with alt text and caption, then inserted as image blocks
under section headings.

Usage:
  python3 add_images.py search "query"                    # preview candidates
  python3 add_images.py plan  data/image_plan.json        # dry run: pick photos, write contact sheet
  python3 add_images.py apply data/image_plan.json        # upload + insert

Plan format (list of posts):
  {"post_id": 2253, "featured": {"query": "...", "alt": "..."},
   "images": [{"after_heading": "Exact heading text", "query": "...", "alt": "...", "pick": 0}]}
`pick` selects a candidate index after reviewing the contact sheet.
"""
import io, json, re, sys, os, html
import requests
from PIL import Image
from common import wp_session, ROOT

PEXELS = "https://api.pexels.com/v1/search"
CACHE = os.path.join(ROOT, "data", "image_cache.json")

def search(q, n=6, orientation="landscape"):
    r = requests.get(PEXELS, params={"query": q, "per_page": n, "orientation": orientation},
                     headers={"Authorization": "proxy-injected"}, timeout=30)
    r.raise_for_status()
    return [{"id": p["id"], "url": p["src"]["large2x"], "thumb": p["src"]["medium"], "page": p["url"],
             "photographer": p["photographer"], "w": p["width"], "h": p["height"], "alt": p.get("alt", "")}
            for p in r.json().get("photos", [])]

def fetch_jpeg(url, width=1600):
    """Kept for old callers: now returns WebP bytes (rule since 2027-01-01: every upload is WebP)."""
    im = Image.open(io.BytesIO(requests.get(url, timeout=60).content)).convert("RGB")
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, "WEBP", quality=82, method=6)
    return buf.getvalue(), im.size

def assert_unique(s, b, mid, pid):
    """Rule since 2027-01-01: one image, one post. Refuse media already used by any other post."""
    for pg in range(1, 5):
        r = s.get(f"{b}/wp-json/wp/v2/posts", params={"per_page": 100, "page": pg, "context": "edit", "_fields": "id,featured_media,content"})
        if r.status_code != 200 or not r.json(): break
        for p in r.json():
            if p["id"] != pid and (p["featured_media"] == mid or f"wp-image-{mid}" in p["content"]["raw"]):
                raise ValueError(f"media {mid} already used by post {p['id']}: generate a new image, never reuse")

def upload(s, b, data, filename, alt, caption, title):
    if data[:4] != b"RIFF":  # not WebP yet: convert
        im = Image.open(io.BytesIO(data)).convert("RGB"); buf = io.BytesIO(); im.save(buf, "WEBP", quality=82, method=6); data = buf.getvalue()
    filename = re.sub(r"\.(jpe?g|png|webp)$", "", filename, flags=re.I) + ".webp"
    r = s.post(f"{b}/wp-json/wp/v2/media", data=data, timeout=120,
               headers={"Content-Disposition": f'attachment; filename="{filename}"', "Content-Type": "image/webp"})
    r.raise_for_status(); m = r.json()
    s.post(f"{b}/wp-json/wp/v2/media/{m['id']}", json={"alt_text": alt, "caption": caption, "title": title}, timeout=60)
    return m["id"], m["source_url"]

def slug(t): return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")[:60]

def image_block(mid, url, alt, caption, w, h):
    alt = html.escape(alt, quote=True)
    return (f'<!-- wp:image {{"id":{mid},"sizeSlug":"large","linkDestination":"none","className":"ws-section-image"}} -->\n'
            f'<figure class="wp-block-image size-large ws-section-image"><img src="{url}" alt="{alt}" class="wp-image-{mid}" '
            f'width="{w}" height="{h}" loading="lazy" decoding="async"/>'
            f'<figcaption class="wp-element-caption">{caption}</figcaption></figure>\n<!-- /wp:image -->\n\n')

def classic_image(mid, url, alt, caption, w, h):
    alt = html.escape(alt, quote=True)
    return (f'<figure class="wp-block-image size-large ws-section-image"><img src="{url}" alt="{alt}" class="wp-image-{mid}" '
            f'width="{w}" height="{h}" loading="lazy" decoding="async"/><figcaption>{caption}</figcaption></figure>\n')

def insert_after_heading(raw, heading, block):
    """Insert after the first paragraph that follows the heading, so text leads and the image breaks up the section."""
    m = re.search(r"<h[2-4][^>]*>(?:<[^>]+>)*\s*" + re.escape(heading), raw)
    if not m: raise ValueError(f"heading not found: {heading}")
    end_h = raw.index("</h", m.end()); end_h = raw.index(">", end_h) + 1
    if raw[end_h:end_h + 40].lstrip().startswith("<!-- /wp:heading -->"):
        end_h = raw.index("<!-- /wp:heading -->", end_h) + len("<!-- /wp:heading -->")
    # first paragraph after heading
    blocky = "<!-- wp:" in raw
    if blocky:
        p = raw.find("<!-- /wp:paragraph -->", end_h)
        nxt_h = raw.find("<!-- wp:heading", end_h)
        cut = p + len("<!-- /wp:paragraph -->") if p != -1 and (nxt_h == -1 or p < nxt_h) else end_h
        return raw[:cut] + "\n\n" + block + raw[cut:].lstrip("\n")
    p = re.search(r"</p>|</span>\n", raw[end_h:])
    cut = end_h + p.end() if p else end_h
    return raw[:cut] + "\n" + block + raw[cut:]

def contact_sheet(rows, out):
    from PIL import ImageDraw
    W, TH = 260, 170
    sheet = Image.new("RGB", (W * 6, (TH + 22) * len(rows)), "white"); d = ImageDraw.Draw(sheet)
    for y, (label, cands) in enumerate(rows):
        for x, c in enumerate(cands[:6]):
            try:
                im = Image.open(io.BytesIO(requests.get(c["thumb"], timeout=30).content)).convert("RGB")
                im.thumbnail((W - 6, TH)); sheet.paste(im, (x * W, y * (TH + 22) + 20))
            except Exception: pass
            d.text((x * W + 2, y * (TH + 22) + 2), f"{label} [{x}]", fill="black")
    sheet.save(out)

def main():
    cmd = sys.argv[1]
    if cmd == "search":
        for c in search(sys.argv[2]): print(c["id"], c["w"], c["h"], c["alt"][:70], c["page"])
        return
    plan = json.load(open(sys.argv[2]))
    cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
    rows = []
    for post in plan:
        for i, spec in enumerate(([post["featured"]] if post.get("featured") else []) + post.get("images", [])):
            key = spec["query"]
            if key not in cache: cache[key] = search(key)
            rows.append((f'{post["post_id"]}.{i}', cache[key]))
    json.dump(cache, open(CACHE, "w"), indent=1)
    if cmd == "plan":
        out = os.path.join(os.environ.get("SHEET_DIR", "."), "contact_sheet.jpg")
        contact_sheet(rows, out); print("sheet:", out); return
    s, b = wp_session(); used = set()
    for post in plan:
        pid = post["post_id"]
        p = s.get(f"{b}/wp-json/wp/v2/posts/{pid}", params={"context": "edit"}).json()
        raw = p["content"]["raw"]; title = p["title"]["raw"]; blocky = "<!-- wp:" in raw
        if "ws-section-image" in raw and not post.get("force"):
            print(pid, "already has section images, skipped"); continue
        specs = ([dict(post["featured"], featured=True)] if post.get("featured") else []) + post.get("images", [])
        for spec in specs:
            cands = [c for c in cache[spec["query"]] if c["id"] not in used]
            c = cands[min(spec.get("pick", 0), len(cands) - 1)]; used.add(c["id"])
            data, (w, h) = fetch_jpeg(c["url"])
            cap = spec.get("caption") or ""
            credit = f'Photo: {html.escape(c["photographer"])} / Pexels'
            caption = f"{cap} {credit}".strip() if cap else credit
            mid, url = upload(s, b, data, f'{slug(spec["alt"])}.jpg', spec["alt"], caption, spec["alt"])
            if spec.get("featured"):
                s.post(f"{b}/wp-json/wp/v2/posts/{pid}", json={"featured_media": mid}, timeout=60)
                print(pid, "featured", mid); continue
            blk = (image_block if blocky else classic_image)(mid, url, spec["alt"], caption, w, h)
            raw = insert_after_heading(raw, spec["after_heading"], blk)
            print(pid, "image", mid, "after", spec["after_heading"][:40])
        r = s.post(f"{b}/wp-json/wp/v2/posts/{pid}", json={"content": raw}, timeout=60)
        print(pid, "saved", r.status_code)


# ---- AI image mode (Porter Metrics creative.generate; see data/image_plan_ai.json + data/image_urls_ai.json) ----
def apply_ai(plan_path, urls_path, only=None):
    """Upload generated images and place them. Each plan item already placed is recorded in
    data/image_placed_ai.json so reruns skip it."""
    plan = json.load(open(plan_path)); urls = json.load(open(urls_path))
    placed_path = os.path.join(ROOT, "data", "image_placed_ai.json")
    placed = json.load(open(placed_path)) if os.path.exists(placed_path) else {}
    s, b = wp_session()
    for it in plan:
        k = str(it["i"])
        if k not in urls or k in placed or (only and it["post_id"] not in only): continue
        pid = it["post_id"]
        data, (w, h) = fetch_jpeg(urls[k])
        mid, url = upload(s, b, data, f'{slug(it["alt"])}.jpg', it["alt"], "", it["alt"])
        if it["after_heading"] == "FEATURED":
            r = s.post(f"{b}/wp-json/wp/v2/posts/{pid}", json={"featured_media": mid}, timeout=60)
            print(pid, "featured", mid, r.status_code)
        else:
            raw = s.get(f"{b}/wp-json/wp/v2/posts/{pid}", params={"context": "edit"}).json()["content"]["raw"]
            blk = (image_block if "<!-- wp:" in raw else classic_image)(mid, url, it["alt"], it["alt"], w, h)
            raw = insert_after_heading(raw, it["after_heading"], blk)
            r = s.post(f"{b}/wp-json/wp/v2/posts/{pid}", json={"content": raw}, timeout=60)
            print(pid, "image", mid, "after", it["after_heading"][:40], r.status_code)
        placed[k] = mid; json.dump(placed, open(placed_path, "w"), indent=0)

if __name__ == "__main__":
    if sys.argv[1] == "apply_ai":
        apply_ai(os.path.join(ROOT, "data", "image_plan_ai.json"), os.path.join(ROOT, "data", "image_urls_ai.json"))
    else:
        main()
