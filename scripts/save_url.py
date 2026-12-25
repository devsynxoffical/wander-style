"""Usage: python3 save_url.py IDX=ASSET_URL [IDX=ASSET_URL ...]  (records Porter image URLs)"""
import json, os, sys
p = os.path.join(os.path.dirname(__file__), "..", "data", "image_urls_ai.json")
d = json.load(open(p))
for a in sys.argv[1:]:
    k, u = a.split("=", 1); d[k] = u
json.dump(d, open(p, "w"), indent=0); print(len(d), "saved")
