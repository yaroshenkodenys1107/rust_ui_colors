# Finds every UI sprite and texture in the bundle by NAME (the container does not list them).
# Keeps names that start with "ui." or hold background, tile, gradient, rounded, noise, grain, slot, vignette, blur.
# Writes sprites.jsonl (size, 9-slice border, pixel stats). It also saves each picture as PNG (keep those private: they are Facepunch art).
import UnityPy, sys, json, os
src, outdir = sys.argv[1], sys.argv[2]
os.makedirs(outdir + "/img", exist_ok=True)
env = UnityPy.load(src)
out = open(outdir + "/sprites.jsonl", "w")
words = ("background", "tile", "gradient", "rounded", "noise", "grain", "slot", "vignette", "blur", "dither", "texture", "panel", "inventory", "loot", "transparent")
def stats(img):
    import numpy as np
    a = np.asarray(img.convert("RGBA"), dtype="float32") / 255.0
    lum = a[...,:3].mean(axis=2)
    return {"mean": [round(float(x),4) for x in a.reshape(-1,4).mean(axis=0)], "lum_std": round(float(lum.std()),4),
            "lum_min": round(float(lum.min()),4), "lum_max": round(float(lum.max()),4),
            "alpha_min": round(float(a[...,3].min()),4), "alpha_max": round(float(a[...,3].max()),4)}
seen = 0; n = 0
for obj in env.objects:
    if obj.type.name not in ("Sprite", "Texture2D"): continue
    seen += 1
    try: d = obj.read(); name = d.m_Name
    except Exception: continue
    low = name.lower()
    if not (low.startswith("ui.") or low.startswith("ui_") or any(w in low for w in words)): continue
    rec = {"name": name, "type": obj.type.name, "path_id": obj.path_id}
    try:
        if obj.type.name == "Sprite":
            rec["rect"] = [d.m_Rect.x, d.m_Rect.y, d.m_Rect.width, d.m_Rect.height]
            b = d.m_Border; rec["border"] = [b.x, b.y, b.z, b.w]; rec["ppu"] = d.m_PixelsToUnits
        else:
            rec["size"] = [d.m_Width, d.m_Height]
            ts = d.m_TextureSettings; rec["wrap"] = ts.m_WrapU; rec["filter"] = ts.m_FilterMode
        img = d.image; rec.update(stats(img))
        fn = f"{name}.{obj.type.name.lower()}.{obj.path_id}.png".replace("/", "_")
        img.save(outdir + "/img/" + fn); rec["png"] = fn
    except Exception as e:
        rec["error"] = str(e)[:200]
    out.write(json.dumps(rec) + "\n"); out.flush(); n += 1
print("seen", seen, "kept", n, flush=True)
