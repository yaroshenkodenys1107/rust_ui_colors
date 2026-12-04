# Effects

What Rust puts on top of its colours: blur behind panels, grain, tint, glow, fades, shadows and outlines.
Read on 2026-12-03 from the Rust client's `Bundles/shared/content.bundle` with UnityPy. All numbers are in `effects.json`.

## How a Rust panel is built

A Rust panel is rarely a flat colour. It is usually 3 layers:

1. **Blur:** a material that blurs the game world behind the panel and tints it (the tables below).
2. **Colour:** the panel colour from `../main/` or `../all/`, often half transparent, so the blur shows through.
3. **Texture:** the sprite the colour is painted on. `assets/content/ui/ui.background.tile.psd` gives fine grain, `assets/content/ui/ui.background.transparent.linear.psd` a fade. Both are described at the end.

In a Carbon or Oxide plugin you pick them like this:

```csharp
new CuiImageComponent {
    Color = "0.169 0.161 0.141 0.8",                          // colour, 80% opacity
    Material = "assets/content/ui/uibackgroundblur.mat",      // blur behind
    Sprite = "assets/content/ui/ui.background.tile.psd"       // grain on top
}
```

## Blur materials

`Size` is how strong the blur is (bigger = softer). `ColorAmount` is how much of the world's colour stays (1 = all, 0 = grey). `AlphaBlur` 1 means the blur follows the panel's opacity. `Spread` widens the blur. `Color` tints the blurred world (white = no tint).

| Material | Shader | Size | Spread | ColorAmount | AlphaBlur | Tint |
|---|---|---|---|---|---|---|
| `assets/content/ui/gameui/gameui.blur.modal.mat` | UI/Background Blur | 2.58 |  | 0.971 | 1.0 | 2B2924 |
| `assets/content/ui/uibackgroundblur-connectmodal.mat` | UI/Background Blur | 5.0 |  | 0.95 | 1.0 | 111111 |
| `assets/content/ui/uibackgroundblur-devtools old.mat` | UI/Background Blur | 1.9 | 4.0 | 1.0 | 1.0 | FFFFFF |
| `assets/content/ui/uibackgroundblur-genericpopup.mat` | UI/Background Blur | 1.6 |  | 1.0 | 1.0 | FFFFFF |
| `assets/content/ui/uibackgroundblur-ingamemenu.mat` | UI/Background Blur | 3.99 |  | 1.0 | 1.0 | FFFFFF |
| `assets/content/ui/uibackgroundblur-mainmenu.mat` | UI/Background Blur | 0.0 |  | 0.805 | 1.0 | FFFFFF |
| `assets/content/ui/uibackgroundblur-menuchat.mat` | UI/Background Blur | 10.2 |  | 1.0 | 1.0 | FFFFFF |
| `assets/content/ui/uibackgroundblur-notice.mat` | UI/Background Blur | 1.52 |  | 0.307 | 0.0 | FFFFFF |
| `assets/content/ui/uibackgroundblur-otherpages.mat` | UI/Background Blur | 8.0 |  | 1.0 | 1.0 | 1D1D1D |
| `assets/content/ui/uibackgroundblur-rustplus.mat` | UI/Background Blur | 1.79 |  | 0.92 | 1.0 | 35312B |
| `assets/content/ui/uibackgroundblur.mat` | UI/Background Blur | 11.78 |  | 1.0 | 1.0 | FFFFFF |
| `assets/content/ui/uibackgroundblur_default.mat` | UI/Background Blur | 4.0 |  | 1.0 | 1.0 | FFFFFF |
| `assets/content/ui/uibackgroundblur-cart.mat` | UI/Background Blur Spread | 2.82 | 2.0 | 1.0 | 1.0 | FFFFFF |
| `assets/content/ui/uibackgroundblur-devtools.mat` | UI/Background Blur Spread | 1.9 | 2.0 | 1.0 | 1.0 | FFFFFF |
| `assets/content/ui/uibackgroundblur-newdialog.mat` | UI/Background Blur Spread | 1.9 | 2.0 | 1.0 | 1.0 | FFFFFF |
| `assets/content/ui/uibackgroundblur-skinviewer.mat` | UI/Background Blur Spread | 2.42 | 2.0 | 1.0 | 1.0 | FFFFFF |
| `assets/content/ui/uibackgroundblur-storeoverlaypage.mat` | UI/Background Blur Spread | 1.27 | 1.98 | 1.0 | 1.0 | FFFFFF |
| `assets/bundled/prefabs/ui/menu2/_pages/store/_assets/shaders/ui_skinviewerbgblur.mat` | UI/BlurredSprite | 9.0 | 1.0 | 1.0 | 0.0 | 000000/0 |
| `assets/bundled/prefabs/ui/menu2/_pages/store/_assets/shaders/ui_storebgblur.mat` | UI/BlurredSprite | 5.2 | 2.81 | 1.0 | 0.0 | 000000/6 |
| `assets/content/ui/optimisedblur/blur_menu.mat` | UI/OptimisedBlur | 2.45 |  | 0.9 | 0.574 | 6A6969 |
| `assets/content/ui/optimisedblur/blur_menu_modal.mat` | UI/OptimisedBlur | 2.4 |  | 1.0 | 0.574 | 4D4A4A |
| `assets/content/ui/optimisedblur/blur_menu_modal_backing.mat` | UI/OptimisedBlur | 3.84 |  | 1.0 | 0.574 | 111111 |
| `assets/content/ui/uibackgroundblur-optimised.mat` | UI/OptimisedBlur | 7.4 |  | 1.0 | 1.0 | 434343 |

