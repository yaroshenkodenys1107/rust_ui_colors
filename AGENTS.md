# Rust UI colours: guide for AI agents

Read this file before you pick colours or effects for a Rust game UI (Carbon or Oxide CUI, or a web page that should
look like the game). Every value here was read from Rust's game files (build of 2026-11-25). Do not invent colours:
take them from this file, and if a role is missing, look it up in `all/` before you guess.

## Format of the values

1. Hex is `RRGGBB`. `/NN` after it is the opacity in percent: `2B2924/85` is `2B2924` at 85%.
2. CUI wants 4 numbers from 0 to 1, separated by spaces: red, green, blue, opacity. Divide each hex byte by 255
   and round to 3 places. `5D7239` becomes `0.365 0.447 0.224 1`. `2B2924/85` becomes `0.169 0.161 0.141 0.85`.
3. CSS: `#RRGGBB` or `#RRGGBBAA`. `main/colors.css` has the main colours as CSS variables.
4. Machine-readable data: `main/colors.json` (with `cui` and `css` ready), `all/colors.json`, `all/styles.json`,
   `all/parts.json`, `all/palettes.json`, `effects/effects.json`.

## The look in one paragraph

Rust's menus are warm, dark and quiet. Panels are a warm dark brown-grey (`2B2924`), often half transparent over a
blur of the world. Text is a warm off-white (`E4DAD1`), never pure white. Green (`5D7239`) means the active,
selected or confirming thing. Red (`CD412B` or `AA4734`) means danger, removing or warning. Hover makes a thing a
little lighter, pressed makes it green or darker. Button styles have flat colours, no gradients.

## Colour roles

### Surfaces

| Role | Value | Where the game uses it |
|---|---|---|
| Panel, dialog, popup | `2B2924` (`2B2924/85` over blur) | `buttonstyle`, `container.popup.normal`, dialog panels |
| Panel, darker | `1D201F/93`, `1D201F/59` | dialog backgrounds |
| Input box | `222222` (hover `2B2B2B` or `333333`) | console, store search, chat |
| Input on a light-ink dialog | `F7EBE1/30` | rename and assign dialogs |
| Loot header, item container | `F7EBE1/4` with the grain sprite | `Loot.Header`, `ImageContainer` |
| Loot grid behind the cells | `1D201F/56` with the grain sprite | `LootGrid` |
| One inventory or loot cell | `F7EBE1/4` (3.5%) with the grain sprite | `backgroundImage` of a slot |
| Row on a list | `000000/44`, hover `111111/50` | settings tabs, vending amount buttons |
| Dark tint over the world | `000000/15` | under dialogs |
| Grey card button | `2B2B2B` or `444444` (hover `363636` or `5E5E5E`) | store popup |

### Text

| Role | Value | Notes |
|---|---|---|
| Normal text | `E4DAD1` | almost every style |
| Bright text, hover | `ECE3DB`, `F7F0EB` (pressed) | |
| Light ink on dialogs | `F7EBE1` (titles `F7EBE1/86`, body `F7EBE1/57`) | |
| Soft button text | `C9C0B8` (hover `E8DDD4`) | `buttonstyle` |
| Dim text, idle tab | `BAB1A8` | |
| Placeholder | `8A837D` | chat, search |
| Very dim, off toggle | `787160` (hover `8B836F`) | `rustbutton.toggle`, `tabcontrol.button.normal` |
| Green text | `9DBF5F`, `8EC62F`, `B5DD6F` | sell orders, store back, inputs |
| Red text | `C55A46`, `B44A36` | remove |
| Text outline | `000000` | `Outline` on HUD texts |

### Actions

