<p align="center"><img src="logo/rust-logo-full.svg" alt="Rust" height="60"></p>

# Rust UI Colors

Every colour, effect, text style and size Rust's own menus use, read straight from the game files (server build of 2026-11-25,
client update of 2026-12-03).
For plugin makers (Carbon, Oxide) and anyone who wants a UI that looks like the game.

**AI agents:** read `AGENTS.md` first. It describes every colour by its role, the effects, text, sizes and the rules.

Open `index.html` in a browser to see every colour as a swatch. A click copies the value for a plugin's `Color` field.

## Folders

| Folder | What is inside |
|---|---|
| `AGENTS.md` | A guide for AI agents: every colour by role (surfaces, text, buttons, tabs, inputs, status), the effects and how to use them in CUI. |
| `main/` | The 22 colours the menus use most: text, green and red buttons, inputs, checkboxes. As a table (`README.md`), data (`colors.json`) and CSS variables (`colors.css`). |
| `all/` | Everything: 203 button styles in 4 states (`styles.json`), 112 UI parts (`parts.json`), 16 colour-blind palettes (`palettes.json`), 544 colours from the settings files (`colors.json`) and all 1,554 colours used on the game's screens with where they are used (`screen_colors.json`). `README.md` has it all as tables. |
| `effects/` | What goes with the colours: 23 blur materials with their strength and tint, the grain and fade sprites measured, how the inventory and loot cells are built, tint, grey-out and glow. `materials.md`: the 25 materials on the screens that change a colour. `shadows.md` and `shadows.json`: every shadow, outline, soft shadow, gradient, border, rounded corner and fade on the screens. |
| `text/` | Fonts, all 1,167 text styles (font, size, colour, capitals, alignment, spacing) and the text effect materials (outline, drop shadow, glow). |
| `sizes/` | Item slots, grids, rows, flex boxes, fixed sizes, every button size with its style, and the list of screens. |
| `logo/` | The Rust logo used on this page. |
| `tools/` | The Python scripts that read the game files, to repeat this after a game update. |

## How to read the values

Colours are hex. `/50` after a colour means 50% opacity, so `000000/50` is black at half opacity.

A plugin wants 4 numbers from 0 to 1 (red, green, blue, opacity). `5D7239` becomes `0.365 0.447 0.224 1`.
The page and `main/colors.json` already give this value for every colour.

## How to read the game files again

The scripts use [UnityPy](https://github.com/K0lb3/UnityPy). Run them in Docker with enough memory (about 14 GB for
the client's `content.bundle`).

```sh
docker run --rm --memory 14g -v "$PWD":/w python:3.12-slim sh -c "pip install -q UnityPy numpy && cd /w && \
  python tools/read_colors.py content.bundle colors.jsonl && \
  python tools/content_assets.py content.bundle out/content && \
  python tools/ui_tree.py assetscenes.bundle ui_tree.jsonl"
python3 tools/analyze_tree.py ui_tree.jsonl names.json summary.json
```

1. `read_colors.py`: colours and style presets (server or client `Bundles/shared/content.bundle`).
2. `read_effects.py`, `read_textures.py`: materials, sprites and the grain (client files).
3. `content_assets.py`: every setting asset, material and font of a bundle, plus its name list (`container.json`).
4. `ui_tree.py`: every UI element of the screens (`Bundles/shared/assetscenes.bundle`, `Bundles/ui/store.bundle`):
   path, anchors, position, size and all its parts.
5. `build_names.py` joins the name lists, so `analyze_tree.py` can show names instead of numbers.
6. `analyze_tree.py`: sums the elements into text styles, shadows, borders, grids, sizes and colours.

## Not done yet

The font metrics (line height, ascent, descent) and the default text effects of the 30 game fonts are read but not
yet published here. The pictures, icons and fonts themselves are kept privately and are not part of this repository.

## Legal

Rust and the Rust logo are trademarks of Facepunch Studios. This is an unofficial community reference and is not
made or endorsed by Facepunch. It holds only colour values and numbers read from the game, no game files or art.
