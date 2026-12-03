# Reads the client content.bundle: every UI material, texture and sprite under the UI and icon folders.
# Writes effects.jsonl (facts: shader, numbers, sizes, 9-slice borders, pixel stats). It also saves each picture as PNG (keep those private: they are Facepunch art).
import UnityPy, sys, json, os
src, outdir = sys.argv[1], sys.argv[2]
os.makedirs(outdir + "/img", exist_ok=True)
env = UnityPy.load(src)
out = open(outdir + "/effects.jsonl", "w")
want = ("assets/content/ui/", "assets/icons/", "assets/plugins/rust.ui/", "assets/standard assets/", "assets/content/materials/ui")
def keep(p):
    p = p.lower()
    return any(p.startswith(w) for w in want) or ("/ui/" in p and p.rsplit(".",1)[-1] in ("mat","psd","png","tga","shader","asset","jpg","exr"))
def col(c): return [round(c.r,4), round(c.g,4), round(c.b,4), round(c.a,4)]
def stats(img):
    import numpy as np
    a = np.asarray(img.convert("RGBA"), dtype="float32") / 255.0
    lum = a[...,:3].mean(axis=2)
    return {"mean": [round(float(x),4) for x in a.reshape(-1,4).mean(axis=0)],
            "lum_std": round(float(lum.std()),4), "alpha_min": round(float(a[...,3].min()),4), "alpha_max": round(float(a[...,3].max()),4)}
n = 0
for path, obj in env.container.items():
    if not keep(path): continue
    rec = {"path": path, "type": obj.type.name}
    try:
        d = obj.read()
        if obj.type.name == "Material":
            sh = d.m_Shader.read() if d.m_Shader else None
            try: rec["shader"] = sh.m_ParsedForm.m_Name
            except Exception:
                try: rec["shader"] = sh.m_Name
                except Exception: pass
            sp = d.m_SavedProperties
            rec["floats"] = {k: round(v,4) for k, v in sp.m_Floats}
            rec["colors"] = {k: col(v) for k, v in sp.m_Colors}
            tex = {}
            for k, v in sp.m_TexEnvs:
                try:
                    t = v.m_Texture.read(); tex[k] = {"name": t.m_Name, "scale": [v.m_Scale.x, v.m_Scale.y], "offset": [v.m_Offset.x, v.m_Offset.y]}
                except Exception: pass
            rec["textures"] = tex
            rec["keywords"] = getattr(d, "m_ValidKeywords", None) or getattr(d, "m_ShaderKeywords", None)
        elif obj.type.name in ("Texture2D", "Sprite"):
            rec["name"] = d.m_Name
            if obj.type.name == "Sprite":
                rec["rect"] = [d.m_Rect.x, d.m_Rect.y, d.m_Rect.width, d.m_Rect.height]
                b = d.m_Border; rec["border"] = [b.x, b.y, b.z, b.w]
                rec["ppu"] = d.m_PixelsToUnits
            else:
                rec["size"] = [d.m_Width, d.m_Height]; rec["wrap"] = getattr(d.m_TextureSettings, "m_WrapU", None)
                rec["filter"] = getattr(d.m_TextureSettings, "m_FilterMode", None)
            img = d.image
            rec.update(stats(img))
            fn = path.replace("/", "__") + "." + obj.type.name.lower() + ".png"
            img.save(outdir + "/img/" + fn); rec["png"] = fn
        else:
            rec["name"] = getattr(d, "m_Name", None)
    except Exception as e:
        rec["error"] = str(e)[:200]
    out.write(json.dumps(rec) + "\n"); out.flush(); n += 1
print("done", n, flush=True)
