"""2027-01-01: replace images reused across posts with unique AI images (Porter), uploaded as WebP
with post-specific filename, title and alt. Snapshots first. Then convert remaining JPEG/PNG images used in posts to WebP."""
import os, sys, io, re, json, requests
sys.path.insert(0, os.path.dirname(__file__))
from common import wp_session
from add_images import image_block
from PIL import Image
ROOT = os.path.join(os.path.dirname(__file__), "..")
SNAP = os.path.join(ROOT, "data", "snapshots", "2027-01-01-images"); os.makedirs(SNAP, exist_ok=True)
IMG = "/tmp/claude-0/s/808697379859/scratchpad/newimg"

def to_webp(data, max_w=1600, q=82):
    im = Image.open(io.BytesIO(data)); im = im.convert("RGB")
    if im.width > max_w: im = im.resize((max_w, round(im.height * max_w / im.width)), Image.LANCZOS)
    out = io.BytesIO(); im.save(out, "WEBP", quality=q, method=6); return out.getvalue(), im.size

def upload_webp(s, b, data, fname, title, alt):
    r = s.post(f"{b}/wp-json/wp/v2/media", data=data, timeout=180,
               headers={"Content-Disposition": f'attachment; filename="{fname}.webp"', "Content-Type": "image/webp"})
    r.raise_for_status(); m = r.json()
    s.post(f"{b}/wp-json/wp/v2/media/{m['id']}", json={"alt_text": alt, "title": title, "caption": ""}, timeout=60)
    return m

def snap(s, b, pid):
    p = s.get(f"{b}/wp-json/wp/v2/posts/{pid}", params={"context": "edit"}).json()
    f = os.path.join(SNAP, f"post_{pid}.json")
    if not os.path.exists(f): json.dump(p, open(f, "w"))
    return p

def swap_block(raw, old, new_block):
    pat = re.compile(r'<!-- wp:image \{"id":' + str(old) + r'\b.*?<!-- /wp:image -->\s*', re.S)
    assert len(pat.findall(raw)) == 1, (old, len(pat.findall(raw)))
    return pat.sub(lambda m: new_block, raw)

# key -> (post, slot old media id or 'F', filename, title, alt)
PLAN = {
 "bh_feat": (2346, "F", "uk-bank-holidays-2027-calendar", "UK bank holidays 2027 calendar", "2027 wall calendar with bank holiday dates circled and a packed weekend bag"),
 "bh_in":   (2346, 2274, "uk-bank-holiday-long-weekend-seaside", "Bank holiday long weekend at the seaside", "Family walking along a British seaside promenade on a bank holiday weekend"),
 "pp_feat": (2350, "F", "uk-passport-renewal-fees-2027", "UK passport renewal fees 2027", "Passport, debit card and laptop ready for an online UK passport renewal"),
 "pp_in":   (2350, 2328, "digital-passport-photo-at-home", "Taking a digital passport photo at home", "Woman taking a digital passport photo against a plain light grey wall"),
 "idp_feat":(2355, "F", "international-driving-permit-hire-car", "International driving permit for a hire car abroad", "Hire car keys and a photocard driving licence on a road map of southern Europe"),
 "idp_in":  (2355, 2339, "driving-abroad-warning-triangle-reflective-jacket", "Warning triangle and reflective jacket for driving abroad", "Warning triangle and reflective jacket in the boot of a hire car in Europe"),
 "hol_feat":(2356, "F", "uk-holiday-entitlement-2027-annual-leave", "UK holiday entitlement 2027", "Office worker marking annual leave days on a year planner"),
 "hol_in":  (2356, 2298, "team-annual-leave-planner-board", "Team annual leave planner", "Colleagues checking holiday dates on a team leave planner board"),
 "ees_feat":(2361, "F", "eu-entry-exit-system-fingerprint-kiosk", "EU Entry/Exit System fingerprint kiosk", "Traveller using a biometric fingerprint kiosk at a European airport border"),
 "ees_in":  (2361, 2335, "ees-border-checks-ferry-port", "EES border checks at a ferry port", "Cars queuing at a ferry port border control booth with white cliffs behind"),
 "hub_in":  (2320, 2333, "measuring-personal-item-backpack-tape-measure", "Measuring a personal item bag", "Measuring the depth of an under-seat backpack with a tape measure"),
}

def part1(s, b):
    done = {}
    for k, (pid, slot, fn, title, alt) in PLAN.items():
        snap(s, b, pid)
        data, (w, h) = to_webp(open(os.path.join(IMG, k + ".png"), "rb").read())
        m = upload_webp(s, b, data, fn, title, alt); mid = m["id"]; url = m["source_url"]
        if slot == "F":
            r = s.post(f"{b}/wp-json/wp/v2/posts/{pid}", json={"featured_media": mid})
        else:
            raw = s.get(f"{b}/wp-json/wp/v2/posts/{pid}", params={"context": "edit"}).json()["content"]["raw"]
            raw = swap_block(raw, slot, image_block(mid, url, alt, "", w, h))
            r = s.post(f"{b}/wp-json/wp/v2/posts/{pid}", json={"content": raw})
        print(k, pid, slot, "->", mid, url.split("/")[-1], r.status_code, f"{len(data)//1024}KB"); done[k] = mid
    json.dump(done, open(os.path.join(ROOT, "data", "image_fix_2027_01_01_ids.json"), "w"))

if __name__ == "__main__":
    s, b = wp_session()
    if "part1" in sys.argv: part1(s, b)

