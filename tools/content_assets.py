# Reads the client content.bundle and writes:
#   container.json  "file#pathid" -> asset name, to resolve the references found in ui_tree.jsonl
#   assets.jsonl    every asset-level MonoBehaviour (styles, settings, ScriptableObjects) with its data
#   materials.jsonl every material: shader, numbers, colours, textures
#   fonts.jsonl     every Font, and the font files themselves in fonts/ (private)
import UnityPy, sys, json, os
src, outdir = sys.argv[1], sys.argv[2]
os.makedirs(outdir + "/fonts", exist_ok=True)
env = UnityPy.load(src)
print("files", [f for f in env.files], flush=True)
cmap = {}
for p, o in env.container.items():
    af = getattr(o, "assets_file", None) or getattr(o, "assetsfile", None)
    pid = getattr(o, "path_id", None) or getattr(o, "m_PathID", None)
    cmap[f"{af.name}#{pid}"] = p
json.dump(cmap, open(outdir + "/container.json", "w"), indent=0)
print("container", len(cmap), flush=True)

def ref(p, ext):
    fid, pid = p.get("m_FileID", 0), p.get("m_PathID", 0)
    if fid == 0 and pid == 0: return None
    return (ext[fid - 1].split("/")[-1] if fid > 0 else "self") + "#" + str(pid)
def clean(v, ext, depth=0):
    if depth > 12: return "..."
    if isinstance(v, dict):
        if "m_PathID" in v and "m_FileID" in v: return ref(v, ext)
        if set(v) == {"r", "g", "b", "a"}:
            try: return [round(float(v[k]), 4) for k in "rgba"]
            except Exception: pass
        return {k: clean(x, ext, depth + 1) for k, x in v.items() if k not in ("m_ObjectHideFlags", "m_EditorHideFlags", "m_EditorClassIdentifier")}
    if isinstance(v, list):
        r = [clean(x, ext, depth + 1) for x in v[:300]]
        if len(v) > 300: r.append(f"... {len(v)} items")
        return r
    if isinstance(v, (bytes, bytearray)): return f"<{len(v)} bytes>"
    if isinstance(v, str): return v[:300]
    if isinstance(v, float): return round(v, 5)
    return v

scripts = {}
fa = open(outdir + "/assets.jsonl", "w"); fm = open(outdir + "/materials.jsonl", "w"); ff = open(outdir + "/fonts.jsonl", "w")
n = {"mono": 0, "mat": 0, "font": 0, "skip": 0, "big": 0}
for o in env.objects:
    t = o.type.name
    if t not in ("MonoBehaviour", "Material", "Font"): continue
    key = f"{o.assets_file.name}#{o.path_id}"
    ext = [getattr(e, "path", str(e)) for e in o.assets_file.externals]
    try:
        if t == "MonoBehaviour":
            d = o.read_typetree()
            if d.get("m_GameObject", {}).get("m_PathID", 0) != 0: continue
            sp = d.get("m_Script", {}); sk = (o.assets_file.name, sp.get("m_FileID"), sp.get("m_PathID"))
            if sk not in scripts:
                try:
                    s = o.read().m_Script.read(); scripts[sk] = (s.m_Namespace + "." if s.m_Namespace else "") + s.m_ClassName
                except Exception: scripts[sk] = None
            data = {k: clean(v, ext) for k, v in d.items() if k not in ("m_GameObject", "m_Script", "m_Name", "m_Enabled", "m_ObjectHideFlags", "m_EditorHideFlags", "m_EditorClassIdentifier")}
            rec = {"key": key, "name": d.get("m_Name"), "class": scripts[sk], "asset": cmap.get(key), "data": data}
            s = json.dumps(rec, default=str)
            if len(s) > 400000:
                n["big"] += 1; rec["data"] = {"too_big": len(s), "keys": list(data)[:100]}; s = json.dumps(rec, default=str)
            fa.write(s + "\n"); n["mono"] += 1
        elif t == "Material":
            d = o.read_typetree()
            sp = d.get("m_SavedProperties", {})
            rec = {"key": key, "name": d.get("m_Name"), "asset": cmap.get(key), "shader": ref(d.get("m_Shader", {}), ext),
                   "keywords": d.get("m_ValidKeywords") or d.get("m_ShaderKeywords"), "queue": d.get("m_CustomRenderQueue"),
                   "floats": {k: round(v, 5) for k, v in sp.get("m_Floats", [])},
                   "colors": {k: clean(v, ext) for k, v in sp.get("m_Colors", [])},
                   "textures": {k: {"tex": ref(v["m_Texture"], ext), "scale": [v["m_Scale"]["x"], v["m_Scale"]["y"]], "offset": [v["m_Offset"]["x"], v["m_Offset"]["y"]]}
                                for k, v in sp.get("m_TexEnvs", []) if v["m_Texture"].get("m_PathID")}}
            try:
                sh = o.read().m_Shader.read(); rec["shader_name"] = sh.m_ParsedForm.m_Name
            except Exception: pass
            fm.write(json.dumps(rec, default=str) + "\n"); n["mat"] += 1
        else:
            d = o.read()
            rec = {"key": key, "name": d.m_Name, "asset": cmap.get(key)}
            for k in ("m_FontSize", "m_LineSpacing", "m_Ascent", "m_Descent", "m_FontNames", "m_CharacterSpacing", "m_CharacterPadding"):
                if hasattr(d, k): rec[k] = getattr(d, k)
            data = bytes(getattr(d, "m_FontData", b"") or b"")
            if data:
                ext_ = ".otf" if data[:4] == b"OTTO" else ".ttf"
                fn = f"{d.m_Name}_{o.path_id}{ext_}".replace("/", "_"); open(outdir + "/fonts/" + fn, "wb").write(data); rec["file"] = fn; rec["bytes"] = len(data)
            ff.write(json.dumps(rec, default=str) + "\n"); n["font"] += 1
    except Exception as e:
        n["skip"] += 1
        if n["skip"] < 20: print("skip", t, key, repr(e)[:200], flush=True)
    tot = n["mono"] + n["mat"] + n["font"]
    if tot and tot % 5000 == 0: print(n, flush=True)
print("finished", n, flush=True)
