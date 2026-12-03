<p align="center"><img src="logo/rust-logo-full.svg" alt="Rust" height="60"></p>

# Rust UI Colors

Every colour and effect Rust's own menus use, read straight from the game files (Rust build of 2026-11-25).
For plugin makers (Carbon, Oxide) and anyone who wants a UI that looks like the game.

**AI agents:** read `AGENTS.md` first. It describes every colour by its role, the effects and the rules.

Open `index.html` in a browser to see every colour as a swatch. A click copies the value for a plugin's `Color` field.

## Folders

| Folder | What is inside |
|---|---|
| `AGENTS.md` | A guide for AI agents: every colour by role (surfaces, text, buttons, tabs, inputs, status), the effects and how to use them in CUI. |
| `main/` | The 22 colours the menus use most: text, green and red buttons, inputs, checkboxes. As a table (`README.md`), data (`colors.json`) and CSS variables (`colors.css`). |
| `all/` | Everything: 195 button styles in 4 states (`styles.json`), 112 UI parts (`parts.json`), 16 colour-blind palettes (`palettes.json`) and all 544 distinct colours, most used first (`colors.json`). `README.md` has it all as tables. |
| `effects/` | What goes on top of the colours: 23 blur materials with their strength and tint, masks, glow, foil and screen overlays, and the numbers of the UI textures. |
| `logo/` | The Rust logo used on this page. |
| `tools/` | The Python scripts that read the game files, to repeat this after a game update. |

## How to read the values

Colours are hex. `/50` after a colour means 50% opacity, so `000000/50` is black at half opacity.

A plugin wants 4 numbers from 0 to 1 (red, green, blue, opacity). `5D7239` becomes `0.365 0.447 0.224 1`.
The page and `main/colors.json` already give this value for every colour.

## How to read the game files again

The scripts use [UnityPy](https://github.com/K0lb3/UnityPy) and need about 8 to 14 GB of memory for the client file.

```sh
docker run --rm --memory 14g -v "$PWD":/w python:3.12-slim sh -c \
  "pip install -q UnityPy numpy; python /w/tools/read_colors.py /w/content.bundle /w/colors.jsonl"
```

`read_colors.py` works on the server's or the client's `Bundles/shared/content.bundle`. `read_effects.py` and
`read_textures.py` need the client's file.

## Not done yet

The grain and gradient sprites (`ui.background.tile.psd` and friends) and the inventory and loot screens are in the
client's `Bundles/shared/assetscenes.bundle`. Their colours, effects and sizes come next.

## Legal

Rust and the Rust logo are trademarks of Facepunch Studios. This is an unofficial community reference and is not
made or endorsed by Facepunch. It holds only colour values and numbers read from the game, no game files or art.
