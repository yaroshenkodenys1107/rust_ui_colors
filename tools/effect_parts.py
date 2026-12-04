# Collects the settings of every effect and animation part on the screens: one entry per distinct setting, counted.
import json, sys, collections
KINDS = {"UIEffect", "UITransitionEffect", "UIDissolve", "UIShiny", "UIHsvModifier", "UIFlip", "SoftMask", "SoftMaskable", "AlphaSinPulse",
         "PingPongRotate", "RotateObject", "MoveOverTime", "MoveObjectOverTime", "FlexTransition", "UI_SoftEdges", "UI_GradientMouseFollow",
         "UI_PremiumGodRays", "UI_PremiumTileHolo", "UIBlurCanvasesBehind", "UIBackgroundBlur", "UIPixelDownscale", "UICircleSimple", "PieShape",
         "UIParticle", "UI_LoadingRotate", "LocalPositionAnimation", "UIFadeOut", "DemoRootFade", "UI_StoreCartButtonAnimation",
         "UI_StoreTileLiftShadow", "UI_StoreTileAccent", "UI_Spotlight", "Mask", "RectMask2D", "UILineRenderer", "CanvasLineRenderer", "TrueShadow"}
g = collections.defaultdict(lambda: collections.defaultdict(lambda: {"n": 0, "ex": []}))
for f in sys.argv[1:-1]:
    for line in open(f):
        r = json.loads(line)
        for p in r["parts"]:
            if p["kind"] not in KINDS or p.get("m_Enabled") == 0: continue
            d = {k: v for k, v in p.items() if k not in ("kind", "m_Enabled") and not (isinstance(v, str) and ("#" in v))}
            k = json.dumps(d, sort_keys=True, default=str)
            e = g[p["kind"]][k]; e["n"] += 1
            if len(e["ex"]) < 3: e["ex"].append(r["path"])
out = {kind: sorted([dict(settings=json.loads(k), count=v["n"], examples=v["ex"]) for k, v in d.items()], key=lambda x: -x["count"]) for kind, d in g.items()}
json.dump(out, open(sys.argv[-1], "w"), indent=1)
print({k: (sum(x["count"] for x in v), len(v)) for k, v in out.items()})
