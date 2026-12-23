"""Apply SEO title / meta description changes through Yoast SEO abilities.

CSV columns: kind (post|page|store|term), id, seo_title, meta_description, reason.
Empty cells are left unchanged. Dry run unless --apply. Logs results to reports/.
Usage: WP_USER=proxy-injected WP_APP_PASSWORD=proxy-injected \
       python3 scripts/apply_yoast_changes.py data/seo_meta_changes_2026-12-23.csv --apply
Rollback: run with a CSV holding the old values from data/snapshots/<date>/yoast_seo.json.
"""
import argparse
import csv
import datetime
import html
import json
import re

from common import ROOT, wp_session

PH = re.compile(r"%%\w+%%")


def rendered_len(t):
    t = t.replace("%%currentmonth%%", "December").replace("%%currentyear%%", "2026")
    return len(PH.sub("", t).strip())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("--apply", action="store_true")
    a = ap.parse_args()
    s, base = wp_session()
    url = f"{base}/wp-json/wp-abilities/v1/abilities/yoast-seo/%s/run"
    log = []
    for row in csv.DictReader(open(a.csv, newline="", encoding="utf-8")):
        is_term = row["kind"] == "term"
        inp = {"term_id" if is_term else "post_id": int(row["id"])}
        if row["seo_title"]:
            inp["seo_title"] = row["seo_title"]
        if row["meta_description"]:
            inp["meta_description"] = row["meta_description"]
        tl = rendered_len(row["seo_title"]) if row["seo_title"] else 0
        dl = rendered_len(row["meta_description"]) if row["meta_description"] else 0
        warn = ("TITLE>60 " if tl > 60 else "") + ("DESC>160 " if dl > 160 else "")
        if not a.apply:
            print(f"DRY {row['kind']} {row['id']} t{tl} d{dl} {warn}")
            continue
        ab = "update-term-seo-data" if is_term else "update-post-seo-data"
        r = s.post(url % ab, json={"input": inp}, timeout=60)
        ok = r.ok
        res = r.json() if ok else {"error": r.text[:300]}
        if isinstance(res, list):
            res = res[0]
        print(f"{'OK ' if ok else 'FAIL'} {row['kind']} {row['id']} {html.unescape(res.get('seo_title_rendered') or '')[:70]} {warn}")
        log.append({"input": inp, "ok": ok, "result": res})
    if a.apply:
        out = ROOT / "reports" / f"yoast_changes_log_{datetime.datetime.now():%Y-%m-%d_%H%M%S}.json"
        out.write_text(json.dumps(log, indent=1))
        print("log:", out)


if __name__ == "__main__":
    main()
