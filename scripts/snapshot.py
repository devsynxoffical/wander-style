"""Save a restorable snapshot: posts/pages (raw content + meta), media alt text,
categories, and Yoast SEO data for every sitemap URL. Run before any bulk change.
Usage: WP_USER=proxy-injected WP_APP_PASSWORD=proxy-injected python3 scripts/snapshot.py
"""
import datetime, json, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import ROOT, wp_get_all, wp_session
from crawl_audit import sitemap_urls

s, base = wp_session()
out = ROOT / "data" / "snapshots" / str(datetime.date.today())
out.mkdir(parents=True, exist_ok=True)
for kind in ("posts", "pages", "categories", "tags"):
    data = wp_get_all(s, base, kind, {"context": "edit"})
    (out / f"{kind}.json").write_text(json.dumps(data, indent=1))
    print(kind, len(data))
media = wp_get_all(s, base, "media", {"context": "edit", "_fields": "id,source_url,alt_text,title,post"})
(out / "media.json").write_text(json.dumps(media, indent=1))
print("media", len(media))
seo = {}
for u in sitemap_urls(s, f"{base}/sitemap_index.xml"):
    r = s.get(f"{base}/wp-json/wp-abilities/v1/abilities/yoast-seo/get-post-seo-data/run",
              params={"input[permalink]": u}, timeout=30)
    if not r.ok and "/category/" in u:
        r = s.get(f"{base}/wp-json/wp-abilities/v1/abilities/yoast-seo/get-term-seo-data/run",
                  params={"input[permalink]": u}, timeout=30)
    seo[u] = r.json() if r.ok else {"error": r.status_code, "body": r.text[:300]}
(out / "yoast_seo.json").write_text(json.dumps(seo, indent=1))
print("yoast urls", len(seo), "errors", sum(1 for v in seo.values() if "error" in v))
