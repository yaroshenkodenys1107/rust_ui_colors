# Sums up the screen data (ui_tree.jsonl) into the facts of the design system.
# Every style is a combination of settings, counted, with up to 4 example element paths.
# Usage: analyze_tree.py ui_tree.jsonl names.json out.json
#   names.json maps "CAB-xxx#pathid" -> asset name (content and texture bundles together)
import json, sys, collections
tree, names_f, out_f = sys.argv[1], sys.argv[2], sys.argv[3]
names = json.load(open(names_f))

def nm(r):
    if not r: return None
    n = names.get(r)
    if n: return n.rsplit("/", 1)[-1]
    return r if not r.startswith("self#") else "local"
def hx(c):
    if not c: return None
    r, g, b, a = [max(0, min(1, float(x))) for x in c]
    s = "%02X%02X%02X" % (round(r * 255), round(g * 255), round(b * 255))
    return s if a >= 0.9999 else s + "/" + ("%.2f" % (a * 100)).rstrip("0").rstrip(".")
def num(v, d=2):
    try: return round(float(v), d)
    except Exception: return v
def rgba(d):
    if isinstance(d, dict) and {"r", "g", "b", "a"} <= set(d): return [d["r"], d["g"], d["b"], d["a"]]
    return d

groups = collections.defaultdict(lambda: collections.defaultdict(lambda: {"n": 0, "ex": []}))
screens = collections.defaultdict(lambda: {"elements": 0, "file": None, "size": None})
glyphs = collections.Counter()
sprites_used = collections.Counter()
colors = collections.defaultdict(lambda: {"n": 0, "roles": collections.Counter()})
def scan_colors(v, role, depth=0):
    if depth > 4: return
    if isinstance(v, list) and len(v) == 4 and all(isinstance(x, (int, float)) for x in v):
        h = hx(v); colors[h]["n"] += 1; colors[h]["roles"][role] += 1
    elif isinstance(v, dict):
        if {"r", "g", "b", "a"} <= set(v): scan_colors(rgba(v), role, depth + 1)
        else:
            for k2, x in v.items(): scan_colors(x, role + "." + k2 if depth < 1 else role, depth + 1)

def add(group, key, path, text=None):
    g = groups[group][json.dumps(key, sort_keys=True)]
    g["n"] += 1
    if len(g["ex"]) < 4: g["ex"].append(path + (f'  "{text[:40]}"' if text else ""))