| Role | Normal | Hover | Pressed | Disabled | Style name |
|---|---|---|---|---|---|
| Standard button | `2B2924` / `C9C0B8` | `33312B` / `E8DDD4` | `605C51` / `F7F0EB` | `000000` / `FFFFFF` | `buttonstyle` |
| Primary green | `5D7239` / `E4DAD1` | `6D8643` / `ECE3DB/79` | `5D7239` / `ECE3DB` | `5D7239/37` / `C9C0B8/19` | `menuui2_button_primary_green` |
| Primary blue | `5093C5` / `E4DAD1` | `5FAEE9` / `E4DAD1` | `5093C5` / `E4DAD1` | `245274` / `C9C0B8/19` | `menuui2_button_primary_blue` |
| Warning red | `CD412B` / `E4DAD1` | `F2533B/70` / `ECE3DB/79` | `AA4734` / `ECE3DB` | `AA4734/35` / `FFFFFF/16` | `menuui2_button_warning_red` |
| Add to cart | `5D7239` / `E4DAD1` | `67823A` / `E6DBD0` | `5D7239` / `E4DAD1` | | `menuui2_popup_buttoncart` |
| Create sell order | `5D7239/80` / `9DBF5F` | `718C44/60` / `9DBF5F` | `5D7239/90` / `9DBF5F` | `5D7239/15` | `vendingadminmenu_createsellorderstyle` |
| Clan action | `000000/25` / `BAB1A8` | `000000/50` / `BAB1A8` | `000000/19` | `000000/13` | `rustbutton.clan.action` |

Format: background / text. All 195 styles are in `all/styles.json`.

### Tabs, toggles, checkboxes

| Role | Normal | Hover | Pressed or on | Style name |
|---|---|---|---|---|
| Tab | `222222` / `BAB1A8` | `333333` / `E4DAD1` | `5D7239` / `E4DAD1` | `menuui2_store_tabbutton` |
| Settings tab | `000000/44` / `E4DAD1` | `111111/50` / `ECE3DB` | `748E48/50` / `E4DAD1` | `menuui2_settings_tabstyle` |
| Sidebar tab | `2B2924` / `787160` | `34312B` / `8B836F` | `738D45` / `F7F0EB` | `tabcontrol.button.sidebar` |
| Red tab | `4E4A41` / `F7EBE1` | `59554A` | `CD412B` / `F8D4CE` | `rustbutton.tab.red` |
| Toggle off | `2E3A1A` / `53603C` | `6D8248` / `A5B48C` | `96B75B` / `FFFFFF` | `rusttoggle.success.off` |
| Toggle on | `738D45` / `BBD988` | `87A159` / `DBEEBC` | `96B75B` / `FFFFFF` | `rusttoggle.success.on` |
| Checkbox | `504D48/50` | `504D48` | `5D7239` | `rustbutton.clan.checkbox` |
| Checkbox, server list | `BAB1A8/10` | `BAB1A8/20` | `5D7238/60` | `menuui2_serverbrowser_checkbox` |
| Dropdown item | `000000/30` / `ECE3DB` | `000000/15` | selected `5D7239/60` | `menuui2_settings_option_dropdownitem` |

### Inputs and sliders

| Role | Value | Style name |
|---|---|---|
| Search or console input | `222222` / `E4DAD1`, hover `333333` | `menuui2_store_searchbar`, `engineui2_console_input` |
| Chat input | `222222` / `8A837D/80`, hover `3C3C3C` | `menuui2_chat_inputfield` |
| Green input | `414B31` / `B5DD6F` | `rustinput.normal` |
| See-through input | `000000/10` / `E4DAD1`, hover `000000/22` | `rustinput.transparent` |
| Text cursor (caret) | `323232` | input fields |
| Text selection | `738D45` or `A8CEFF/75` | input fields |
| Slider | track `475235`, fill `738D45`, hover `84A44C`, pressed `8BB04A` | `rustslider.normal` |

### Status and people

| Role | Value |
|---|---|
| Team member online | `A2DB40` (offline `9CC852/54`) |
| Friend online | `52CFFD` (offline `418EAB`) |
| Online, offline | `F7EBE1/90`, `737373/44` |
| Hacking or timer text | `59FF4C/70`, `86FF7C` |
| Cancel button | `E97563/47` |
| Set or confirm button | `92A76C` |

### Colour-blind palettes

The game lets players switch these colours in its settings. The first value in each list is the default. When you show
team colours, health colours or building zones, use these lists (`all/palettes.json`), not your own.

## Effects

A Rust panel is three layers, from bottom to top:

1. **Blur** of the world behind (a material).
2. **Colour**, usually half transparent, so the blur shows through.
3. **Texture sprite** that adds grain or a soft fade.

### Blur materials

