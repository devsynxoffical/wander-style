import json, re, csv, collections
C = json.load(open("seo-ops/audit/crawl.json")); P = C["pages"]; SM = C["sitemap"]
H = "https://wanderandstyles.com"
def rel(u): return u.replace(H, "") or "/"
ok = {u: d for u, d in P.items() if d.get("status") == 200}
out = collections.defaultdict(list)
# status
for u, d in P.items():
    if d.get("status") != 200: out["status"].append(f"{rel(u)} {d.get('status')} -> {rel(d.get('location',''))}")
# sitemap issues
for u, (sm, lm) in SM.items():
    d = P.get(u, {})
    if d.get("status") != 200: out["sitemap_bad"].append(f"{rel(u)} in {sm}: status {d.get('status')}")
    elif "noindex" in d.get("robots", ""): out["sitemap_bad"].append(f"{rel(u)} in {sm}: noindex")
    elif d.get("canonical") and d["canonical"].rstrip("/") != u.rstrip("/"): out["sitemap_bad"].append(f"{rel(u)} canonical -> {d['canonical']}")
    if sm.startswith("metform"): out["sitemap_bad"].append(f"{rel(u)} is a MetForm form URL in the sitemap")
for u, d in ok.items():
    if u not in SM and "noindex" not in d.get("robots", ""): out["not_in_sitemap"].append(rel(u))
# links in
lin_main = collections.Counter(); lin_all = collections.Counter()
for u, d in ok.items():
    for l in set(d.get("links_main", [])):
        if l != u: lin_main[l] += 1
    for l in set(d.get("links_all", [])):
        if l != u: lin_all[l] += 1
# internal links to non-200
for u, d in ok.items():
    for l in d.get("links_all", []):
        t = P.get(l)
        if t and t.get("status") != 200: out["links_to_non200"].append(f"{rel(u)} -> {rel(l)} ({t.get('status')})")
    if d.get("utm_links"): out["utm"].append(f"{rel(u)}: {len(d['utm_links'])}")
    for l, a in d.get("anchors", []):
        if a.strip().lower() in ("click here", "read more", "here", "this", "learn more"): out["generic_anchor"].append(f"{rel(u)} -> {rel(l)} '{a}'")
# meta
titles = collections.defaultdict(list); descs = collections.defaultdict(list)
for u, d in ok.items():
    if "noindex" in d.get("robots", ""): continue
    t, ds = d.get("title", ""), d.get("desc", "")
    titles[t].append(rel(u)); descs[ds].append(rel(u))
    if not t: out["title_missing"].append(rel(u))
    elif len(t) > 60: out["title_long"].append(f"{len(t)} {rel(u)} | {t}")
    if not ds: out["desc_missing"].append(rel(u))
    elif len(ds) > 160: out["desc_long"].append(f"{len(ds)} {rel(u)}")
    n = len(d.get("h1", []))
    if n != 1: out["h1_count"].append(f"{rel(u)}: {n} {d.get('h1')[:3]}")
    can = d.get("canonical", "")
    if not can: out["canonical_missing"].append(rel(u))
    elif can.rstrip("/") != u.rstrip("/"): out["canonical_other"].append(f"{rel(u)} -> {can}")
    if d.get("img_no_wh"): out["img_no_wh"].append(f"{rel(u)}: {d['img_no_wh']}/{d['img_total']}")
    if d.get("img_no_alt"): out["img_no_alt"].append(f"{rel(u)}: {d['img_no_alt']}/{d['img_total']}")
    if d.get("img_not_webp"): out["img_not_webp"].append(f"{rel(u)}: {d['img_not_webp']}/{d['img_total']}")
for t, us in titles.items():
    if len(us) > 1 and t: out["title_dup"].append(f"{t} :: {us}")
for t, us in descs.items():
    if len(us) > 1 and t: out["desc_dup"].append(f"{t[:60]} :: {us}")
# page type
def ptype(u):
    r = rel(u)
    if r == "/": return "home"
    if r.startswith("/coupon-store/"): return "coupon"
    if r.startswith("/coupon-category/"): return "coupon-category"
    if r.startswith("/category/"): return "category"
    if r.startswith("/tag/"): return "tag"
    if r.startswith("/author/"): return "author"
    if r.startswith("/metform"): return "form"
    if any(x in r for x in ("privacy", "terms", "cookies", "disclaimer", "affiliate-disclosure")): return "legal"
    if r.strip("/") in ("about-us", "contact-us", "faqs", "advertise-with-us", "vouchers", "blog", "write-for-us", "submit-coupon"): return "other"
    if "-vs-" in r: return "comparison"
    if "review" in r: return "review"
    return "blog"