Note: `uibackgroundblur.mat` (Size 11.78) is the strongest common blur, `uibackgroundblur-ingamemenu.mat` (3.99) is the in-game menu, `gameui.blur.modal.mat` tints the world to the panel colour 2B2924.

## Other UI materials

Only the materials that change how a colour looks (tint, grey, glow, fog, vignette) are listed here. Masks, map, compass, foil, scope and screen overlays are kept privately.

| Material | Shader | What it does | Numbers | Colours | Textures |
|---|---|---|---|---|---|
| `assets/icons/iconmaterial.mat` | UI/Colourize | item icons |  | Color FFFFFF |  |
| `assets/icons/fogofwar.mat` | UI/Fog Of War | map fog |  | Color 2B2924 |  |
| `assets/content/ui/gameui/retrocomputer/screen_additive_green.mat` | UI/HDR Font | glowing text (namefontmaterial.mat) |  | Color [0.217, 2.388, 0.228] |  |
| `assets/content/ui/namefontmaterial.mat` | UI/HDR Font | glowing text (namefontmaterial.mat) |  | Color [1.037, 1.037, 1.037] |  |
| `assets/content/ui/nms_font_red.mat` | UI/HDR Font | glowing text (namefontmaterial.mat) |  | Color [2.996, 0.0, 0.0] |  |
| `assets/icons/greyout.mat` | UI/Unlit/Transparent | a flat picture, no light | Strength 0.2 | Color FFFFFF | greyout |
| `assets/bundled/prefabs/ui/apartmentterminal/_assets/ui_vignette.mat` | UI/Vignette | dark edges | VignetteFadeAlpha 0.0, VignetteInner 1.391, VignetteIntensity 0.01, VignetteOuter 0.0 | Color FFFFFF, VignetteColor 4D5B5B |  |

## UI textures found (numbers only)

`mean` is the average RGBA (0 to 1), `lum std` is how grainy it is (0 = smooth).

| Name | Size | 9-slice border | Mean RGBA | Lum std | Alpha range |
|---|---|---|---|---|---|
| UI.FriendAvatarGradient | 128x128 |  | [0.0111, 0.0111, 0.0111, 0.2394] | 0.055 | 0.0 to 0.9882 |
| premium_background | 256x64 |  | [0.7157, 0.6889, 0.7817, 0.9987] | 0.0906 | 0.9961 to 1.0 |
| Background | 32x32 | [10.0, 10.0, 10.0, 10.0] | [0.592, 0.592, 0.592, 0.71] | 0.3114 | 0.0 to 1.0 |
| devpanelbg | 32x32 |  | [0.1804, 0.1804, 0.1804, 1.0] | 0.0 | 1.0 to 1.0 |
| fulltransparent | 32x32 |  | [0.0, 0.0, 0.0, 0.0039] | 0.0 | 0.0039 to 0.0039 |
| UI.Icon.Rust | 256x256 |  | [0.7147, 0.234, 0.1594, 1.0] | 0.099 | 1.0 to 1.0 |
| UI.White | 64x64 |  | [1.0, 1.0, 1.0, 0.9385] | 0.0 | 0.0 to 1.0 |
| Background | 32x32 |  | [0.5923, 0.5923, 0.5923, 0.71] | 0.3108 | 0.0 to 1.0 |
| circle_gradient | 256x256 |  | [0.2138, 0.2138, 0.2138, 0.1906] | 0.406 | 0.0 to 0.9961 |
| UI.CircleGradient | 256x256 |  | [0.015, 0.015, 0.015, 0.2509] | 0.1086 | 0.0 to 0.9961 |
| square_gradient | 256x256 |  | [0.0131, 0.0131, 0.0131, 0.6508] | 0.1093 | 0.0 to 1.0 |
| skinviewer_bg_blurred | 512x288 |  | [0.1202, 0.0917, 0.077, 1.0] | 0.062 | 1.0 to 1.0 |