| Material | Strength (Size) | Use it for |
|---|---|---|
| `assets/content/ui/uibackgroundblur.mat` | 11.78 | strong blur, full-screen menus |
| `assets/content/ui/uibackgroundblur-menuchat.mat` | 10.2 | chat in the menu |
| `assets/content/ui/uibackgroundblur-otherpages.mat` | 8.0, tint `1D1D1D` | dark menu pages |
| `assets/content/ui/uibackgroundblur-connectmodal.mat` | 5.0, tint `111111` | dark modal |
| `assets/content/ui/uibackgroundblur-ingamemenu.mat` | 3.99 | in-game menu, the usual choice for plugin panels |
| `assets/content/ui/gameui/gameui.blur.modal.mat` | 2.58, tint `2B2924` | game modal, tints the world to the panel colour |
| `assets/content/ui/uibackgroundblur-genericpopup.mat` | 1.6 | light blur for small popups |
| `assets/content/ui/uibackgroundblur-notice.mat` | 1.52, colour kept 0.307 | notices, the world turns almost grey |

All 23 blur materials, with spread and colour kept, are in `effects/README.md`.

### Sprites that give texture

The sprite is the picture the colour is painted on (Unity multiplies them). Read from the game, see `effects/README.md`.

| Sprite | What it gives |
|---|---|
| `assets/content/ui/ui.background.tile.psd` | **fine grain**: grey noise 0.78 to 1.0, average 0.973. Also the default sprite of a CUI image |
| `assets/content/ui/ui.background.tiletex.psd` | the same grain picture |
| `assets/content/ui/ui.background.transparent.linear.psd` | a fade, with grain |
| `assets/content/ui/ui.background.transparent.linearltr.tga` | a fade from left to right, with grain |
| `assets/content/ui/ui.background.transparent.radial.psd` | a fade from the middle, with grain |
| `assets/content/ui/ui.background.rounded.png` | rounded corners (9-slice, border 40), no grain |
| `assets/content/ui/ui.background.tileclothing.png` | a T-shirt mark, for clothing slots |

The grain is faint. It shows on dark colours and on bright colours at low opacity. On white it is almost invisible.

### Inventory and loot cells

| Part | Sprite | Colour |
|---|---|---|
| Grid behind the cells | grain (`ui.background.tile.psd`) | `1D201F/56` |
| One cell | grain (`ui.background.tile.psd`) | `F7EBE1/4` (exactly 3.5%) |
| Loot header | grain | `F7EBE1/4` |
| Clothing slot mark | `ui.background.tileclothing.png` | `BAB1A8/6` |
| Label behind a text | none | `000000/63` |

### Other materials

| Material | What it does |
|---|---|
| `assets/content/ui/namefontmaterial.mat` | glowing text (HDR, colour 1.037) |
| `assets/icons/iconmaterial.mat` | item icons |
| `assets/icons/greyout.mat` | greys out a locked or missing thing (strength 0.2) |
| `assets/content/ui/ui.circlemask.mat` | cuts a picture to a circle |

### A panel in CUI, the Rust way

```csharp
// 1. Blur and panel colour in one element
new CuiElement {
    Name = "panel", Parent = "Overlay",
    Components = {
        new CuiImageComponent {
            Color = "0.169 0.161 0.141 0.85",                         // 2B2924/85
            Material = "assets/content/ui/uibackgroundblur-ingamemenu.mat"
        },
        new CuiRectTransformComponent { AnchorMin = "0.3 0.3", AnchorMax = "0.7 0.7" }
    }
};
// 2. Primary green button: 5D7239, text E4DAD1
new CuiButtonComponent { Color = "0.365 0.447 0.224 1", Command = "..." };
new CuiTextComponent   { Color = "0.894 0.855 0.82 1", Text = "CONFIRM" };
```

## Rules

Rules 1 to 6 describe how the game's own styles use the colours. Rule 7 is a CUI limit.

1. Never use pure white `FFFFFF` for text. Use `E4DAD1`, or `F7EBE1` on dialogs.
2. Green is for the active, selected or confirming thing.
3. Red is for removing, danger and warnings only.
4. Hover is a small step lighter (about +8 in each byte, for example `2B2924` to `33312B`). Pressed is green or darker.
5. In the new menus (`menuui2_*` styles), disabled things lower their opacity (for example `5D7239/37`).
6. Panels over the game world get a blur material, and their colour is often 85% opaque (`2B2924/85`).
7. A CUI element may hold only one graphic: never put an image and a text or input field on the same element.
8. When a value you need is not in this file, search `all/colors.json` by name (the `examples` field) or hex.
