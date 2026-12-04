# Dumps every UI element of the game's screens (assetscenes.bundle): its path, size and position, and the
# settings of its UI parts (image, text, layout, outline, canvas group). One JSON line per element.
import UnityPy, sys, json
env = UnityPy.load(sys.argv[1]); out = open(sys.argv[2], "w")
def ref(p, ext):
    if not p: return None
    fid, pid = p.get("m_FileID", 0), p.get("m_PathID", 0)
    if fid == 0 and pid == 0: return None
    return (ext[fid - 1].split("/")[-1] if fid > 0 else "self") + "#" + str(pid)
def col(c):
    try: return [round(float(c[k]), 4) for k in "rgba"]
    except Exception: return None
def v2(v): return [round(v["x"], 3), round(v["y"], 3)]
rt, gos, comps = {}, {}, {}
scripts = {}
for o in env.objects:
    t = o.type.name
    if t not in ("RectTransform", "GameObject", "MonoBehaviour", "CanvasGroup", "Canvas"): continue
    try: d = o.read_typetree()
    except Exception: continue
    ext = [getattr(e, "path", str(e)) for e in o.assets_file.externals]
    key = (o.assets_file.name, o.path_id)
    if t == "RectTransform":
        rt[(o.assets_file.name, d["m_GameObject"]["m_PathID"])] = {"father": d["m_Father"]["m_PathID"], "self": o.path_id,
            "amin": v2(d["m_AnchorMin"]), "amax": v2(d["m_AnchorMax"]), "pos": v2(d["m_AnchoredPosition"]),
            "size": v2(d["m_SizeDelta"]), "pivot": v2(d["m_Pivot"]), "scale": [round(d["m_LocalScale"]["x"], 3), round(d["m_LocalScale"]["y"], 3)]}
    elif t == "GameObject":
        gos[key] = {"name": d["m_Name"], "active": d.get("m_IsActive"), "layer": d.get("m_Layer")}
    else:
        go = (o.assets_file.name, d["m_GameObject"]["m_PathID"])
        c = {"kind": t}
        if t == "MonoBehaviour":
            sp = d.get("m_Script", {}); sk = (o.assets_file.name, sp.get("m_FileID"), sp.get("m_PathID"))
            if sk not in scripts:
                try: scripts[sk] = o.read().m_Script.read().m_ClassName
                except Exception: scripts[sk] = None
            c["kind"] = scripts[sk] or "MonoBehaviour"
        for k, v in d.items():
            if k in ("m_GameObject", "m_Script", "m_Name", "m_EditorHideFlags", "m_EditorClassIdentifier", "m_ObjectHideFlags",
                     "m_CorrespondingSourceObject", "m_PrefabInstance", "m_PrefabAsset", "m_OnCullStateChanged", "m_OnClick", "m_OnValueChanged",
                     "m_OnEndEdit", "m_OnSubmit", "m_OnDidChangeText", "m_OnTextSelection", "m_OnEndTextSelection", "m_OnSelect", "m_OnDeselect",
                     "onClick", "onValueChanged", "m_text", "m_Text"):
                if k in ("m_text", "m_Text"): c["text"] = str(v)[:80]
                continue
            if isinstance(v, dict) and "m_PathID" in v: c[k] = ref(v, ext)
            elif isinstance(v, dict) and set(v) >= {"r", "g", "b", "a"} and col(v) is not None: c[k] = col(v)
            elif isinstance(v, dict) and set(v) == {"x", "y"}: c[k] = v2(v)
            elif isinstance(v, (int, float, str, bool)): c[k] = v
            elif isinstance(v, dict) and len(json.dumps(v, default=str)) < 600: c[k] = v
        comps.setdefault(go, []).append(c)
print("rects", len(rt), "gameobjects", len(gos), "with parts", len(comps), flush=True)
self2go = {(f, r["self"]): (f, g) for (f, g), r in rt.items()}
def path(k, depth=0):
    r = rt.get(k); n = gos.get(k, {}).get("name", "?")
    if not r or depth > 40: return n
    p = self2go.get((k[0], r["father"]))
    return (path(p, depth + 1) + "/" if p else "") + n
n = 0
for k, r in rt.items():
    rec = {"path": path(k), "file": k[0], "id": k[1], "active": gos.get(k, {}).get("active")}
    rec.update({x: r[x] for x in ("amin", "amax", "pos", "size", "pivot", "scale")})
    rec["parts"] = comps.get(k, [])
    out.write(json.dumps(rec, default=str) + "\n"); n += 1
print("written", n, flush=True)
