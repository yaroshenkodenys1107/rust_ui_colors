# Main colours

The colours Rust's own menus use most. `/50` means 50% opacity. CUI is the value for a plugin's `Color` field.

| Token | Hex | CUI | Use |
|---|---|---|---|
| `text` | `#E4DAD1` | `0.894 0.855 0.82 1` | Normal text (almost every style) |
| `text-bright` | `#ECE3DB` | `0.925 0.89 0.859 1` | Bright text, hover (vending, settings tabs) |
| `text-dim` | `#BAB1A8` | `0.729 0.694 0.659 1` | Dim text (tabs, clan buttons) |
| `text-placeholder` | `#8A837D` | `0.541 0.514 0.49 1` | Placeholder and idle input text (chat, search) |
| `green` | `#5D7239` | `0.365 0.447 0.224 1` | Green button (store, vending buy, active tab) |
| `green-hover` | `#67823A` | `0.404 0.51 0.227 1` | Green button hover |
| `green-hover-2` | `#718C44` | `0.443 0.549 0.267 1` | Green button hover, second variant |
| `green-text` | `#9DBF5F` | `0.616 0.749 0.373 1` | Green text (vending buy, sell order) |
| `red` | `#AA4734` | `0.667 0.278 0.204 1` | Red button (often at 20 to 80% opacity) |
| `red-text` | `#C55A46` | `0.773 0.353 0.275 1` | Red text (vending remove) |
| `red-text-2` | `#B44A36` | `0.706 0.29 0.212 1` | Red text, second variant |
| `input` | `#222222` | `0.133 0.133 0.133 1` | Input box (console, store and server search) |
| `input-hover` | `#2B2B2B` | `0.169 0.169 0.169 1` | Input box hover |
| `input-hover-2` | `#333333` | `0.2 0.2 0.2 1` | Input box hover, second variant |
| `button-dark` | `#2B2B2B` | `0.169 0.169 0.169 1` | Dark grey button (store popup) |
| `button-dark-hover` | `#363636` | `0.212 0.212 0.212 1` | Dark grey button hover |
| `button-grey` | `#444444` | `0.267 0.267 0.267 1` | Grey button |
| `button-grey-hover` | `#5E5E5E` | `0.369 0.369 0.369 1` | Grey button hover |
| `checkbox-off` | `#504D487F` | `0.314 0.302 0.282 0.5` | Checkbox off |
| `clan-button` | `#00000040` | `0.0 0.0 0.0 0.25` | Clan button |
| `clan-button-hover` | `#0000007F` | `0.0 0.0 0.0 0.5` | Clan button hover |
| `modal-blur-tint` | `#2B2924` | `0.169 0.161 0.141 1` | Tint of the game's modal blur (gameui.blur.modal.mat, fogofwar.mat) |

Files: `colors.json` (data), `colors.css` (CSS variables).
