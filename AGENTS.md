# Rust UI colours: guide for AI agents

Read this file before you pick colours or effects for a Rust game UI (Carbon or Oxide CUI, or a web page that should
look like the game). Every value here was read from Rust's game files (server build of 2026-11-25, client update of 2026-12-03). Do not invent colours:
take them from this file, and if a role is missing, look it up in `all/` before you guess.

## Format of the values

1. Hex is `RRGGBB`. `/NN` after it is the opacity in percent: `2B2924/85` is `2B2924` at 85%.
2. CUI wants 4 numbers from 0 to 1, separated by spaces: red, green, blue, opacity. Divide each hex byte by 255
   and round to 3 places. `5D7239` becomes `0.365 0.447 0.224 1`. `2B2924/85` becomes `0.169 0.161 0.141 0.85`.
3. CSS: `#RRGGBB` or `#RRGGBBAA`. `main/colors.css` has the main colours as CSS variables.
4. Machine-readable data: `main/colors.json` (with `cui` and `css` ready), `all/colors.json`, `all/styles.json`,
   `all/parts.json`, `all/palettes.json`, `all/screen_colors.json` (every colour on the game's screens),
   `effects/effects.json`, `effects/shadows.json`, `text/text.json`, `sizes/sizes.json`.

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

Format: background / text. All 203 styles are in `all/styles.json`.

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

The game puts the grain under almost every flat coloured surface of the in-game UI, not only loot cells: buttons (`2B2924`, green `738D45`, red `B23925`), inputs and dropdowns (`414B31`), condition bars (`738D45`), the health and food panels (`F7EBE1/3`), map popups (`131313/50` to `/82`) and the grey dialog backdrop (`838383/25`). 8,861 elements in all, see `effects/README.md`. One grain pixel is one UI unit (screen height / 720 real pixels, 1.5 at 1080p); tiled CUI images get this size by themselves.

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

## Text

Facts from 1,167 text styles on the game's screens (`text/README.md`, `text/text.json`).

1. Font: Roboto Condensed Bold for almost everything (about 13,400 texts). Regular only for a few long texts.
   In CUI use `robotocondensed-bold.ttf`.
2. Most menu labels are shown in CAPITALS (TextMeshPro style flag 16). CUI has no such switch, so write the text in
   capitals yourself.
3. Sizes, most used first: 12, 14, 11, 18, 16, 15, 10. Titles 20 to 32. Body text 14. Small labels 10 to 12.
4. Small capital labels get letter spacing: size 12 with spacing 2, size 10 with spacing 3 or 4. CUI cannot set letter
   spacing; leave it out.

| Role | Size | Colour | Example in the game |
|---|---|---|---|
| List text, server tags | 12 | `918A84` | server list region tags |
| Normal label | 14 | `C9C0B8` | store item type |
| Setting name | 18 | `C9C0B8` (spacing 2) | key bind names |
| Bright label | 16 to 18 | `ECE3DB` | colour picker items, item names |
| Button text | 16 | `E4DAD1` or `BAB1A8` | Teleport, Cancel |
| Dialog body | 14 | `F7EBE1/58` | death screen, sleeping bags |
| Dim note | 12 | `C9C0B8/47` | "2 days ago" |
| Green label | 12 to 14 | `9DCF45` | Owned, friend names |
| Red tag | 12 | `CD412B` | Hardcore |
| Blue tag | 12 | `4F93C5` | queue size |
| Premium tag | 12 | `FFF7D0` (spacing 2) | Access Pass |
| Item amount in a slot | 14 bold, lower right | `FFFFFF/32` as stored | inventory amounts |

Text shadow: menu text uses a faint drop shadow, black at 16% moved slightly down. In CUI add an `Outline`
component with colour `0 0 0 0.16` and distance `0 -1`. HUD texts use `Outline` `000000/50` with distance `1 -1`.

## Shadows, outlines and borders

From the screens (`effects/shadows.md`, `effects/shadows.json`):

| What | Values | Where |
|---|---|---|
| Small soft shadow under buttons and cards | `000000/30`, `/26` or `/20`, offset `0, -2`, blur 1 | menus, store, server admin |
| Map name label shadow | `000000/75`, offset `8, -8` on size 80 text that is scaled down | names on the map |
| Thin shadow under tags | `000000/78` or `000000/26`, offset `0, -2` | store tags |
| Text outline (HUD) | `000000/50` or `000000`, offset `1, -1` | HUD numbers, event boards |
| Soft real shadow | `000000/37`, blur 8, no offset | premium popup prices |
| Card shadow | `000000/18`, blur 32, distance 37 down, spread 0.29 | store cards |
| Row gradient | vertical `413F3D` at top to `2F2D2B` at bottom | settings rows, popups |
| Light sheen | vertical `FFFFFF/7` to `FFFFFF/3` | store DLC tiles |
| Tag border | 1 px `D19B43` (premium), `9C7D75`, `8A9C75` | server tags |
| Field border | 2 px `2B2B2B` or `455155` | dropdowns, apartment terminal |
| Item slot border | 2 px `BBB0A7`, or 2 px `DDD8D3/11` | animal storage, furnace slots |
| Rounded corners | 4 to 8 px, rare | only in the newest menus (premium, account) |

Rust's panels have square corners. Use rounded corners only when copying the new store or premium screens.

## Sizes and spacing

From the screens (`sizes/README.md`, `sizes/sizes.json`). Units are UI units of a 1280x720 screen, which is also
CUI's reference size, so in CUI they can be used as pixel offsets.

| What | Size |
|---|---|
| Inventory and loot slot | 62 x 62 in loot grids, 60 x 60 with 4 spacing in the backpack, 64 x 64 in some panels |
| Small slot | 54, 52 or 40 |
| Loot header height | 21 |
| List row (friends) | 40 high |
| Server tag | 18 high, padding 6 left and right, 6 gap |
| Settings row | 992 x 60; its controls 300 x 48; key bind button 215 x 48 |
| Small icon button | 22, 24, 28 or 30 square |
| Tooltip | 8, 8 from the mouse |
| Gaps between things | 4, 6 or 8 |
| Padding inside boxes | 6, 8 or 16 |

## Rules

Rules 1 to 6 describe how the game's own styles use the colours. Rule 7 is a CUI limit.

1. Never use pure white `FFFFFF` for text. Use `E4DAD1`, or `F7EBE1` on dialogs.
2. Green is for the active, selected or confirming thing.
3. Red is for removing, danger and warnings only.
4. Hover is a small step lighter (about +8 in each byte, for example `2B2924` to `33312B`). Pressed is green or darker.
5. In the new menus (`menuui2_*` styles), disabled things lower their opacity (for example `5D7239/37`).
6. Panels over the game world get a blur material, and their colour is often 85% opaque (`2B2924/85`).
7. A CUI element may hold only one graphic: never put an image and a text or input field on the same element.
8. When a value you need is not in this file, search `all/colors.json` by name (the `examples` field) or hex, or
   `all/screen_colors.json`.
9. Text is Roboto Condensed Bold, mostly in capitals, 12 to 18 in size. Never use a default sans font.
10. Keep slot sizes, gaps and paddings on the game's numbers (62 slots, gaps 4 to 8, paddings 6 to 16).
11. Put the grain sprite `assets/content/ui/ui.background.tile.psd` where the game does, in its two ways:
    tiled (`ImageType = Image.Type.Tiled`, real grain size) on cells, headers and popup backgrounds; stretched (the
    default `Simple`) on buttons, inputs and the loot grid, where the 512 px picture is squeezed and averaged to almost
    flat. Leave it out on text, icons, pictures and big bright solid surfaces. In the game 5,910 of 8,861 grain
    elements are see-through (under 30%) or dark, where it only makes the surface matte.
