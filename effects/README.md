# Effects

What Rust puts on top of its colours: blur behind panels, masks, glows, foil and screen overlays.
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

| Material | Shader | What it does | Numbers | Colours | Textures |
|---|---|---|---|---|---|
| `assets/bundled/prefabs/ui/menu2/_pages/store/skinviewer/skinviewer_backdrop.mat` | Custom/Skin Viewer Backdrop | store backdrop |  | Color FFFFFF | skinviewer_bg_blurred |
| `assets/content/ui/gameui/attackheli/hires/ah_crt_hdr.mat` | UI/AdditiveNoZTest | light that adds up (heli and launcher screens) | AllowSoftParticles 1.0, AllowVertexDisplacement 1.0, CameraInvFade 1.0, ColorMultiplier 0.31, DisplacementAmount 0.0, FadeToCamera 0.0, FrameBlendingMode 0.0, InvFade 1.0, MotionDistortionStrength 5.0, RevFresnelOpacity 0.0, RevFresnelOpacityDoubleSided 0.0, RevFresnelOpacityPower 4.0 | Color [5.992, 5.992, 5.992], DisplacementOffsetScroll 000000, EmisColor FF0000, FrameSheetTiles [8.0, 8.0, 0.0], TintColor FF0000 |  |
| `assets/content/ui/gameui/manpad/manpad_crt_hdr.mat` | UI/AdditiveNoZTest | light that adds up (heli and launcher screens) | AllowSoftParticles 1.0, AllowVertexDisplacement 1.0, CameraInvFade 1.0, ColorMultiplier 0.31, DisplacementAmount 0.0, FadeToCamera 0.0, FrameBlendingMode 0.0, InvFade 1.0, MotionDistortionStrength 5.0, RevFresnelOpacity 0.0, RevFresnelOpacityDoubleSided 0.0, RevFresnelOpacityPower 4.0 | Color [2.996, 2.996, 2.996], DisplacementOffsetScroll 000000, EmisColor FF0000, FrameSheetTiles [8.0, 8.0, 0.0], TintColor FF0000 |  |
| `assets/content/ui/ui.alphaclear.mat` | UI/AlphaClear | clears the alpha |  | Color FFFFFF |  |
| `assets/content/ui/ui.alphaclearnoztest.mat` | UI/AlphaClearNoZTest | clears the alpha |  | Color FFFFFF |  |
| `assets/bundled/prefabs/ui/menu2/_pages/home/social/_assets/ui.friendavatarmask.mat` | UI/AlphaMask | cuts the picture with a mask (round avatars) | Softness 0.01, Threshold 0.01 | Color FFFFFF | UI.FriendAvatarGradient |
| `assets/content/ui/nms_overlay.mat` | UI/AlphaMask | cuts the picture with a mask (round avatars) | ColorMultiplier 1.0, Softness 0.01, Strength 0.2, Threshold 0.5 | Color FFFFFF, TintColor FF0000 |  |
| `assets/content/ui/ui.circlemask.mat` | UI/AlphaMask | cuts the picture with a mask (round avatars) | Softness 0.01, Threshold 0.01 | Color FFFFFF | UI.CircleGradient |
| `assets/icons/iconmaterial.mat` | UI/Colourize | item icons |  | Color FFFFFF |  |
| `assets/content/ui/gameui/attackheli/hires/compassstripattackheli.mat` | UI/CompassStrip | the compass bar | CompassScroll 0.5 | Color [1.875, 0.821, 2.119] | alpha_mask |
| `assets/content/ui/gameui/compass/compassstrip.mat` | UI/CompassStrip | the compass bar | CompassScroll 0.3365 | Color BCBCBC | alpha_mask |
| `assets/bundled/prefabs/ui/menu2/_particles/hearts.mat` | UI/Default | Unity's default |  | Color BF5353 |  |
| `assets/content/ui/nms_font_black.mat` | UI/Default Font | plain text |  | Color 000000 |  |
| `assets/bundled/prefabs/ui/menu2/_pages/store/general/packs/_packs/glowing wallpaper/_assets/ui_flashlightreveal.mat` | UI/Flashlight Reveal | a torch circle that follows the mouse | Aspect 1.0, Intensity 1.0, Radius 0.24, Softness 0.102 | Color FFFFFF, MousePos 808000, RectBounds 0000FF |  |
| `assets/icons/fogofwar.mat` | UI/Fog Of War | map fog |  | Color 2B2924 |  |
| `assets/bundled/prefabs/ui/menu2/_shaders/premiumicon.mat` | UI/FoilShader | shiny foil (premium badge) | Frequency 2.0, Strength 6.0 | Centre 808000, Color FFFFFF, Rotation 000000 | premium_facepunch_icon |
| `assets/bundled/prefabs/ui/menu2/_shaders/premiumtext.mat` | UI/FoilShader | shiny foil (premium badge) | Frequency 1.5, Strength 2.3 | Centre 808000, Color FFFFFF, Rotation 000000 | premium_background |
| `assets/content/ui/gameui/retrocomputer/screen_additive_green.mat` | UI/HDR Font | glowing text (namefontmaterial.mat) |  | Color [0.217, 2.388, 0.228] |  |
| `assets/content/ui/namefontmaterial.mat` | UI/HDR Font | glowing text (namefontmaterial.mat) |  | Color [1.037, 1.037, 1.037] |  |
| `assets/content/ui/nms_font_red.mat` | UI/HDR Font | glowing text (namefontmaterial.mat) |  | Color [2.996, 0.0, 0.0] |  |
| `assets/content/ui/ui.maskclear.mat` | UI/MaskClear | clears a mask |  | Color FFFFFF |  |
| `assets/content/ui/ui.noztest.mat` | UI/NoZTest | draws on top of everything |  | Color FFFFFF |  |
| `assets/content/ui/playerpreviewremovesegments.mat` | UI/PlayerPreviewRemoveSegments | player preview |  | Color FFFFFF | UI.Icon.Rust |
| `assets/bundled/prefabs/ui/menu2/_pages/store/_assets/shaders/ui_limitedskinglow_featured.mat` | UI/SkinViewer/GlowBackground | pulsing glow behind store skins | PulseAmount 0.307, PulseSpeed 0.63, Radius 0.436, Saturation 1.366, ShimmerSpeed 0.02, ShimmerStrength 1.0, Smoothness 0.529 | ShimmerDirection -FF0000 |  |
| `assets/bundled/prefabs/ui/menu2/_pages/store/_assets/shaders/ui_skinviewerbackground.mat` | UI/SkinViewer/GlowBackground | pulsing glow behind store skins | PulseAmount 0.2, PulseSpeed 1.0, Radius 0.392, Saturation 1.0, ShimmerSpeed 0.03, ShimmerStrength 0.35, Smoothness 0.444 | ShimmerDirection FF0000 |  |
| `assets/bundled/prefabs/ui/menu2/_pages/store/_assets/shaders/ui_limitedskinglow.mat` | UI/SkinViewer/VerticalGradientGlow | gradient glow (limited skins) | PulseAmount 0.0, PulseSpeed 0.0, Radius 0.476, Saturation 1.12, ShimmerSpeed 0.01, ShimmerStrength 0.0, Smoothness 1.09 | Color FFFFFF, GradientDir -FF0000, ShimmerDirection FF0000, Vector FFFF00 |  |
| `assets/content/ui/gameui/map/maplayers.mat` | UI/Threshold Color | map layers | DebugThreshold 3.0, Gamma 1.75, Sharpness 1.0, Smoothness 0.25, Threshold 0.5 | Color FFFFFF, Color0 000000, Color1 CCCCCC |  |
| `assets/content/ui/binocular_overlay.mat` | UI/Unlit/Transparent | a flat picture, no light |  | Color FFFFFF | overlay_binocular |
| `assets/content/ui/gameui/crosshairs/markermaterial.mat` | UI/Unlit/Transparent | a flat picture, no light |  | Color FFFFFF |  |
| `assets/content/ui/helmet_slit_overlay.mat` | UI/Unlit/Transparent | a flat picture, no light |  | Color FFFFFF | overlay_helmet_slit |
| `assets/content/ui/nvg_overlay.mat` | UI/Unlit/Transparent | a flat picture, no light |  | Color FFFFFF | overlay_nvg |
| `assets/content/ui/overlay_obscurevision.mat` | UI/Unlit/Transparent | a flat picture, no light | AlphaBlur 1.0, ColorAmount 1.0, Focus -100.0, Shininess 0.653, Size 1.0, Strength 0.2 | Color 575757 | overlay_obscurevision |
| `assets/content/ui/overlay_prisonerhood.mat` | UI/Unlit/Transparent | a flat picture, no light | AlphaBlur 1.0, ColorAmount 1.0, Focus -100.0, Shininess 0.653, Size 1.0, Strength 0.2 | Color 575757 | overlay_PrisonerHood |
| `assets/icons/greyout.mat` | UI/Unlit/Transparent | a flat picture, no light | Strength 0.2 | Color FFFFFF | greyout |
| `assets/content/ui/goggle_overlay.mat` | UI/Unlit/Transparent-TimeScaled | overlays like scopes and goggles | UseUnderwaterCLip 1.0, UseUnderwaterClip 1.0 | Color FFFFFF, TilingOffset FFFF00 | overlay_scuba_dirt |
| `assets/content/ui/scope_1.mat` | UI/Unlit/Transparent-TimeScaled | overlays like scopes and goggles | UseUnderwaterClip 0.0 | Color FFFFFF, TilingOffset FFFF00 | overlay_scope_1_dirty |
| `assets/content/ui/scope_2.mat` | UI/Unlit/Transparent-TimeScaled | overlays like scopes and goggles | UseUnderwaterClip 0.0 | Color FFFFFF, TilingOffset FFFF00 | overlay_scope_2_dirty |
| `assets/bundled/prefabs/ui/apartmentterminal/_assets/ui_vignette.mat` | UI/Vignette | dark edges | VignetteFadeAlpha 0.0, VignetteInner 1.391, VignetteIntensity 0.01, VignetteOuter 0.0 | Color FFFFFF, VignetteColor 4D5B5B |  |
| `assets/content/ui/gameui/retrocomputer/screen_fill.mat` | Unlit/screenImageShader | retro screen fill | ColorMultiplier 1.5 | Color FF0000, TintColor 6FFF56 |  |
| `assets/content/ui/nms_wipe_red.mat` | Unlit/screenImageShader | retro screen fill | ColorMultiplier 1.0 | Color FF0000, TintColor FF0000 |  |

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
