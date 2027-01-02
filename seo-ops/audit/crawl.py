"""Day 0 crawl of wanderandstyles.com (2 Jan 2027). Reads all sitemaps, adds REST-listed content, fetches every URL and
internal link target, records status, canonical, robots, title, description, H1s, word counts, schema types, links, images."""
import re, json, sys, collections, concurrent.futures as cf, requests, xml.etree.ElementTree as ET
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse, urlunparse
S = requests.Session(); S.headers["User-Agent"] = "Mozilla/5.0 (compatible; site-audit)"
HOST = "wanderandstyles.com"; OUT = "seo-ops/audit/"
def norm(u):
    p = urlparse(u); path = p.path or "/"
    return urlunparse(("https", HOST, path, "", p.query, ""))
def sm_urls():
    idx = ET.fromstring(S.get(f"https://{HOST}/sitemap_index.xml", timeout=60).content)
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}; res = {}
    for loc in idx.findall(".//s:loc", ns):
        sm = ET.fromstring(S.get(loc.text, timeout=60).content)
        for u in sm.findall(".//s:url", ns):
            lm = u.find("s:lastmod", ns); res[norm(u.find("s:loc", ns).text)] = (loc.text.split("/")[-1], lm.text if lm is not None else "")
    return res
def fetch(u):
    try:
        r = S.get(u, timeout=60, allow_redirects=False)
    except Exception as e:
        return u, {"status": "ERR " + str(e)[:60]}
    d = {"status": r.status_code, "location": r.headers.get("Location", "")}
    if r.status_code != 200 or "text/html" not in r.headers.get("Content-Type", ""): return u, d
    soup = BeautifulSoup(r.text, "lxml")
    g = lambda sel, attr: (soup.select_one(sel) or {}).get(attr, "") if soup.select_one(sel) else ""
    d["title"] = soup.title.get_text(strip=True) if soup.title else ""
    d["desc"] = g('meta[name="description"]', "content"); d["canonical"] = g('link[rel="canonical"]', "href")
    d["robots"] = g('meta[name="robots"]', "content")
    d["h1"] = [h.get_text(" ", strip=True) for h in soup.find_all("h1")]
    d["h2"] = [h.get_text(" ", strip=True) for h in soup.find_all("h2")][:40]
    main = soup.select_one(".entry-content") or soup.select_one("main") or soup.body
    txt = main.get_text(" ", strip=True) if main else ""
    words = re.findall(r"[A-Za-z0-9'£$%.]+", txt); d["words"] = len(words); d["text"] = " ".join(words)[:40000]
    schema = []
    for sc in soup.find_all("script", type="application/ld+json"):
        try:
            j = json.loads(sc.string or "{}")
            for node in (j.get("@graph", [j]) if isinstance(j, dict) else j):
                t = node.get("@type"); schema += t if isinstance(t, list) else [t]
        except Exception: schema.append("INVALID_JSON")
    d["schema"] = sorted(set(map(str, schema)))
    links_all, links_main, anchors = set(), set(), []
    for a in soup.find_all("a", href=True):
        h = urljoin(u, a["href"]); p = urlparse(h)
        if p.netloc.replace("www.", "") != HOST or p.path.startswith(("/wp-content", "/wp-json", "/feed", "/xmlrpc", "/wp-login", "/wp-admin")): continue
        links_all.add(norm(h))
    if main:
        for a in main.find_all("a", href=True):
            h = urljoin(u, a["href"]); p = urlparse(h)
            if p.netloc.replace("www.", "") == HOST and not p.path.startswith("/wp-content"):
                links_main.add(norm(h)); anchors.append((norm(h), a.get_text(" ", strip=True)[:80]))
    d["links_all"] = sorted(links_all); d["links_main"] = sorted(links_main); d["anchors"] = anchors
    imgs = main.find_all("img") if main else []
    d["img_total"] = len(imgs); d["img_no_wh"] = sum(1 for i in imgs if not (i.get("width") and i.get("height")))
    d["img_no_alt"] = sum(1 for i in imgs if not i.get("alt")); d["img_not_webp"] = sum(1 for i in imgs if not re.search(r"\.(webp|avif|svg)", (i.get("src") or i.get("data-src") or "")))
    d["utm_links"] = [l for l in links_all if "utm_" in l]
    d["last_updated_visible"] = bool(re.search(r"(last updated|updated on)", r.text, re.I))
    return u, d
if __name__ == "__main__":
    sm = sm_urls(); print("sitemap urls", len(sm))
    seen = {}; queue = list(sm)
    rest = []
    for kind in ("posts", "pages"):
        for pg in range(1, 5):
            r = S.get(f"https://{HOST}/wp-json/wp/v2/{kind}", params={"per_page": 100, "page": pg, "_fields": "link"}, timeout=60)
            if r.status_code != 200 or not r.json(): break
            rest += [norm(x["link"]) for x in r.json()]
    queue += [u for u in rest if u not in sm]
    while queue:
        batch = [u for u in dict.fromkeys(queue) if u not in seen][:200]; queue = []
        if not batch: break
        with cf.ThreadPoolExecutor(8) as ex:
            for u, d in ex.map(fetch, batch):
                seen[u] = d
                for l in d.get("links_all", []):
                    if l not in seen and "?" not in l and "/page/" not in l and len(seen) < 1500: queue.append(l)
        print("crawled", len(seen))
    json.dump({"sitemap": sm, "rest": rest, "pages": seen}, open(OUT + "crawl.json", "w"))
    print("done", len(seen))
