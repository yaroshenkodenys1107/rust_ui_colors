# Materials that change a colour

Read on 2026-12-04 from the Rust CLIENT game files (game update of 2026-12-03): the screens in `assetscenes.bundle` and `ui/store.bundle`, the materials in `content.bundle`.

Only the materials on the game's screens that change how a colour looks: blur behind, icon tint, glow, fade, vignette, dither and fog tint.

25 materials. "Used" counts elements. Values are the ones in the material file; settings that are only defaults of the shader are left out. Colours above 1.0 are HDR (they glow). Any of these paths can be tried in a CUI image's `Material` field.

| Material | Used | Shader | What it does | Settings |
|---|---|---|---|---|
| `assets/icons/iconmaterial.mat` | 16983 | UI/Colourize | The default material of icons: the picture is tinted by the element colour. Used on most item and UI icons. | _Color FFFFFF |
| `assets/content/ui/uibackgroundblur-genericpopup.mat` | 490 | UI/Background Blur | Blurs the game behind the element. `_Size` is the blur strength, `_ColorAmount` how much colour stays (1 = all), `_Color` a tint. | _AlphaBlur 1.0, _ColorAmount 1.0, _Size 1.6; _Color FFFFFF |
| `assets/content/ui/uibackgroundblur.mat` | 431 | UI/Background Blur | Blurs the game behind the element. `_Size` is the blur strength, `_ColorAmount` how much colour stays (1 = all), `_Color` a tint. | _AlphaBlur 1.0, _ColorAmount 1.0, _Size 11.78; _Color FFFFFF |
| `assets/content/ui/uibackgroundblur-ingamemenu.mat` | 50 | UI/Background Blur | Blurs the game behind the element. `_Size` is the blur strength, `_ColorAmount` how much colour stays (1 = all), `_Color` a tint. | _AlphaBlur 1.0, _ColorAmount 1.0, _Size 3.99; _Color FFFFFF |
| `assets/content/ui/uibackgroundblur-cart.mat` | 15 | UI/Background Blur Spread | Background blur with an extra `_Spread` (wider, softer blur). | _AlphaBlur 1.0, _ColorAmount 1.0, _Size 2.82, _Spread 2.0; _Color FFFFFF |
| `assets/content/ui/uibackgroundblur-newdialog.mat` | 10 | UI/Background Blur Spread | Background blur with an extra `_Spread` (wider, softer blur). | _AlphaBlur 1.0, _ColorAmount 1.0, _Size 1.9, _Spread 2.0; _Color FFFFFF |
| `assets/bundled/prefabs/ui/menu2/_pages/store/_assets/shaders/ui_skinviewerbgblur.mat` | 8 | UI/BlurredSprite | Blurs the element's own picture (`_BlurPixels`). | _AlphaBlur 0.0, _BlurPixels 9.0, _Saturation 1.0, _Spread 1.0, _SpriteAlpha 0.0 |
| `assets/bundled/prefabs/ui/menu2/_shaders/uidithered.mat` | 8 | UI/Dithered | Dither pattern. | _DitherStrength 1.0; _Color FFFFFF |
| `assets/content/ui/uibackgroundblur-menuchat.mat` | 4 | UI/Background Blur | Blurs the game behind the element. `_Size` is the blur strength, `_ColorAmount` how much colour stays (1 = all), `_Color` a tint. | _AlphaBlur 1.0, _ColorAmount 1.0, _Size 10.2; _Color FFFFFF |
| `assets/content/ui/uibackgroundblur-devtools.mat` | 4 | UI/Background Blur Spread | Background blur with an extra `_Spread` (wider, softer blur). | _AlphaBlur 1.0, _ColorAmount 1.0, _Size 1.9, _Spread 2.0; _Color FFFFFF |
| `assets/content/ui/uibackgroundblur-premiumlight.mat` | 4 | UI/Background Blur Spread | Background blur with an extra `_Spread` (wider, softer blur). | _AlphaBlur 1.0, _ColorAmount 1.0, _Size 2.82, _Spread 2.0; _Color FFFFFF |
| `assets/content/ui/uibackgroundblur-premiumsub.mat` | 4 | UI/Background Blur Spread | Background blur with an extra `_Spread` (wider, softer blur). | _AlphaBlur 1.0, _ColorAmount 1.0, _Size 5.19, _Spread 3.25; _Color FFFFFF |
| `assets/content/ui/uibackgroundblur-connectmodal.mat` | 3 | UI/Background Blur | Blurs the game behind the element. `_Size` is the blur strength, `_ColorAmount` how much colour stays (1 = all), `_Color` a tint. | _AlphaBlur 1.0, _ColorAmount 0.95, _Size 5.0; _Color 111111 |
| `assets/content/ui/uibackgroundblur-optimised.mat` | 3 | UI/OptimisedBlur | A cheaper background blur; `_Color` darkens it. | _AlphaBlur 1.0, _ColorAmount 1.0, _Size 7.4; _Color 434343 |
| `assets/content/ui/uibackgroundblur-otherpages.mat` | 2 | UI/Background Blur | Blurs the game behind the element. `_Size` is the blur strength, `_ColorAmount` how much colour stays (1 = all), `_Color` a tint. | _AlphaBlur 1.0, _ColorAmount 1.0, _Size 8.0; _Color 1D1D1D |
| `assets/content/ui/uibackgroundblur-devtools old.mat` | 2 | UI/Background Blur | Blurs the game behind the element. `_Size` is the blur strength, `_ColorAmount` how much colour stays (1 = all), `_Color` a tint. | _AlphaBlur 1.0, _ColorAmount 1.0, _Size 1.9, _Spread 4.0; _Color FFFFFF |
| `assets/content/ui/gameui/retrocomputer/screen_additive_green.mat` | 2 | UI/HDR Font | Very bright (HDR) colour for glowing screen text. | _Color HDR 0.22 2.39 0.23 |
| `assets/content/ui/uibackgroundblur-rustplus.mat` | 2 | UI/Background Blur | Blurs the game behind the element. `_Size` is the blur strength, `_ColorAmount` how much colour stays (1 = all), `_Color` a tint. | _AlphaBlur 1.0, _ColorAmount 0.92, _Size 1.79; _Color 35312B |
| `assets/scenes/release/skinviewer/uiedgefade.mat` | 2 | UI/Edge Fade | Fades the edges. | _EdgeFadeWidth 0.05, _EmissionFresnel 0.0, _EmissionFresnelInvert 0.0, _EmissionFresnelPower 1.0, _EnergyConservingSpecularColor 1.0, _Ior 1.5, _MaterialType 0.0, _Refraction 0.0; _Color FFFFFF, _RendererColor FFFFFF, _SpecColor 333333, _TransmissionColor 000000, _TransmittanceColor FFFFFF |
| `assets/content/ui/uibackgroundblur-mainmenu.mat` | 1 | UI/Background Blur | Blurs the game behind the element. `_Size` is the blur strength, `_ColorAmount` how much colour stays (1 = all), `_Color` a tint. | _AlphaBlur 1.0, _ColorAmount 0.805, _Size 0.0; _Color FFFFFF |
| `assets/bundled/prefabs/ui/apartmentterminal/_assets/ui_vignette.mat` | 1 | UI/Vignette | Dark edges around the screen. | _Disable_Proc_Instancing 0.0, _EmissionBlinkFrequency 0.0, _EmissionBlinkMax 1.0, _EmissionBlinkMin 0.0, _EmissionBlinkPower 1.0, _EmissionFresnel 0.0, _EmissionFresnelInvert 0.0, _EmissionFresnelPower 1.0; _Color FFFFFF, _SpecColor 333333, _TransmissionColor 000000, _TransmittanceColor FFFFFF, _VignetteColor 4D5B5B |
| `assets/content/ui/optimisedblur/blur_menu_modal.mat` | 1 | UI/OptimisedBlur | A cheaper background blur; `_Color` darkens it. | _Alpha 1.0, _AlphaBlur 0.574, _ColorAmount 1.0, _Downsample 1.0, _EmissionFresnel 0.0, _EmissionFresnelInvert 0.0, _EmissionFresnelPower 1.0, _EnergyConservingSpecularColor 1.0; _Color 4D4A4A, _SpecColor 333333, _TransmissionColor 000000, _TransmittanceColor FFFFFF |
| `assets/icons/fogofwar.mat` | 1 | UI/Fog Of War | The map's unexplored fog, tinted with the panel colour 2B2924. | _Color 2B2924; _MainTex black.png |
| `assets/content/ui/uibackgroundblur_default.mat` | 1 | UI/Background Blur | Blurs the game behind the element. `_Size` is the blur strength, `_ColorAmount` how much colour stays (1 = all), `_Color` a tint. | _AlphaBlur 1.0, _ColorAmount 1.0, _Size 4.0; _Color FFFFFF |
| `assets/content/ui/optimisedblur/blur_menu_modal_backing.mat` | 1 | UI/OptimisedBlur | A cheaper background blur; `_Color` darkens it. | _Alpha 1.0, _AlphaBlur 0.574, _ColorAmount 1.0, _Downsample 1.0, _EmissionFresnel 0.0, _EmissionFresnelInvert 0.0, _EmissionFresnelPower 1.0, _EnergyConservingSpecularColor 1.0; _Color 111111, _SpecColor 333333, _TransmissionColor 000000, _TransmittanceColor FFFFFF |

## The ones a plugin uses most

1. `assets/content/ui/uibackgroundblur-ingamemenu.mat`: soft blur behind a panel (strength 3.99). The usual choice.
2. `assets/content/ui/uibackgroundblur.mat`: strong blur (11.78), full-screen menus.
3. `assets/content/ui/uibackgroundblur-genericpopup.mat`: light blur (1.6) for small popups. The most used blur on the screens.
4. `assets/icons/iconmaterial.mat`: icons tinted by the element colour.
5. `assets/icons/greyout.mat`: greys out a locked thing (see README.md).
