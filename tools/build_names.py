# Joins all name lists into one map "CAB-xxx#pathid" -> asset name, for analyze_tree.py.
import json, os, sys
base = sys.argv[1]
cabs = {"tx0": "CAB-92bf9b10df3c708440c2a5e5ee940f12", "tx1": "CAB-154587b10caab4209fca197fec8809e6",
        "tx2": "CAB-9e62d1b8ecd60ab6d50aac814268e019", "tx3": "CAB-57a70a7a92d0f33eee58e02309b8a235",
        "tx4": "CAB-2ad51f17dcae275ff50f4fededcbbf0b"}
names = {}
for d, cab in cabs.items():
    f = f"{base}/{d}/container.json"
    if os.path.exists(f):
        for pid, n in json.load(open(f)).items(): names[f"{cab}#{pid}"] = n
for f in (f"{base}/new/content/container.json", f"{base}/new/store/container.json"):
    if os.path.exists(f): names.update(json.load(open(f)))
for f in (f"{base}/new/content/assets.jsonl", f"{base}/new/store/assets.jsonl", f"{base}/new/content/materials.jsonl"):
    if os.path.exists(f):
        for l in open(f):
            r = json.loads(l)
            if r["key"] not in names and r.get("name"): names[r["key"]] = r["name"]
json.dump(names, open(f"{base}/new/names.json", "w"))
print("names", len(names))