def audit(s, b):
    posts = []
    for pg in range(1, 5):
        r = s.get(f"{b}/wp-json/wp/v2/posts", params={"per_page": 100, "page": pg, "context": "edit", "_fields": "id,slug,featured_media,content"})
        if r.status_code != 200 or not r.json(): break
        posts += r.json()
    use = {}
    for p in posts:
        if p["featured_media"]: use.setdefault(p["featured_media"], set()).add(p["id"])
        for m in re.findall(r"wp-image-(\d+)", p["content"]["raw"]): use.setdefault(int(m), set()).add(p["id"])
    meta = {}
    ids = sorted(use)
    for i in range(0, len(ids), 100):
        for m in s.get(f"{b}/wp-json/wp/v2/media", params={"include": ",".join(map(str, ids[i:i+100])), "per_page": 100, "context": "edit", "_fields": "id,title,alt_text,mime_type,source_url,media_details"}).json():
            meta[m["id"]] = m
    return posts, use, meta

def part2(s, b, dry):
    posts, use, meta = audit(s, b)
    dup = {k: v for k, v in use.items() if len(v) > 1}
    print("reused media now:", dup)
    todo = [m for m in meta.values() if m["mime_type"] in ("image/jpeg", "image/png")]
    print("non-webp in use:", len(todo))
    if dry: return
    mapping = {}
    for m in todo:
        src = m["source_url"]; orig = m["media_details"].get("original_image")
        if orig: src = src.rsplit("/", 1)[0] + "/" + orig
        data, (w, h) = to_webp(requests.get(src, timeout=120).content)
        stem = re.sub(r"(-scaled)?\.(jpe?g|png)$", "", src.rsplit("/", 1)[-1], flags=re.I)
        nm = upload_webp(s, b, data, stem, m["title"]["raw"], m["alt_text"])
        mapping[m["id"]] = (nm["id"], nm["source_url"], m["source_url"])
        print(m["id"], "->", nm["id"], nm["source_url"].split("/")[-1])
    json.dump(mapping, open(os.path.join(ROOT, "data", "webp_mapping_2027_01_01.json"), "w"))
    for p in posts:
        raw = p["content"]["raw"]; new = raw; feat = p["featured_media"]; upd = {}
        for old, (nid, nurl, ourl) in mapping.items():
            if feat == old: upd["featured_media"] = nid
            if f"wp-image-{old}" not in new and ourl.rsplit("/", 1)[-1].split(".")[0] not in new: continue
            base = re.sub(r"(-scaled)?\.(jpe?g|png)$", "", ourl, flags=re.I)
            new = re.sub(re.escape(base) + r"(-scaled|-\d+x\d+)?\.(jpe?g|png)", nurl, new, flags=re.I)
            new = new.replace(f"wp-image-{old}\"", f"wp-image-{nid}\"").replace(f"wp-image-{old} ", f"wp-image-{nid} ")
            new = re.sub(r'(<!-- wp:image \{"id":)' + str(old) + r"\b", r"\g<1>" + str(nid), new)
        if new != raw: upd["content"] = new
        if upd:
            snap(s, b, p["id"])
            r = s.post(f"{b}/wp-json/wp/v2/posts/{p['id']}", json=upd, timeout=120)
            print("post", p["id"], p["slug"][:40], list(upd), r.status_code)

if __name__ == "__main__" and "part2" in sys.argv:
    s, b = wp_session(); part2(s, b, "dry" in sys.argv)

def part3(s, b):
    """Rename two generically named images (Gemini_Generated_Image_*) on the On the Beach post: re-upload under descriptive names, swap."""
    R = {2085: ("on-the-beach-holidays-family-beach-getaway", "On the Beach holidays family beach getaway", "Family building sandcastles on a sunny beach for an On the Beach holiday"),
         2412: ("cheap-all-inclusive-beach-holiday-sunset", "Cheap all inclusive beach holiday at sunset", "Sun loungers and parasols on a palm-lined beach at sunset")}
    mapping = {}
    for old, (fn, title, alt) in R.items():
        m = s.get(f"{b}/wp-json/wp/v2/media/{old}").json()
        data, _ = to_webp(s.get(m["source_url"]).content, q=88)
        nm = upload_webp(s, b, data, fn, title, alt); mapping[old] = (nm["id"], nm["source_url"], m["source_url"])
        print(old, "->", nm["id"], nm["source_url"].split("/")[-1])
    p = snap(s, b, 2079); raw = p["content"]["raw"]; upd = {}
    for old, (nid, nurl, ourl) in mapping.items():
        if p["featured_media"] == old: upd["featured_media"] = nid
        raw = raw.replace(ourl, nurl).replace(f"wp-image-{old}", f"wp-image-{nid}")
        raw = re.sub(r'(<!-- wp:image \{"id":)' + str(old) + r"\b", r"\g<1>" + str(nid), raw)
        raw = re.sub(r'(alt=")[^"]*("[^>]*wp-image-' + str(nid) + ')', lambda x: x.group(1) + html_escape(R[old][2]) + x.group(2), raw)
    upd["content"] = raw
    print("post 2079", s.post(f"{b}/wp-json/wp/v2/posts/2079", json=upd).status_code, list(upd))

def html_escape(t):
    import html; return html.escape(t, quote=True)

if __name__ == "__main__" and "part3" in sys.argv:
    s, b = wp_session(); part3(s, b)