## The grain and the texture sprites

Read on 2026-12-04 from the Rust client's `Bundles/shared/textures.4.bundle` (sprites) and
`Bundles/shared/assetscenes.bundle` (the screens that use them), game update of 2026-12-03.

**Yes, there is grain.** `ui.background.tile.psd` is a 512 x 512 picture of fine grey noise. Every pixel is a grey
between 78% and 100% white (average 97.3%), fully opaque. Unity multiplies it by the element's colour, so the
element gets tiny darker specks. Because the noise is so light, the grain is only visible on dark or bright
colours, and very faint at low opacity. On a pure white element it looks like plain white.

| Sprite | Size | 9-slice border | What it is |
|---|---|---|---|
| `assets/content/ui/ui.background.tile.psd` | 512 x 512 | none | fine grey noise, grey 0.78 to 1.0, average 0.973: **the grain** |
| `assets/content/ui/ui.background.tiletex.psd` | 512 x 512 | none | the same noise picture as the tile |
| `assets/content/ui/ui.background.tileclothing.png` | 512 x 512 | none | a white T-shirt shape on transparent: the mark in clothing slots |
| `assets/content/ui/ui.background.transparent.linear.psd` | 1024 x 1024 | none | a fade, alpha 0 to 1, with the same noise (grey 0.48 to 1.0) |
| `assets/content/ui/ui.background.transparent.linearltr.tga` | 1024 x 1024 | none | a fade from left to right, alpha 0 to 0.95, with noise |
| `assets/content/ui/ui.background.transparent.radial.psd` | 1024 x 1024 | none | a fade from the middle, with noise |
| `assets/content/ui/ui.background.rounded.png` | 128 x 128 | 40 on each side | white, rounded corners, no noise |
| `assets/content/ui/ui.background.rounded.top.png` | 128 x 64 | 40, 0, 40, 40 | white, only the top corners rounded |
| `assets/content/ui/ui.background.rounded.pixelated.png` | 16 x 16 | 6 on each side | white, small pixel-style corners |
| `assets/content/ui/roundedbutton.png` | 256 x 65 | none | white rounded button shape |

## How the inventory and loot cells are built

These are the elements of the game's own inventory and loot screens. Format: element name, sprite, colour.

| Element | Sprite | Colour | Count in the screens |
|---|---|---|---|
| Slot background (`backgroundImage`) | `ui.background.tile.psd` (grain), sliced | `F7EBE1/4` (exactly 3.5%) | 976 |
| Clothing slot mark (`backgroundUnderlay`) | `ui.background.tileclothing.png` (T-shirt) | `BAB1A8/6` (5.9%) | 771 |
| Loot grid behind the slots (`LootGrid`, `LootGrid_Input`, `_Output`, `_Fuel`) | `ui.background.tile.psd` (grain) | `1D201F/56` | 70 |
| Loot header (`Loot.Header`) | `ui.background.tile.psd` (grain) | `F7EBE1/4` | 38 |
| Title background (`TitleBackground`) | none | `BAB1A8/4` | 14 |
| Label background | none | `000000/63` or `000000/32` | 48 |
| Plain background (`Background`) | none | `222222` | 2185 |

So a loot cell is: a dark grainy grid (`1D201F` at 56%) and on it each cell as a very faint warm white grain
(`F7EBE1` at 3.5%). The grain comes from the sprite, not from a material. The blur behind comes from the panel the
loot screen sits on.

In CUI:

```csharp
// The grid behind the cells
new CuiImageComponent { Color = "0.114 0.125 0.122 0.56", Sprite = "assets/content/ui/ui.background.tile.psd" };
// One cell
new CuiImageComponent { Color = "0.969 0.922 0.882 0.035", Sprite = "assets/content/ui/ui.background.tile.psd" };
```
