import csv, collections
H="https://wanderandstyles.com"
q=collections.defaultdict(lambda:[0,0,0.0])
byq=collections.defaultdict(list)
for r in csv.DictReader(open("seo-ops/data/Queries_by_page_3m.csv")):
    byq[r["query"]].append(r)
km={r["keyword"].lower():r for r in csv.DictReader(open("data/keyword_map.csv"))}
rows=[]
def best(k):
    v=byq.get(k)
    if not v: return "",""
    v=sorted(v,key=lambda r:-int(r["impressions"]))
    return v[0]["page"].replace(H,""), v[0]["position"]
for k,r in km.items():
    p,pos=best(k)
    rows.append([k,r["target_url"],r["monthly_volume"],r["kd"],r["intent"],pos and round(float(pos),1),"main" if True else "",r["market"],"keyword_map 2026-12-23"])
seen=set(km)
agg=[]
for k,v in byq.items():
    if k in seen: continue
    imp=sum(int(x["impressions"]) for x in v)
    if imp<20: continue
    top=max(v,key=lambda x:int(x["impressions"]))
    agg.append([k,top["page"].replace(H,""),"","","",round(float(top["position"]),1),"gsc",imp])
agg.sort(key=lambda x:-x[-1])
with open("seo-ops/keywords.csv","w") as f:
    w=csv.writer(f); w.writerow(["keyword","url","volume","difficulty","intent","position_3m","target","market","source_or_gsc_impr_3m"])
    for r in rows: w.writerow(r)
    for r in agg: w.writerow(r[:6]+["secondary (gsc)","",f"gsc {r[-1]} impr"])
print(len(rows),len(agg))