# orphans and weak money pages
for u, d in ok.items():
    t = ptype(u)
    if t in ("legal", "form", "author", "tag"): continue
    if lin_all[u] == 0: out["orphan_all"].append(rel(u))
    if t in ("blog", "comparison", "review") and lin_main[u] == 0: out["orphan_in_content"].append(rel(u))
    if t in ("coupon", "comparison", "review") and lin_main[u] < 5: out["money_lt5_in"].append(f"{rel(u)} ({lin_main[u]} in-content links in)")
# schema
sch = collections.Counter()
for u, d in ok.items():
    for s in d.get("schema", []): sch[s] += 1
    t = ptype(u)
    if t in ("blog", "comparison", "review") and not any(x in d.get("schema", []) for x in ("Article", "BlogPosting", "NewsArticle")): out["no_article_schema"].append(rel(u))
    if "INVALID_JSON" in d.get("schema", []): out["schema_invalid"].append(rel(u))
    if t in ("blog", "comparison", "review") and d.get("words", 0) < 600: out["thin_lt600"].append(f"{rel(u)} {d.get('words')}")
# duplicate text within template groups (shingles)
def sh(t, k=8):
    w = t.lower().split(); return {" ".join(w[i:i+k]) for i in range(max(0, len(w) - k))}
groups = collections.defaultdict(list)
for u, d in ok.items(): groups[ptype(u)].append(u)
uniq = {}
for g, us in groups.items():
    shs = {u: sh(ok[u].get("text", "")) for u in us}
    cnt = collections.Counter(x for s in shs.values() for x in s)
    for u in us:
        s = shs[u]; shared = sum(1 for x in s if cnt[x] > 1)
        share = shared / len(s) if s else 0
        uniq[u] = (round(share, 2), int(ok[u].get("words", 0) * (1 - share)))
        if g in ("coupon", "blog", "comparison", "review", "category") and (share > 0.4 or uniq[u][1] < 600):
            out["dup_or_thin_template"].append(f"[{g}] {rel(u)} shared {share:.0%}, unique words ~{uniq[u][1]}")
# cannibalisation
q = collections.defaultdict(list)
for r in csv.DictReader(open("seo-ops/data/Queries_by_page_3m.csv")):
    q[r["query"]].append((r["page"], int(r["impressions"]), float(r["position"]), int(r["clicks"])))
for k, v in q.items():
    pages = {p for p, *_ in v}
    tot = sum(i for _, i, _, _ in v)
    if len(pages) > 1 and tot >= 5:
        v.sort(key=lambda x: (-x[3], -x[1]))
        out["cannibal"].append(f"{k} ({tot} impr): " + "; ".join(f"{rel(p)} {i}imp pos{pos:.0f} {c}cl" for p, i, pos, c in v))
# pages.csv
gsc = {H + r["page"]: r for r in csv.DictReader(open("seo-ops/data/Pages_28d.csv"))}
topq = collections.defaultdict(list)
for k, v in q.items():
    for p, i, pos, c in v: topq[p].append((i, k, pos))
with open("seo-ops/pages.csv", "w") as f:
    w = csv.writer(f); w.writerow(["url", "type", "main_keyword_top_query", "status", "words", "unique_words_est", "shared_text_share", "indexable", "canonical", "in_sitemap", "links_in_content", "links_in_any", "links_out_content", "title_len", "desc_len", "h1_count", "schema", "imp_28d", "clicks_28d", "pos_28d", "last_seo_edit"])
    for u, d in sorted(P.items()):
        tq = sorted(topq.get(u, []), reverse=True)[:1]
        g = gsc.get(u, {})
        w.writerow([rel(u), ptype(u), tq[0][1] if tq else "", d.get("status"), d.get("words", ""), uniq.get(u, ("", ""))[1], uniq.get(u, ("", ""))[0],
                    "no" if "noindex" in d.get("robots", "") or d.get("status") != 200 else "yes", d.get("canonical", ""), "yes" if u in SM else "no",
                    lin_main[u], lin_all[u], len(d.get("links_main", [])), len(d.get("title", "")), len(d.get("desc", "")), len(d.get("h1", [])),
                    " ".join(d.get("schema", [])), g.get("impressions", ""), g.get("clicks", ""), g.get("position", ""), ""])
json.dump(out, open("seo-ops/audit/findings.json", "w"), indent=1)
print("schema types:", dict(sch))
for k, v in out.items(): print(f"\n## {k} ({len(v)})"); [print("  ", x) for x in v[:25]]