TEXT = {"RustFlexText", "RustText", "TextMeshProUGUI", "TextMeshPro", "RTLTMP_InputField"}
for line in open(tree):
    r = json.loads(line)
    path = r["path"]
    root = path[:path.index(".prefab") + 7] if path.startswith("assets/") and ".prefab" in path else path.split("/")[0]
    sc = screens[root]; sc["elements"] += 1; sc["file"] = r["file"]
    if path == root or (root.endswith(".prefab") and path.count("/") == root.count("/") + 1 and sc["size"] is None): sc["size"] = r["size"]
    size = [num(x, 1) for x in r["size"]]
    for p in r["parts"]:
        k = p["kind"]
        if p.get("m_Enabled") == 0: continue
        for f, v in p.items():
            if f in ("m_fontColorGradient", "m_RaycastPadding"): continue
            if f.startswith("_embedded") and not p.get("_useCustomStyle"): continue
            if "olor" in f or f in ("Bg", "Fg", "Icon", "color", "Color") or f.startswith("_embedded") or (isinstance(v, list) and len(v) == 4):
                scan_colors(v, k + "." + f)
        if k in TEXT and "m_fontSize" in p:
            add("text", {"font": nm(p.get("m_fontAsset")), "size": num(p.get("m_fontSize")), "style": p.get("m_fontStyle"),
                         "color": hx(p.get("m_fontColor")), "align": p.get("m_HorizontalAlignment", p.get("m_textAlignment")),
                         "spacing": num(p.get("m_characterSpacing")), "auto": [num(p.get("m_fontSizeMin")), num(p.get("m_fontSizeMax"))] if p.get("m_enableAutoSizing") else None,
                         "kind": k}, path, p.get("text"))
            add("font_use", {"font": nm(p.get("m_fontAsset")), "material": nm(p.get("m_sharedMaterial"))}, path)
        elif k == "RustIcon":
            t = p.get("text") or ""
            for ch in t: glyphs["U+%04X" % ord(ch)] += 1
            add("icon_glyph", {"font": nm(p.get("m_fontAsset")), "size": num(p.get("m_fontSize")), "color": hx(p.get("m_fontColor"))}, path)
        elif k == "Text" and isinstance(p.get("m_FontData"), dict):
            fd = p["m_FontData"]
            add("text_legacy", {"size": fd.get("m_FontSize"), "style": fd.get("m_FontStyle"), "align": fd.get("m_Alignment"), "color": hx(p.get("m_Color")),
                                "bestfit": [fd.get("m_MinSize"), fd.get("m_MaxSize")] if fd.get("m_BestFit") else None}, path, p.get("text"))
        elif k in ("Image", "RawImage"):
            s = nm(p.get("m_Sprite") or p.get("m_Texture"))
            if s: sprites_used[s] += 1
            add("image", {"sprite": s, "type": p.get("m_Type"), "color": hx(p.get("m_Color")), "material": nm(p.get("m_Material")),
                          "ppu": num(p.get("m_PixelsPerUnitMultiplier"))}, path)
        elif k in ("Outline", "Shadow"):
            add(k.lower(), {"color": hx(p.get("m_EffectColor")), "distance": p.get("m_EffectDistance"), "graphic_alpha": p.get("m_UseGraphicAlpha")}, path)
        elif k == "UIShadow":
            add("uishadow", {"style": p.get("m_Style"), "blur": num(p.get("m_BlurFactor")), "color": hx(p.get("m_EffectColor")), "distance": p.get("m_EffectDistance")}, path)
        elif k == "TrueShadow":
            add("trueshadow", {"size": num(p.get("size")), "spread": num(p.get("spread")), "angle": num(p.get("offsetAngle")), "distance": num(p.get("offsetDistance")),
                               "color": hx(p.get("color")), "inset": p.get("inset"), "blend": p.get("blendMode")}, path)
        elif k == "UIGradient":
            add("gradient", {"dir": p.get("m_Direction"), "c1": hx(p.get("m_Color1")), "c2": hx(p.get("m_Color2")), "c3": hx(p.get("m_Color3")), "c4": hx(p.get("m_Color4")),
                             "rot": num(p.get("m_Rotation")), "off1": num(p.get("m_Offset1"), 3), "off2": num(p.get("m_Offset2"), 3), "style": p.get("m_GradientStyle")}, path)
        elif k == "UIBorder":
            add("border", {"sides": [num(p.get(x)) for x in ("top", "right", "bottom", "left")], "color": hx(p.get("color")),
                           "radius": [num(p.get(x)) for x in ("topLeftRadius", "topRightRadius", "bottomRightRadius", "bottomLeftRadius")]}, path)
        elif k == "SquareBorder":
            add("square_border", {"size": num(p.get("Size")), "color": hx(p.get("Color"))}, path)
        elif k == "UIRoundedCorners":
            add("rounded_corners", {"radius": [num(p.get(x)) for x in ("topLeft", "topRight", "bottomRight", "bottomLeft")]}, path)
        elif k == "UICornerCut":
            add("corner_cut", {x: num(v) if isinstance(v, (int, float)) else v for x, v in p.items() if x not in ("kind", "m_Enabled")}, path)
        elif k in ("UIBackgroundBlur", "UIBlurCanvasesBehind"):
            add("blur", {"kind": k, "amount": num(p.get("amount")), "size": num(p.get("blurSize"))}, path)
        elif k == "CanvasGroup":
            add("canvas_group", {"alpha": num(p.get("m_Alpha")), "interactable": p.get("m_Interactable"), "blocks": p.get("m_BlocksRaycasts")}, path)
        elif k == "RectMask2D":
            add("rect_mask", {"padding": p.get("m_Padding"), "softness": p.get("m_Softness")}, path)
        elif k == "GridLayoutGroup":
            pd = p.get("m_Padding", {})
            add("grid", {"cell": [num(x, 1) for x in p.get("m_CellSize", [])], "spacing": p.get("m_Spacing"),
                         "padding": [pd.get("m_Left"), pd.get("m_Right"), pd.get("m_Top"), pd.get("m_Bottom")], "constraint": [p.get("m_Constraint"), p.get("m_ConstraintCount")]}, path)
        elif k in ("VerticalLayoutGroup", "HorizontalLayoutGroup"):
            pd = p.get("m_Padding", {})
            add("layout", {"kind": k[:-11], "spacing": num(p.get("m_Spacing")), "padding": [pd.get("m_Left"), pd.get("m_Right"), pd.get("m_Top"), pd.get("m_Bottom")],
                           "align": p.get("m_ChildAlignment")}, path)
        elif k == "FlexElement":
            pd = p.get("Padding", {})
            if any(pd.values()) or p.get("Gap"):
                add("flex", {"dir": p.get("FlexDirection"), "gap": num(p.get("Gap")), "padding": [num(pd.get(x)) for x in ("left", "right", "top", "bottom")],
                             "justify": p.get("JustifyContent"), "align": p.get("AlignItems")}, path)
        elif k == "LayoutElement":
            add("layout_element", {"min": [num(p.get("m_MinWidth")), num(p.get("m_MinHeight"))], "pref": [num(p.get("m_PreferredWidth")), num(p.get("m_PreferredHeight"))],
                                   "flex": [num(p.get("m_FlexibleWidth")), num(p.get("m_FlexibleHeight"))]}, path)
        elif k in ("RustButton", "RustInput", "RustToggle", "RustSlider", "RustImageButton", "RustOption"):
            st = {"kind": k, "style": nm(p.get("_styles")), "size": size}
            if p.get("_useCustomStyle"):
                st["custom"] = {s: {c: hx(rgba(p[s].get(c))) for c in ("Bg", "Fg", "Icon")} for s in ("_embeddedNormal", "_embeddedHovered", "_embeddedPressed", "_embeddedDisabled") if isinstance(p.get(s), dict)}
            add("control", st, path)
        elif k in ("Toggle", "Slider", "Button", "Scrollbar", "Dropdown", "InputField", "TMP_InputField"):
            cs = p.get("m_Colors", {})
            add("unity_control", {"kind": k, "size": size, "transition": p.get("m_Transition"),
                                  "colors": [hx(rgba(cs.get(x))) for x in ("m_NormalColor", "m_HighlightedColor", "m_PressedColor", "m_SelectedColor", "m_DisabledColor")] if cs else None,
                                  "fade": num(cs.get("m_FadeDuration")) if cs else None}, path)
        elif k == "ItemIcon":
            add("item_icon", {x: (hx(v) if isinstance(v, list) and len(v) == 4 else v) for x, v in p.items() if "olor" in x or x in ("size",)} | {"size": size}, path)
        elif k == "LootGrid" or k == "Tooltip":
            add(k.lower(), {x: (hx(v) if isinstance(v, list) and len(v) == 4 else v) for x, v in p.items() if isinstance(v, (int, float, list, str)) and x not in ("kind", "m_Enabled", "text")}, path)

out = {"screens": {k: v for k, v in sorted(screens.items(), key=lambda x: -x[1]["elements"])},
       "glyphs": dict(glyphs.most_common()),
       "colors": {h: {"count": c["n"], "roles": dict(c["roles"].most_common(6))} for h, c in sorted(colors.items(), key=lambda x: -x[1]["n"])}, "sprites_used": dict(sprites_used.most_common())}
for g, d in groups.items():
    out[g] = [dict(json.loads(k), count=v["n"], examples=v["ex"]) for k, v in sorted(d.items(), key=lambda x: -x[1]["n"])]
json.dump(out, open(out_f, "w"), indent=1, default=str)
print({g: len(d) for g, d in groups.items()}, "screens", len(screens))
