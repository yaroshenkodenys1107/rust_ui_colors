# Reads every MonoBehaviour that holds colours (style presets, UI parts, palettes) from a Rust bundle.
# Usage: python read_colors.py <bundle> <out.jsonl>
import UnityPy, sys, json, os
out = open(sys.argv[2], "a")
env = UnityPy.load(sys.argv[1])
bundle = os.path.basename(sys.argv[1])
paths = {}
for path, obj in env.container.items():
    paths[obj.path_id] = path
def cols(t, pre=""):
    r = {}
    if isinstance(t, dict):
        if set(t.keys()) == {"r","g","b","a"}:
            return {pre: [round(t[x],4) for x in "rgba"]}
        for k,v in t.items(): r.update(cols(v, pre+"."+k if pre else k))
    elif isinstance(t, list):
        for i,v in enumerate(t[:64]): r.update(cols(v, f"{pre}[{i}]"))
    return r
n=0
for o in env.objects:
    if o.type.name != "MonoBehaviour": continue
    try: t = o.read_typetree()
    except Exception: continue
    c = cols(t)
    if not c: continue
    rec = {"bundle": bundle, "colors": c}
    try:
        mb = o.read()
        try: rec["script"] = mb.m_Script.read().m_ClassName
        except Exception: pass
        try:
            go = mb.m_GameObject.read(); rec["object"] = go.m_Name
        except Exception: pass
    except Exception: pass
    if t.get("m_Name"): rec["name"] = t["m_Name"]
    p = paths.get(o.path_id)
    if p: rec["path"] = p
    out.write(json.dumps(rec)+"\n"); n+=1
print(bundle, n, flush=True)
