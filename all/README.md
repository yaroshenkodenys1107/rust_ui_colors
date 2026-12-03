# Rust's UI colours: the full collection

Read on 2026-12-03 from a Rust dedicated server's game files (`Bundles/shared/content.bundle`, `items.preload.bundle`, `skinnables.preload.bundle`; Rust build of 2026-11-25) with UnityPy. Colours are hex, `/44` means 44% opacity. The game's UI screens themselves are not in the server files, only what is listed here. The main colours are in `../main/`; how to read the files again is in the main README.

## 1. Style presets (195)

Facepunch's button, tab and field styles. States: N normal, H hovered, P pressed, D disabled; bg = background, fg = text.

| Style | N bg | N fg | H bg | H fg | P bg | P fg | D bg | D fg | Icon |
|---|---|---|---|---|---|---|---|---|---|
| aiuitoggle | 2B2924 | 787160 | 34312B | 8B836F | C02939 | F7F0EB | 000000 | FFFFFF | 4D483D |
| buttonrow_demolist | 111111/20 | E4DAD1 | 111111/40 | E4DAD1 | 5D7239 | E4DAD1 | 000000 | FFFFFF | E4DAD1 |
| buttonstyle | 2B2924 | C9C0B8 | 33312B | E8DDD4 | 605C51 | F7F0EB | 000000 | FFFFFF | FFFFFF |
| clickableimage | FFFFFF/0 | FFFFFF/0 | 33312B | E8DDD4 | 605C51 | F7F0EB | 000000 | FFFFFF | 000000/0 |
| container.popup.normal | 2B2924 | C9C0B8 | 33312B | E8DDD4 | 605C51 | F7F0EB | 000000 | FFFFFF | 706B66 |
| copypaste_filebutton_line | 181818/62 | FFFFFF | 181818/82 | FFFFFF | 222222 | FFFFFF | 000000 | FFFFFF | FFFFFF |
| copypaste_filebutton_line_even | 181818/72 | FFFFFF | 181818/82 | FFFFFF | 222222 | FFFFFF | 000000 | FFFFFF | FFFFFF |
| devlist_button | 000000/13 | FFFFFF | 6D8643 | FFFFFF | 5D7239 | FFFFFF | 000000 | FFFFFF | FFFFFF |
| devlist_button_favouritebutton | 000000/0 | 000000/0 | 000000/0 | 000000/0 | 000000/0 | 000000/0 | 000000/0 | 000000/0 | 000000/40 |
| devlist_button_givebutton | 000000/78 | 8EC62F | 6D9824 | FFFFFF | 000000/78 | 8EC62F | 000000 | FFFFFF | FFFFFF |
| dropdown.normal | 414B31 | BAE56F/94 | 3C452D | BAE56F | 605C51 | F7F0EB | 000000 | FFFFFF | 586541 |
| engineui2_console_autocomplete | 222222 | E4DAD1 | 333333 | E4DAD1 | 5D7239 | E4DAD1 | 413F3D/0 | E4DAD1/2 | BAB1A8/40 |
| engineui2_console_autocomplete_dark | 2C2C2C | E4DAD1 | 333333 | E4DAD1 | 5D7239 | E4DAD1 | 413F3D/0 | E4DAD1/2 | BAB1A8/40 |
| engineui2_console_autocomplete_hover | 5C6F41 | E4DAD1 | 333333 | E4DAD1 | 5D7239 | E4DAD1 | 413F3D/0 | E4DAD1/2 | E4DAD1/70 |
| engineui2_console_commandlist_changed | 55462A | BAB1A8 | 333333 | E4DAD1 | 5D7239 | E4DAD1 | 413F3D/0 | E4DAD1/2 | BAB1A8/40 |
| engineui2_console_input | 222222 | E4DAD1 | 2B2B2B | C9C0B8/76 | 2B2B2B | E4DAD1 | 413F3D/0 | E4DAD1/50 | C9C0B8/47 |
| engineui2_devtools_tabbutton | FFFFFF/1 | BAB1A8 | 333333 | E4DAD1 | 5D7239 | E4DAD1 | 222222/60 | E4DAD1/2 | BAB1A8/40 |
| engineui2_toggletools_layer | 222222 | BAB1A8 | BAB1A8/20 | ECE3DB | 5D7239 | 000000 | 000000 | FFFFFF | FFFFFF/0 |
| form.horizontal.normal | 33312B/0 | C9C0B8 | 403E36 | E8DDD4 | 605C51 | F7F0EB | 000000 | FFFFFF | 706B66 |
| form.vertical.normal | 33312B/0 | C9C0B8 | 403E36 | E8DDD4 | 605C51 | F7F0EB | 000000 | FFFFFF | 706B66 |
| menu.normal | 2B2924 | 2B2924/95 | 2B2924 | 2B2924 | 2B95DF | FFFFFF | FF0000 | 5D5855 | AAEE31/94 |
| menuoption.normal | 000000/0 | 838383 | 000000/30 | 95BF4B | 000000/30 | FFFFFF | 000000/0 | 5D5855 | 838383/27 |
| menuui2_button_blacktransparent | 000000/50 | C9C0B8/49 | 000000/60 | ECE3DB/79 | 000000/89 | ECE3DB | 000000 | FFFFFF | C9C0B8/10 |
| menuui2_button_closeicon | 242020/0 | 000000/60 | 242020/10 | 000000/90 | 242020/15 | ECE3DB | 000000 | FFFFFF | 161414/80 |
| menuui2_button_default_grey | 222222 | BAB1A8 | 333333 | E4DAD1 | 5D7239 | ECE3DB | 413F3D/0 | E4DAD1/50 | BAB1A8/20 |
| menuui2_button_default_grey_alt | 40403D | BAB1A8 | 333333 | E4DAD1 | 5D7239 | ECE3DB | 413F3D/0 | E4DAD1/50 | BAB1A8/20 |
| menuui2_button_default_grey_light | BAB1A8/2 | BAB1A8 | BAB1A8/14 | E4DAD1 | 5D7239 | ECE3DB | 413F3D/0 | E4DAD1/50 | BAB1A8/20 |
| menuui2_button_map | 3C3C3A/50 | B6AEA7/50 | 5B524B/70 | C9C0B8 | 40403D/90 | C9C0B8 | 000000 | FFFFFF | 86817D/40 |
| menuui2_button_primary_blue | 5093C5 | E4DAD1 | 5FAEE9 | E4DAD1 | 5093C5 | E4DAD1 | 245274 | C9C0B8/19 | E4DAD1/70 |
| menuui2_button_primary_green | 5D7239 | E4DAD1 | 6D8643 | ECE3DB/79 | 5D7239 | ECE3DB | 5D7239/37 | C9C0B8/19 | E4DAD1/40 |
| menuui2_button_rustplus_disabled | 333333/48 | BAB1A8/15 | 333333/48 | BAB1A8/15 | 333333/48 | BAB1A8/15 | 333333/48 | BAB1A8/15 | 333333/15 |
| menuui2_button_rustplus_paired | 40403D | BAB1A8 | 333333 | E4DAD1 | 5D7239 | ECE3DB | 413F3D/0 | E4DAD1/50 | 67784A/90 |
| menuui2_button_rustplus_unpaired | 40403D | BAB1A8 | 333333 | E4DAD1 | 5D7239 | ECE3DB | 413F3D/0 | E4DAD1/50 | 9E4845/90 |
| menuui2_button_warning_grey | 222222 | BAB1A8 | 272623 | BAB1A8/79 | 272623 | BAB1A8 | AA4734 | FFFFFF/16 | BAB1A8/40 |
| menuui2_button_warning_red | CD412B | E4DAD1 | F2533B/70 | ECE3DB/79 | AA4734 | ECE3DB | AA4734/35 | FFFFFF/16 | E4DAD1/40 |
| menuui2_chat_collapse_button | 5F7538 | 5F7538 | 6E8741 | C9C0B8 | 5F7538 | C9C0B8 | 000000 | FFFFFF | C9C0B8 |
| menuui2_chat_inputfield | 222222 | 8A837D/80 | 3C3C3C | 8A837D | 222222 | E4DAD1 | 222222/20 | 8A837D/30 | 8A837D/45 |
| menuui2_hero_changelog | 222222/50 | C9C0B8 | 222222/80 | ECE3DB | 222222 | ECE3DB | 000000 | FFFFFF | C9C0B8/47 |
| menuui2_hero_readmore | D09B43 | 1B1A17 | B28130 | 1B1A17 | 9F7329 | 1B1A17 | 000000 | FFFFFF | 1B1A17/60 |
| menuui2_home_quickjoin_row | 222222/90 | A9A29C | 222222 | C9C0B8 | 111111 | C9C0B8 | 000000 | FFFFFF | C9C0B8 |
| menuui2_loadingscreen_cancel | CD412B | ECE3DB | CD412B/70 | ECE3DB | CD412B | ECE3DB | 000000 | FFFFFF | ECE3DB/50 |
| menuui2_navbar_main_button | 000000/0 | E4DAD1 | 2E2929/31 | E4DAD1 | 5D7239 | E4DAD1 | 000000 | FFFFFF | E4DAD1/30 |
| menuui2_navbar_optionsbtn_grey | 222222 | BAB1A8 | 333333 | E4DAD1 | 5D7239 | ECE3DB | 413F3D/0 | E4DAD1/50 | E4DAD1/30 |
| menuui2_navbar_optionsbtn_warning | 222222 | BAB1A8 | AA4734 | E4DAD1 | 5D7239 | ECE3DB | 413F3D/0 | E4DAD1/50 | E4DAD1/30 |
| menuui2_notification | 6F8C38/12 | E4DAD1 | 6F8C38/23 | E4DAD1 | 6F8C38/12 | E4DAD1 | 000000 | FFFFFF | 6F8C38 |
| menuui2_notification_seen | 2D2D2D/45 | E4DAD1/80 | 2D2D2D | E4DAD1/90 | 2D2D2D | E4DAD1/80 | 000000 | FFFFFF | 6F8C38/78 |
| menuui2_popup_buttoncart | 5D7239 | E4DAD1 | 67823A | E6DBD0 | 5D7239 | E4DAD1 | 413F3D/0 | E4DAD1/50 | E4DAD1/70 |
| menuui2_popup_buttongray | 413F3D/0 | BAB1A8 | 000000/17 | E6DBD0 | 40403D | BAB1A8 | 413F3D/29 | E4DAD1/9 | BAB1A8/40 |
| menuui2_popup_buttongreen | 413F3D/0 | E4DAD1 | 000000/17 | E6DBD0 | 40403D | E4DAD1 | 000000/16 | E4DAD1/19 | E4DAD1/70 |
| menuui2_popup_cartbutton | 444444 | F1E6DB | 5E5E5E | F1E6DB | 444444 | F1E6DB | 413F3D/29 | E4DAD1/9 | BAB1A8 |
| menuui2_popup_cartbutton_dark | 2B2B2B | F1E6DB | 363636 | F1E6DB | 2B2B2B | F1E6DB | 413F3D/29 | E4DAD1/9 | BAB1A8 |
| menuui2_popup_cartbutton_incart | 5D7238 | F1E6DB | 6C8441 | F1E6DB | 5D7238 | F1E6DB | 413F3D/29 | E4DAD1/9 | D7CDC2 |
| menuui2_searchbar | 222222 | 8A837D/80 | 222222 | 8A837D | 222222 | 8A837D/60 | 222222/20 | 8A837D/30 | 8A837D/45 |
| menuui2_serverbrowser_button | 40403D | B6AEA7 | 5B524B/70 | C9C0B8 | 40403D/60 | C9C0B8 | 000000 | FFFFFF | 86817D/69 |
| menuui2_serverbrowser_calltoaction | D09B42 | 16160D | D2A252/67 | 16160D | D09B42/60 | 16160D | 000000 | FFFFFF | 16160D |
| menuui2_serverbrowser_checkbox | BAB1A8/10 | BAB1A8 | BAB1A8/20 | ECE3DB | 5D7238/60 | ECE3DB | 000000 | FFFFFF | FFFFFF/0 |
| menuui2_serverbrowser_connecttoserver | 5D7238 | D6D6D6 | 667D3D/63 | D6D6D6 | 5D7238/60 | D6D6D6 | 000000 | FFFFFF | B7B7B4/68 |
| menuui2_serverbrowser_entry | 000000/20 | EDE4DD | 565A54/30 | EDE4DD/95 | 000000/60 | EDE4DD | 000000 | FFFFFF | 86817D/69 |
| menuui2_serverbrowser_entry_favourites | 000000/20 | EDE4DD | 565A54/30 | EDE4DD/95 | 000000/60 | EDE4DD | 000000 | FFFFFF | 86817D/69 |
| menuui2_serverbrowser_entry_odd | 000000/30 | EDE4DD | 565A54/30 | EDE4DD/95 | 000000/60 | EDE4DD | 000000 | FFFFFF | 86817D/69 |
| menuui2_serverbrowser_general | 000000/40 | C9C0B8 | 000000/60 | C9C0B8 | 7E9A4E/50 | C9C0B8 | 000000/10 | C9C0B8/47 | ECE3DB/47 |
| menuui2_serverbrowser_header | FFFFFF/0 | FFFFFF | FFFFFF/5 | EDE4DD/0 | FFFFFF/0 | EDE4DD/0 | 000000 | FFFFFF | FFFFFF |
| menuui2_serverbrowser_needspremium | FFFFFF | 363636 | FFFFFF | 1E1E1E | DBDBDB | 1E1E1E | 000000 | FFFFFF | 363636 |
| menuui2_serverbrowser_quitserver | CD412B | D6D6D6 | CD412B/63 | D6D6D6 | CD412B | D6D6D6 | 000000 | FFFFFF | B7B7B4/68 |
| menuui2_serverbrowser_searchbar | 222222 | BAB1A8 | 333333 | E4DAD1 | 333333 | ECE3DB | 413F3D/0 | E4DAD1/50 | BAB1A8/20 |
| menuui2_serverbrowser_tag_hardcore | 222222 | CD412B | 2B2B2B/40 | CD412B | 7E9A4E/50 | CD412B | 222222 | CD412B | ECE3DB/47 |
| menuui2_serverbrowser_tag_premium | 5D7239 | 9DCF45 | 2E2929/40 | C9C0B8 | 7E9A4E/50 | C9C0B8 | 5D7239 | 9DCF45 | ECE3DB/47 |
| menuui2_serverbrowser_tag_regular | 222222 | 918A84 | 2B2B2B/40 | C9C0B8 | 7E9A4E/50 | C9C0B8 | 222222 | 918A84 | ECE3DB/47 |
| menuui2_serverbrowser_tag_softcore | 222222 | 5D7239 | 2B2B2B/40 | 5D7239 | 7E9A4E/50 | 5D7239 | 222222 | 918A84 | ECE3DB/47 |
| menuui2_settings_crosshairpreviewbutton | 413F3D | BAB1A8 | 464442 | E6DBD0 | 464442 | BAB1A8 | 413F3D/29 | E4DAD1/9 | BAB1A8/40 |
| menuui2_settings_gesturelistbutton_locked | 0E0E0E/24 | BAB1A8/53 | 141311/30 | BAB1A8 | 141311/30 | BAB1A8 | 000000/16 | BAB1A8/13 | BAB1A8/53 |
| menuui2_settings_gesturelistbutton_unlocked | 0E0E0E/43 | BAB1A8 | 53682F/50 | BAB1A8 | FFFFFF/1 | BAB1A8 | 000000/16 | BAB1A8/13 | BAB1A8/60 |
| menuui2_settings_gesturereset | 222222 | C9C0B8 | 1B1B1B | C9C0B8 | 141313 | C9C0B8 | 141313/76 | C9C0B8/21 | C9C0B8 |
| menuui2_settings_gesturewidget | 161515 | 524E4B | 5A6A38 | E4DAD1 | 141313 | 524E4B | 141313/47 | E4DAD1/14 | 8A837E |
| menuui2_settings_gesturewidgetempty | 161515 | 524E4B | 5A6A38 | E4DAD1 | 141313 | 524E4B | 141313/76 | E4DAD1/43 | 45423F |
| menuui2_settings_option_applychangesbutton | 504D48/50 | E4DAD1 | 504D48 | E4DAD1 | 504D48/50 | E4DAD1 | 000000/20 | E4DAD1/45 | 000000/0 |
| menuui2_settings_option_bindkey_off | 000000/44 | 000000/0 | 000000/53 | 000000/0 | 748E48/50 | E4DAD1 | 000000/46 | 000000/0 | 000000/0 |
| menuui2_settings_option_bindkey_on | 000000/44 | E4DAD1 | 000000/19 | E4DAD1 | 748E48/50 | E4DAD1 | 92B35B/50 | E4DAD1 | 000000/0 |
| menuui2_settings_option_bindresetbutton | 000000/30 | E4DAD1/50 | 000000/35 | E4DAD1 | 000000/10 | 000000/0 | 000000/0 | 000000/0 | E4DAD1/50 |
| menuui2_settings_option_configurecontrolsbutton | 000000/44 | E4DAD1 | 000000/19 | E4DAD1 | 748E48/50 | E4DAD1 | 92B35B/50 | E4DAD1 | E4DAD1/70 |
| menuui2_settings_option_dropdownitem | 000000/30 | ECE3DB | 000000/15 | ECE3DB | 413F3D/30 | ECE3DB | 000000 | FFFFFF | ECE3DB |
| menuui2_settings_option_dropdownitemselected | 5D7239/60 | E4DAD1 | 5D7239/60 | ECE3DB | 5D7239/60 | ECE3DB | 5D7239/60 | ECE3DB | E4DAD1/40 |
| menuui2_settings_option_resetbutton | 000000/44 | E4DAD1 | 000000/19 | E4DAD1 | 748E48/50 | E4DAD1 | 92B35B/50 | E4DAD1 | 000000/0 |
| menuui2_settings_option_safemodebutton | 000000/44 | E4DAD1 | 000000/19 | E4DAD1 | 748E48/50 | E4DAD1 | 92B35B/50 | E4DAD1 | E4DAD1/70 |
| menuui2_settings_optionstyle | 111111/30 | C9C0B8 | 111111/60 | E4DAD1 | 111111/50 | E4DAD1 | 000000/80 | FFFFFF | C9C0B8 |
| menuui2_settings_optionstyle_nopress | 111111/30 | C9C0B8 | 111111/60 | E4DAD1 | 111111/60 | E4DAD1 | 111111/9 | FFFFFF | C9C0B8 |
| menuui2_settings_optionstyle_slider | 111111/30 | AA4735 | 111111/60 | AA4735 | 111111/60 | AA4735 | 111111/9 | 823122/33 | C9C0B8 |
| menuui2_settings_searchbar | BAB1A8/2 | BAB1A8 | BAB1A8/14 | E4DAD1 | BAB1A8/14 | ECE3DB | 413F3D/0 | E4DAD1/50 | BAB1A8/20 |
| menuui2_settings_searchbar_cancelbutton | 000000/0 | 000000/0 | 000000/0 | 000000/0 | 000000/0 | 000000/0 | 000000/0 | 000000/0 | ECE3DB/47 |
| menuui2_settings_tabstyle | 000000/44 | E4DAD1 | 111111/50 | ECE3DB | 748E48/50 | E4DAD1 | 000000 | FFFFFF | ECE3DB/12 |
| menuui2_small_rounded_button | 312E2D/50 | A9A29C | 383838/80 | C9C0B8 | 312E2D/50 | C9C0B8 | 000000 | FFFFFF | C9C0B8 |
| menuui2_social_dmpicker | 000000/0 | FFFFFF | 000000/24 | FFFFFF | 000000/4 | FFFFFF | 000000 | FFFFFF | FFFFFF |
| menuui2_steaminventory_cratebutton | 000000 | 938D87 | FF0000 | 938D87 | 000000 | 938D87 | 000000 | FFFFFF | FFFFFF |
| menuui2_steaminventory_deletebutton | 2E2E2E | 5E5E5E | F2533B | ECE3DB/79 | AA4734 | ECE3DB | AA4734 | FFFFFF/16 | 5E5E5E |
| menuui2_steaminventory_itembutton | 000000 | FFFFFF | FF0000 | FFFFFF | 000000 | FFFFFF | 000000 | FFFFFF | FFFFFF |
| menuui2_store_backbutton | 5D7238 | 8EC62E | 708944 | 8EC62E | 5D7238 | 8EC62E | 3E4C25/28 | 8EC62E/33 | 8EC62E |
| menuui2_store_cartrow | 5D7239/10 | E4DAD1 | 5D7239/21 | C9C0B8/76 | 5D7239/10 | E4DAD1 | 3A4627/6 | E4DAD1/50 | C9C0B8/47 |
| menuui2_store_inventorybutton_red | CD412B | 222121 | E04932 | 222121 | AB3724 | 222121 | CD412B/28 | 222121/33 | 222121/80 |
| menuui2_store_searchbar | 222222 | E4DAD1 | 333333 | C9C0B8/76 | 333333 | E4DAD1 | 413F3D/24 | E4DAD1/18 | C9C0B8/47 |
| menuui2_store_skinitem | 000000 | FFFFFF | FF0000 | FFFFFF | 000000 | FFFFFF | 000000 | FFFFFF | FFFFFF |
| menuui2_store_steambutton | 000000 | D9D7D6 | 000000 | D9D7D6 | 000000 | D9D7D6 | 000000 | D9D7D6 | BAB1A8/50 |
| menuui2_store_steambutton2 | 373737 | D9D7D6 | 6C6C6C | D9D7D6 | 373737 | D9D7D6 | 000000 | D9D7D6 | BAB1A8/50 |
| menuui2_store_tabbutton | 222222 | BAB1A8 | 333333 | E4DAD1 | 5D7239 | E4DAD1 | 222222/60 | E4DAD1/2 | BAB1A8/40 |
| menuui2_store_tabstyle | 23211F/0 | BAB1A8 | 000000/17 | BAB1A8 | 40403D | E4DAD1 | 413F3D/0 | E4DAD1/50 | BAB1A8 |
| menuui2_store_tabsubbutton | 2B2B2B | BAB1A8 | 333333 | E4DAD1 | 333333 | E4DAD1 | 413F3D/7 | E4DAD1/2 | BAB1A8/40 |
| rustbutton.accessorytoggle | 000000/21 | F7EBE1/78 | 000000/30 | F7EBE1/90 | 5D7239/60 | 8FC631 | 000000/21 | F7EBE1/78 | F7EBE1/78 |
| rustbutton.alert | FFD272 | 843225 | CAA557 | 843225 | 605C51 | 843225 | CAA557/54 | FFFFFF | 843225 |
| rustbutton.alt | 1E547B | 80BBE5 | 236493 | C9E2F3 | 2578B4 | FFFFFF | 000000 | FFFFFF | 0096FF |
| rustbutton.altwithdisable | 1E547B | 80BBE5 | 236493 | C9E2F3 | 2578B4 | FFFFFF | 153852 | 5E8BAB | 0096FF |
| rustbutton.buttongroup.normal | 414B31 | 1A1A1A/95 | 595648 | D2C8C0 | 96B75B | FFFFFF | 000000 | FFFFFF | 212220 |
| rustbutton.chatbarbuttons | 738D45 | BBD988 | 87A159 | DBEEBC | 96B75B | FFFFFF | 525B42 | 738D45/36 | D4EEAE |
| rustbutton.clan.action | 000000/25 | BAB1A8 | 000000/50 | BAB1A8 | 000000/19 | BAB1A8 | 000000/13 | BAB1A8 | BAB1A8 |
| rustbutton.clan.checkbox | 504D48/50 | E4DAD1 | 504D48 | E4DAD1 | 5D7239 | E4DAD1 | 504D48/25 | E4DAD1 | 000000/0 |
| rustbutton.clan.tab | 000000/25 | BAB1A8 | 000000/50 | BAB1A8 | BAB1A8/13 | BAB1A8 | 000000/13 | BAB1A8 | BAB1A8 |
| rustbutton.danger | B23925 | F8D4CE | CD412B | F8D4CE | CD7467 | F8E3E0 | 000000 | FFFFFF | FF7E69 |
| rustbutton.deathscreen.respawn | 5D7238/30 | 92BC48 | 5D7238/39 | 92BC48 | 425227/39 | 92BC48 | 000000 | FFFFFF | 92BC48/94 |
| rustbutton.demodanger | 5A3228 | F8D4CE | CD412B | F8D4CE | CD7467 | F8E3E0 | 000000 | FFFFFF | E0D6CD |
| rustbutton.demofolder | 34434A | FFFFFF | 236493 | FFFFFF | 3F6073 | FFFFFF | 000000 | FFFFFF | 5193C3 |
| rustbutton.demoplayback | 2D2C27 | C9C0B8 | 33312B | E8DDD4 | 605C51 | F7F0EB | 000000 | FFFFFF | 706B66 |
| rustbutton.demoshot | 333824 | 8FC432 | 3E432E | 8EC531 | 445425 | 8DC531 | 000000 | FFFFFF | 8FC432 |
| rustbutton.demotimeline | 171715 | 7D7A75 | AA4734 | E8DDD4 | AA4734 | E2DACE | 000000 | FFFFFF | 7D7A75 |
| rustbutton.dosstyle | 371209 | 371209 | FFFFFF | FFFFFF | 371209 | 371209 | 000000 | FFFFFF | DA320E |
| rustbutton.dosstyleinverted | DA320E | DA320E | FFFFFF | FFFFFF | 371209 | 371209 | 000000 | FFFFFF | 371209 |
| rustbutton.grey | 46443F | C9C0B8 | 595650 | D7CEC5 | 3A3834 | B8B1A9 | 000000 | FFFFFF | ECE9E3/35 |
| rustbutton.header | 738D45 | 252621 | 738D45 | 171714 | 738D45 | B2E062 | 000000 | FFFFFF | 252621 |
| rustbutton.iotoggle | FFFFFF/6 | FFFFFF/6 | C8C7C7/6 | FFFFFF/6 | FFFFFF/6 | F7F0EB | FFFFFF/6 | FFFFFF/6 | F7EBE1/71 |
| rustbutton.listitem | 2B2924/0 | F7EBE1/64 | F7EBE1/17 | F7EBE1 | 738D45 | F7F0EB | 000000 | FFFFFF | 4D483D |
| rustbutton.lootall | BBB0A7/8 | E4DBD1/31 | BBB0A7/16 | E4DBD1/71 | BBB0A7/12 | E4DBD1/55 | BBB0A7/8 | E4DBD1/50 | E4DBD1/31 |
| rustbutton.mapmarkerlistdelete | 000000/0 | F8D4CE | CD412B | F8D4CE | CD7467 | F8E3E0 | 000000 | FFFFFF | E0D6CD/27 |
| rustbutton.menu | CFCFCF | F7EBE1/18 | FFFFFF | E8DDD4 | FFFFFF | F7EBE1 | FFFFFF | FFFFFF | 706B66 |
| rustbutton.menu-dark | 000000/22 | C9C0B8 | 000000/32 | E8DDD4 | 000000/40 | F7F0EB | 000000 | FFFFFF | F7EBE1/23 |
| rustbutton.menu-notice-banreport | 4A5438 | 8AB937/94 | 33312B | E8DDD4 | 605C51 | F7F0EB | 4D5939 | 93BC49/94 | 323C21 |
| rustbutton.menu-optionstoggle | 2B2924/0 | C9C0B8 | 2B2924/17 | E8DDD4 | 2B2924/62 | F7F0EB | 000000 | FFFFFF | F7EBE1/23 |
| rustbutton.menu-right | 2B2924/0 | C9C0B8 | CD412B | E8DDD4 | CD412B | F7F0EB | 000000 | FFFFFF | F7EBE1/23 |
| rustbutton.menu-right-alert | CD412B | C9C0B8 | 9A2A18 | E8DDD4 | CD412B | F7F0EB | 000000 | FFFFFF | FFFFFF |
| rustbutton.missiontoggle | BAB1A8/25 | E4DAD1 | BAB1A8 | E4DAD1 | 5D7239 | 8EC62F | 000000 | FFFFFF | FFFFFF |
| rustbutton.normal | 2B2924 | C9C0B8 | 33312B | E8DDD4 | 605C51 | F7F0EB | 000000 | FFFFFF | 706B66 |
| rustbutton.refresh.blue | 1E547B | 1E547B | 1E547B | 1E547B | 1E547B | 1E547B | 565F65/40 | 565F65/40 | 0096FF |
| rustbutton.serverbrowser | F7EBE1/13 | F7EBE1 | F7EBE1/16 | F7EBE1 | 738D45/69 | F7EBE1 | F7EBE1/4 | F7EBE1 | F7EBE1 |
| rustbutton.servertag | 111111 | F7EBE1/80 | 0D0C0C/15 | F7EBE1/80 | 0D0C0C/33 | F7EBE1 | 1F6BA0/40 | F7EBE1/80 | F7EBE1/80 |
| rustbutton.servertag.black | 000000/0 | F7EBE1/80 | 0D0C0C/15 | F7EBE1/80 | 0D0C0C/33 | F7EBE1 | 000000 | F7EBE1/80 | F7EBE1/80 |
| rustbutton.servertag.premium | F5EDED | 1E1E1E/80 | FFFFFF | 1E1E1E/80 | FFFFFF/62 | 1E1E1E/80 | FFFFFF/52 | 1E1E1E/80 | F7EBE1/80 |
| rustbutton.servertag.tutorial | 000000/0 | F7EBE1/80 | 0D0C0C/15 | F7EBE1/80 | 0D0C0C/33 | F7EBE1 | 25A01F/40 | F7EBE1/80 | F7EBE1/80 |
| rustbutton.sleepingbagdelete | B23925 | F8D4CE | CD412B | F8D4CE | B23925 | F8D4CE | 000000 | FFFFFF | FF7E69 |
| rustbutton.success | 738D45 | BBD988 | 87A159 | DBEEBC | 96B75B | FFFFFF | 525B42 | 738D45/36 | 9DCF45 |
| rustbutton.success.toggle | 2B2924 | C9C0B8 | 33312B | E8DDD4 | 605C51 | F7F0EB | 000000 | FFFFFF | 706B66 |
| rustbutton.success.toggle.techtree | 2B2924 | C9C0B8 | 33312B | E8DDD4 | 738D45 | BBD988 | 2B2924/31 | C9C0B8/31 | 706B66 |
| rustbutton.tab.red | 4E4A41 | F7EBE1 | 59554A | F7EBE1 | CD412B | F8D4CE | 000000 | FFFFFF | F7EBE1 |
| rustbutton.toggle | 2B2924 | 787160 | 34312B | 8B836F | 738D45 | F7F0EB | 000000 | FFFFFF | 4D483D |
| rustbutton.toggle.demo | 353430 | E4DAD1 | 575550 | E4DAD1 | 5D7239 | F7F0EB | 000000 | FFFFFF | E4DAD1 |
| rustbutton.toggle.workshop | 000000/0 | 787160 | 34312B | 8B836F | 8DBD38/50 | F7F0EB | 000000 | FFFFFF | 383E2D |
| rustbutton.toolbar.normal | 2B2924/0 | C9C0B8 | 33312B | E8DDD4 | 738D45 | F7F0EB | 000000 | FFFFFF | CD412B |
| rustbutton.transparent | 738D45/0 | BBD988/0 | 87A159/0 | DBEEBC/0 | 96B75B/0 | FFFFFF/0 | 525B42/0 | 738D45/0 | F7EBE1 |
| rustbutton.transparentteamdock | 738D45/0 | BBD988/0 | 87A159/31 | DBEEBC/0 | 96B75B/0 | FFFFFF/0 | 525B42/0 | 738D45/0 | F7EBE1 |
| rustbutton.videoplayer.volume | 333824 | 8FC432 | 3E432E | 8EC531 | 445425 | 8DC531 | 000000 | FFFFFF | 738D45 |
| rustimagebutton.toggle.danger | 4F4E4C | 908B87 | 757471 | 9C9692 | 3F221F | AA4734 | 000000 | FFFFFF | 908B87 |
| rustimagebutton.toggle.success | 4F4E4C | 908B87 | 757471 | 9C9692 | 738D45 | 9DCF45 | 000000 | FFFFFF | 908B87 |
| rustinput.assignfriend | F7EBE1/30 | F7EBE1 | F7EBE1/25 | F7EBE1 | F7EBE1/25 | F7EBE1/71 | 000000 | FFFFFF | F7EBE1 |
| rustinput.ioconfig | A8A29E/0 | F7EBE1/71 | A8A29E/0 | F7EBE1/71 | A8A29E/0 | F7EBE1/71 | 000000 | FFFFFF | F7EBE1/71 |
| rustinput.normal | 414B31 | B5DD6F | 414B31 | B5DD6F | 444D32 | B5DD6F | 000000 | FFFFFF | B5DD6F/35 |
| rustinput.serverbrowser | 0D0C0C/33 | E4DAD1 | 0D0C0C/45 | E4DAD1 | 0D0C0C/45 | E4DAD1 | 0D0C0C/33 | E4DAD1 | E4DAD1 |
| rustinput.transparent | 000000/10 | E4DAD1 | 000000/22 | E4DAD1 | 000000/22 | E4DAD1 | 000000/10 | E4DAD1 | E4DAD1 |
| rustoption.normal | 2A2A21 | C9C0B8 | 303026 | E8DDD4 | 605C51 | F7F0EB | 000000 | FFFFFF | 738D45 |
| rustslider.demo | C4C4C4/4 | C4C4C4/34 | C4C4C4/4 | C4C4C4/34 | C4C4C4/4 | C4C4C4/34 | 000000 | FFFFFF | C4C4C4/34 |
| rustslider.ioconfig | C4C4C4/17 | F7EBE1/14 | C4C4C4/17 | F7EBE1/14 | C4C4C4/17 | F7EBE1/14 | 000000 | FFFFFF | C4C4C4/34 |
| rustslider.normal | 475235 | 738D45 | 475235 | 84A44C | 475235 | 8BB04A | 000000 | FFFFFF | 9DCF45 |
| rustslider.white | FFFFFF/0 | FFFFFF | FFFFFF/0 | FFFFFF | FFFFFF | FFFFFF | FFFFFF | FFFFFF | FFFFFF |
| rustslider.workshopblue | F7EBE1/6 | 45538D | F7EBE1/6 | 45538D | F7EBE1/6 | 45538D | 000000 | FFFFFF | C4C4C4/34 |
| rustslider.workshopcutoff | F7EBE1/6 | FFD272/33 | F7EBE1/6 | FFD272/33 | F7EBE1/6 | FFD272/33 | 000000 | FFFFFF | C4C4C4/34 |
| rustslider.workshopgreen | F7EBE1/6 | 738D45 | F7EBE1/6 | 738D45 | F7EBE1/6 | 738D45 | 000000 | FFFFFF | C4C4C4/34 |
| rustslider.workshopred | F7EBE1/6 | 8D4545 | F7EBE1/6 | 8D4545 | F7EBE1/6 | 8D4545 | 000000 | FFFFFF | C4C4C4/34 |
| rusttoggle.normal.off | 2D3840 | 506879 | 2D3840 | 5C778B | 96B75B | FFFFFF | 000000 | FFFFFF | 9DCF45 |
| rusttoggle.normal.on | 1F6BA0 | 92C2E5 | 1F6BA0 | A1D0F3 | 1F6BA0 | 92C2E5 | 000000 | FFFFFF | 9DCF45 |
| rusttoggle.success.off | 2E3A1A | 53603C | 6D8248 | A5B48C | 96B75B | FFFFFF | 000000 | FFFFFF | 9DCF45 |
| rusttoggle.success.on | 738D45 | BBD988 | 87A159 | DBEEBC | 96B75B | FFFFFF | 525B42 | 738D45/36 | 9DCF45 |
| serveradmin_playerentry | 222222/40 | FFFFFF | 464646/40 | FFFFFF | 5D7239 | FFFFFF | 000000 | FFFFFF | FFFFFF |
| serveradmin_ugc_stub_expand | 151413/50 | FFFFFF | 242423/59 | FFFFFF | 151413/50 | FFFFFF | 000000 | FFFFFF | FFFFFF |
| tabcontrol.button.normal | 2B2924 | 787160 | 34312B | 8B836F | 403C33 | F7F0EB | 000000 | FFFFFF | 4D483D |
| tabcontrol.button.sidebar | 2B2924 | 787160 | 34312B | 8B836F | 738D45 | F7F0EB | 000000 | FFFFFF | 4D483D |
| tabcontrol.normal | 16160D/0 | 403C33 | 4B4538/0 | 403C33 | 1F6BA0/0 | 403C33 | 000000/0 | 403C33 | 9DCF45 |
| tabcontrol.sidebar | 2A2A22 | 403C33 | 2A2A22 | 403C33/0 | 1F6BA0/0 | 403C33/0 | 000000/0 | 403C33/0 | 9DCF45 |
| timelinemarker | 70664B | 403C33 | 998C67 | 403C33/0 | 8FB943 | 403C33/0 | 000000/0 | 403C33/0 | 9DCF45 |
| ui.tweaks.dropdown.item | F7EBE1/1 | F7EBE1/50 | F7EBE1/5 | F7EBE1/50 | F7EBE1/1 | F7EBE1/50 | F7EBE1/1 | F7EBE1/50 | F7EBE1/50 |
| ui_apartmentterminal_plot | 000000/0 | FFFFFF | 879F9E/2 | FFFFFF | D9FFFD/3 | FFFFFF | A3C0BF/3 | FFFFFF | FFFFFF |
| ui_apartmentterminal_tab | 323B3D | 000000/66 | 5E6F73 | 000000 | A3C0BF | 0D0D16 | A3C0BF/3 | FFFFFF | 0D0D16 |
| vendingadminmenu_amountbuttonstyle | 000000/44 | E4DAD1 | 242323/47 | ECE3DB | 1A1717/66 | E4DAD1 | 000000/10 | FFFFFF | ECE3DB/12 |
| vendingadminmenu_amountbuttonstylelight | F8D4D4/9 | E4DAD1 | F8D4D4/12 | ECE3DB | F8D4D4/10 | E4DAD1 | FAE6E6/4 | FFFFFF | FFF4EB/35 |
| vendingadminmenu_createsellorderstyle | 5D7239/80 | 9DBF5F | 718C44/60 | 9DBF5F | 5D7239/90 | 9DBF5F | 5D7239/15 | 9DBF5F/15 | 9DBF5F |
| vendingadminmenu_existingsellorder | BAB1A8/6 | 000000 | BAB1A8/10 | 000000 | BAB1A8/20 | 000000 | 000000/10 | FFFFFF | 000000/12 |
| vendingadminmenu_itemsearch_dark | 222222/90 | E4DAD1 | 222222/50 | ECE3DB | 222222 | E4DAD1 | 000000/10 | FFFFFF | ECE3DB/12 |
| vendingadminmenu_itemsearch_light | 3A3333/90 | E4DAD1 | 3A3333/50 | ECE3DB | 3A3333 | E4DAD1 | 000000/10 | FFFFFF | ECE3DB/12 |
| vendingadminmenu_removeallstyle | AA4734/35 | C55A46 | C35F4C/47 | C55A46 | AA4734/81 | C55A46 | AA4734/10 | C55A46/30 | C55A46 |
| vendingadminmenu_removestyle | AA4734/20 | B44A36 | AA4734/39 | B44A36 | AA4734/64 | B44A36 | AA4734/8 | B44A36/20 | B44A36 |
| vendingadminmenu_searchlight | FFE8E8/4 | F8F1EB | FFE8E8/10 | C9C0B8/76 | FFE8E8/20 | E4DAD1 | FFE8E8/6 | E4DAD1/18 | D4BEAB/47 |
| vendingcustomer_buystyle | 5D7239/80 | 9DBF5F | 718C44/60 | 9DBF5F | 5D7239/90 | 9DBF5F | 5D7239/15 | 9DBF5F/15 | 9DBF5F |

## 2. UI parts inside game objects

Every text, image, button and input the files hold, with its own colours. Plain white (the default) is left out unless it is the only colour.

| Part | Object | Colours | File |
|---|---|---|---|
| Button | Cancel | m_Colors.m_HighlightedColor=F5F5F5, m_Colors.m_PressedColor=C8C8C8, m_Colors.m_SelectedColor=F5F5F5, m_Colors.m_DisabledColor=C8C8C8/50 | content |
| Button | CancelButton | m_Colors.m_HighlightedColor=F5F5F5, m_Colors.m_PressedColor=C8C8C8, m_Colors.m_SelectedColor=F5F5F5, m_Colors.m_DisabledColor=C8C8C8/50 | skinnables |
| Button | DialogBackground | m_Colors.m_HighlightedColor=F5F5F5, m_Colors.m_PressedColor=C8C8C8, m_Colors.m_SelectedColor=F5F5F5, m_Colors.m_DisabledColor=C8C8C8/50 | content |
| Button | SetButton | m_Colors.m_HighlightedColor=F5F5F5, m_Colors.m_PressedColor=C8C8C8, m_Colors.m_SelectedColor=F5F5F5, m_Colors.m_DisabledColor=C8C8C8/50 | skinnables |
| Button | SteamUserButton | m_Colors.m_NormalColor=FFFFFF/0, m_Colors.m_HighlightedColor=FFFFFF/24, m_Colors.m_PressedColor=FFFFFF/16, m_Colors.m_SelectedColor=FFFFFF/24, m_Colors.m_DisabledColor=5E5E5E/16 | content |
| Button | SteamUserButton (1) | m_Colors.m_NormalColor=FFFFFF/0, m_Colors.m_HighlightedColor=FFFFFF/24, m_Colors.m_PressedColor=FFFFFF/16, m_Colors.m_SelectedColor=FFFFFF/24, m_Colors.m_DisabledColor=5E5E5E/16 | content |
| Button | SteamUserButton (10) | m_Colors.m_NormalColor=FFFFFF/0, m_Colors.m_HighlightedColor=FFFFFF/24, m_Colors.m_PressedColor=FFFFFF/16, m_Colors.m_SelectedColor=FFFFFF/24, m_Colors.m_DisabledColor=5E5E5E/16 | content |
| Button | SteamUserButton (11) | m_Colors.m_NormalColor=FFFFFF/0, m_Colors.m_HighlightedColor=FFFFFF/24, m_Colors.m_PressedColor=FFFFFF/16, m_Colors.m_SelectedColor=FFFFFF/24, m_Colors.m_DisabledColor=5E5E5E/16 | content |
| Button | SteamUserButton (2) | m_Colors.m_NormalColor=FFFFFF/0, m_Colors.m_HighlightedColor=FFFFFF/24, m_Colors.m_PressedColor=FFFFFF/16, m_Colors.m_SelectedColor=FFFFFF/24, m_Colors.m_DisabledColor=5E5E5E/16 | content |
| Button | SteamUserButton (3) | m_Colors.m_NormalColor=FFFFFF/0, m_Colors.m_HighlightedColor=FFFFFF/24, m_Colors.m_PressedColor=FFFFFF/16, m_Colors.m_SelectedColor=FFFFFF/24, m_Colors.m_DisabledColor=5E5E5E/16 | content |
| Button | SteamUserButton (4) | m_Colors.m_NormalColor=FFFFFF/0, m_Colors.m_HighlightedColor=FFFFFF/24, m_Colors.m_PressedColor=FFFFFF/16, m_Colors.m_SelectedColor=FFFFFF/24, m_Colors.m_DisabledColor=5E5E5E/16 | content |
| Button | SteamUserButton (5) | m_Colors.m_NormalColor=FFFFFF/0, m_Colors.m_HighlightedColor=FFFFFF/24, m_Colors.m_PressedColor=FFFFFF/16, m_Colors.m_SelectedColor=FFFFFF/24, m_Colors.m_DisabledColor=5E5E5E/16 | content |
| Button | SteamUserButton (6) | m_Colors.m_NormalColor=FFFFFF/0, m_Colors.m_HighlightedColor=FFFFFF/24, m_Colors.m_PressedColor=FFFFFF/16, m_Colors.m_SelectedColor=FFFFFF/24, m_Colors.m_DisabledColor=5E5E5E/16 | content |
| Button | SteamUserButton (7) | m_Colors.m_NormalColor=FFFFFF/0, m_Colors.m_HighlightedColor=FFFFFF/24, m_Colors.m_PressedColor=FFFFFF/16, m_Colors.m_SelectedColor=FFFFFF/24, m_Colors.m_DisabledColor=5E5E5E/16 | content |
| Button | SteamUserButton (8) | m_Colors.m_NormalColor=FFFFFF/0, m_Colors.m_HighlightedColor=FFFFFF/24, m_Colors.m_PressedColor=FFFFFF/16, m_Colors.m_SelectedColor=FFFFFF/24, m_Colors.m_DisabledColor=5E5E5E/16 | content |
| Button | SteamUserButton (9) | m_Colors.m_NormalColor=FFFFFF/0, m_Colors.m_HighlightedColor=FFFFFF/24, m_Colors.m_PressedColor=FFFFFF/16, m_Colors.m_SelectedColor=FFFFFF/24, m_Colors.m_DisabledColor=5E5E5E/16 | content |
| Image | Buttons | m_Color=FFFFFF/39 | skinnables |
| Image | Cancel | m_Color=E97563/47 | content |
| Image | CancelButton | m_Color=E97563/47 | skinnables |
| Image | CassetteImage | m_Color=FFFFFF | items |
| Image | CassettePanel | m_Color=FFFFFF/39 | items |
| Image | Friends | m_Color=FFFFFF/39 | content |
| Image | FriendsList | m_Color=2B2924/13 | content |
| Image | Grey | m_Color=838383/25 | content |
| Image | Image | m_Color=1D201F/17 | content |
| Image | ImageContainer | m_Color=F7EBE1/4 | items |
| Image | InputField | m_Color=F7EBE1/30 | skinnables |
| Image | Loot.Header | m_Color=F7EBE1/4 | items |
| Image | Panel | m_Color=1D201F/59 | content |
| Image | Panel | m_Color=1D201F/93 | skinnables |
| Image | Panel | m_Color=2B2924/85 | content |
| Image | Panel | m_Color=FFFFE6 | items |
| Image | Panel | m_Color=FFFFFF/39 | content |
| Image | RustButton.Normal | m_Color=414B31 | content |
| Image | RustInput | m_Color=C8BFB7 | items |
| Image | RustInput | m_Color=F7EBE1/0 | items |
| Image | RustInput.InputField | m_Color=F7EBE1/30 | content |
| Image | SetButton | m_Color=92A76C | skinnables |
| Image | SteamUserButton | m_Color=F7EBE1 | content |
| Image | SteamUserButton (1) | m_Color=F7EBE1 | content |
| Image | SteamUserButton (10) | m_Color=F7EBE1 | content |
| Image | SteamUserButton (11) | m_Color=F7EBE1 | content |
| Image | SteamUserButton (2) | m_Color=F7EBE1 | content |
| Image | SteamUserButton (3) | m_Color=F7EBE1 | content |
| Image | SteamUserButton (4) | m_Color=F7EBE1 | content |
| Image | SteamUserButton (5) | m_Color=F7EBE1 | content |
| Image | SteamUserButton (6) | m_Color=F7EBE1 | content |
| Image | SteamUserButton (7) | m_Color=F7EBE1 | content |
| Image | SteamUserButton (8) | m_Color=F7EBE1 | content |
| Image | SteamUserButton (9) | m_Color=F7EBE1 | content |
| Image | UI.Dialog.AssignToFriend | m_Color=000000/15 | skinnables |
| Image | UI.Dialog.AuthorizeFriend | m_Color=000000/15 | content |
| Image | UI.Dialog.SleepingBag.Rename | m_Color=000000/15 | skinnables |
| NonDrawingGraphic | DialogBackground | m_Color=FFFFFF | content |
| Outline | Center Text | m_EffectColor=000000 | content |
| Outline | HackingText | m_EffectColor=000000 | content |
| Outline | Lower Text | m_EffectColor=000000 | content |
| Outline | MainText | m_EffectColor=000000 | content |
| Outline | TimerText | m_EffectColor=000000 | content |
| RTLTMP_InputField | InputField | m_Colors.m_HighlightedColor=F5F5F5, m_Colors.m_PressedColor=C8C8C8, m_Colors.m_SelectedColor=F5F5F5, m_Colors.m_DisabledColor=C8C8C8/50, m_CaretColor=323232, m_SelectionColor=A8CEFF/75 | skinnables |
| RTLTMP_InputField | RustInput | m_Colors.m_HighlightedColor=F5F5F5, m_Colors.m_PressedColor=C8C8C8, m_Colors.m_SelectedColor=F5F5F5, m_Colors.m_DisabledColor=C8C8C8/50, m_CaretColor=323232, m_SelectionColor=738D45 | items |
| RTLTMP_InputField | RustInput.InputField | m_Colors.m_HighlightedColor=F5F5F5, m_Colors.m_PressedColor=C8C8C8, m_Colors.m_SelectedColor=F5F5F5, m_Colors.m_DisabledColor=C8C8C8/50, m_CaretColor=323232, m_SelectionColor=A8CEFF/75 | content |
| RawImage | BlueprintIcon | m_Color=FFFFFF/18 | content |
| RawImage | BlueprintIcon | m_Color=FFFFFF/4 | content |
| RawImage | Image | m_Color=1D0E04 | items |
| RawImage | Image | m_Color=FFFFFF | items |
| RawImage | ImageLarge | m_Color=FFFFFF | content |
| RawImage | ImageSmall | m_Color=FFFFFF | content |
| RawImage | Interference | m_Color=FFFFFF | content |
| RawImage | RawImage | m_Color=6E0000/84 | content |
| RustButton | RustButton.Normal | Normal.Bg=000000, Hovered.Bg=000000, Pressed.Bg=000000, Disabled.Bg=000000 | content |
| RustIcon | Icon | m_fontColor=B5DD6F/35 | content |
| RustInput | InputField | Normal.Bg=000000, Hovered.Bg=000000, Pressed.Bg=000000, Disabled.Bg=000000 | skinnables |
| RustInput | RustInput | Normal.Bg=000000, Hovered.Bg=000000, Pressed.Bg=000000, Disabled.Bg=000000 | items |
| RustInput | RustInput.InputField | Normal.Bg=000000, Hovered.Bg=000000, Pressed.Bg=000000, Disabled.Bg=000000 | content |
| RustText | AssignToAFriendText | m_fontColor=F7EBE1/57 | content |
| RustText | DisabledMessages | m_fontColor=F7EBE1 | items |
| RustText | Extra | m_fontColor=F7EBE1/18 | content |
| RustText | Label.Normal | m_fontColor=242424 | skinnables |
| RustText | Placeholder | m_fontColor=2B2924/44 | items |
| RustText | Placeholder | m_fontColor=F7EBE1 | content |
| RustText | Text | m_fontColor=2B2924 | items |
| RustText | Text | m_fontColor=2B2924/99 | items |
| RustText | Text | m_fontColor=B5DD6F | content |
| RustText | Text | m_fontColor=F7EBE1 | content |
| RustText | Text | m_fontColor=F7EBE1/58 | content |
| RustText | Text | m_fontColor=F7EBE1/71 | content |
| RustText | Title | m_fontColor=F7EBE1/86 | items |
| RustText | TitleText | m_fontColor=F7EBE1/57 | skinnables |
| SteamUserButton | SteamUserButton | colorTeamOnline=A2DB40, colorTeamOffline=9CC852/54, colorFriendOnline=52CFFD, colorFriendOffline=418EAB, colorOnline=F7EBE1/90, colorOffline=737373/44 | content |
| SteamUserButton | SteamUserButton (1) | colorTeamOnline=A2DB40, colorTeamOffline=9CC852/54, colorFriendOnline=52CFFD, colorFriendOffline=418EAB, colorOnline=F7EBE1/90, colorOffline=737373/44 | content |
| SteamUserButton | SteamUserButton (10) | colorTeamOnline=A2DB40, colorTeamOffline=9CC852/54, colorFriendOnline=52CFFD, colorFriendOffline=418EAB, colorOnline=F7EBE1/90, colorOffline=737373/44 | content |
| SteamUserButton | SteamUserButton (11) | colorTeamOnline=A2DB40, colorTeamOffline=9CC852/54, colorFriendOnline=52CFFD, colorFriendOffline=418EAB, colorOnline=F7EBE1/90, colorOffline=737373/44 | content |
| SteamUserButton | SteamUserButton (2) | colorTeamOnline=A2DB40, colorTeamOffline=9CC852/54, colorFriendOnline=52CFFD, colorFriendOffline=418EAB, colorOnline=F7EBE1/90, colorOffline=737373/44 | content |
| SteamUserButton | SteamUserButton (3) | colorTeamOnline=A2DB40, colorTeamOffline=9CC852/54, colorFriendOnline=52CFFD, colorFriendOffline=418EAB, colorOnline=F7EBE1/90, colorOffline=737373/44 | content |
| SteamUserButton | SteamUserButton (4) | colorTeamOnline=A2DB40, colorTeamOffline=9CC852/54, colorFriendOnline=52CFFD, colorFriendOffline=418EAB, colorOnline=F7EBE1/90, colorOffline=737373/44 | content |
| SteamUserButton | SteamUserButton (5) | colorTeamOnline=A2DB40, colorTeamOffline=9CC852/54, colorFriendOnline=52CFFD, colorFriendOffline=418EAB, colorOnline=F7EBE1/90, colorOffline=737373/44 | content |
| SteamUserButton | SteamUserButton (6) | colorTeamOnline=A2DB40, colorTeamOffline=9CC852/54, colorFriendOnline=52CFFD, colorFriendOffline=418EAB, colorOnline=F7EBE1/90, colorOffline=737373/44 | content |
| SteamUserButton | SteamUserButton (7) | colorTeamOnline=A2DB40, colorTeamOffline=9CC852/54, colorFriendOnline=52CFFD, colorFriendOffline=418EAB, colorOnline=F7EBE1/90, colorOffline=737373/44 | content |
| SteamUserButton | SteamUserButton (8) | colorTeamOnline=A2DB40, colorTeamOffline=9CC852/54, colorFriendOnline=52CFFD, colorFriendOffline=418EAB, colorOnline=F7EBE1/90, colorOffline=737373/44 | content |
| SteamUserButton | SteamUserButton (9) | colorTeamOnline=A2DB40, colorTeamOffline=9CC852/54, colorFriendOnline=52CFFD, colorFriendOffline=418EAB, colorOnline=F7EBE1/90, colorOffline=737373/44 | content |
| Text | Center Text | m_Color=86FF7C | content |
| Text | HackingText | m_Color=59FF4C/70 | content |
| Text | Lower Text | m_Color=86FF7C | content |
| Text | MainText | m_Color=86FF7C | content |
| Text | Placeholder | m_Color=2B2924/65 | items |
| Text | Text | m_Color=2B2924/99 | items |
| Text | TimerText | m_Color=59FF4C/70 | content |
| TextMeshPro | PlayerNameText | m_fontColor=000000/95 | skinnables |
| TextMeshPro | room number label | m_fontColor=0E0E0E/95 | content |
| TextMeshPro | room number label | m_fontColor=370000 | content |
| TextMeshPro | room number label | m_fontColor=8E7C5E/85 | content |

## 3. Colour-blind choices the game offers (AccessibilityColourCollection)

Each is a list of options the player can pick in the game's settings. Option 0 is the default.

| Collection | Options |
|---|---|
| BuildingBlockedZone | 0: FF0002; 1: 4FE9F4; 2: F44FE1; 3: F4EE4F |
| HealthVitals | 0: A5DD43/62 + A5DD43/12; 1: 8343DD/62 + 8343DD/12; 2: DD4643/62 + DD4643/12; 3: 43DDD4/62 + 43DDD4/12; 4: DD8143/62 + DD8143/12 |
| HungerVitals | 0: FB8B39/58; 1: 5D7239/72; 2: 65B6EC/72; 3: EC6581/72 |
| HydrationVitals | 0: 4FB0F4/72; 1: F44F60/72; 2: 4FF44F/72; 3: F4DD4F/72 |
| IOArrow_Input | 0: 00B0FF; 1: FF3300; 2: 4FF44F; 3: F4DD4F |
| IOArrow_Output | 0: FF3300; 1: 00B0FF; 2: 4FF44F; 3: F4DD4F |
| MessageCards | 0: FFFF00/94; 1: 019FB2/94; 2: B20185/94; 3: 01B20C/94; 4: FFE323/94; 5: FF8123/94 |
| MessageClan | 0: C91ED8/94; 1: 019FB2/94; 2: B20185/94; 3: 01B20C/94; 4: FFE323/94; 5: FF8123/94 |
| MessageDiscord | 0: 00FFFF/94; 1: 019FB2/94; 2: B20185/94; 3: 01B20C/94; 4: FFE323/94; 5: FF8123/94 |
| MessageGlobal | 0: FFFFFF; 1: 019FB2/94; 2: B20185/94; 3: 01B20C/94; 4: FFE323/94; 5: FF8123/94 |
| MessageLocal | 0: AAEE31/94; 1: 019FB2/94; 2: B20185/94; 3: 01B20C/94; 4: FFE323/94; 5: FF8123/94 |
| MessageTeam | 0: AAEE31/94; 1: 019FB2/94; 2: B20185/94; 3: 01B20C/94; 4: FFE323/94; 5: FF8123/94 |
| NameTagAlly | 0: 0F9BFD/94; 1: AF52BB/94; 2: BBB952/94; 3: C5392F/94 |
| NameTagClan | 0: C91ED8; 1: 019FB2; 2: B20134; 3: 01B20C; 4: FFE323 |
| NameTagEnemy | 0: B23401; 1: 019FB2; 2: B20185; 3: 01B20C; 4: FFE323 |
| NameTagTeam | 0: A8EE31/94; 1: 019FB2/94; 2: B20185/94; 3: 01B20C/94; 4: FFE323/94; 5: FF8123/94 |

## 4. Wire and hose colours (WireColorSettings)

Electric Color Settings: 4D4D4D, DB3B3B, 95BF4B, 1F6BA0, FFD272, FF50F2, 723E98, FF843A, FFFFFF, 00FDFF, FFFFFF

Industrial Color Settings: 808080, DB3B3B, 95BF4B, 1F6BA0, FFD272, F300FF, 6E00FF, FF7600, 00FDFF, FFFFFF

Fluidic Color Settings: 808080, DB3B3B, 95BF4B, 1F6BA0, FFD272, F300FF, 6E00FF, FF7600, FFFFFF, 00FDFF, FFFFFF


## 5. Every UI colour, most used first

All distinct colours from parts 1 and 2, with how often they appear.

| Colour | Uses | Examples |
|---|---|---|
| FFFFFF | 325 | CassetteImage, DialogBackground, Image, ImageLarge |
| E4DAD1 | 131 | buttonrow_demolist, engineui2_console_autocomplete, engineui2_console_autocomplete_dark, engineui2_console_autocomplete_hover |
| 000000 | 128 | Center Text, HackingText, InputField, Lower Text |
| BAB1A8 | 60 | engineui2_console_commandlist_changed, engineui2_devtools_tabbutton, engineui2_toggletools_layer, menuui2_button_default_grey |
| C9C0B8 | 55 | buttonstyle, container.popup.normal, form.horizontal.normal, form.vertical.normal |
| ECE3DB | 55 | engineui2_toggletools_layer, menuui2_button_blacktransparent, menuui2_button_closeicon, menuui2_button_default_grey |
| F7EBE1 | 53 | DisabledMessages, Placeholder, SteamUserButton, SteamUserButton (1) |
| E4DAD1/70 | 33 | engineui2_console_autocomplete, engineui2_console_autocomplete_dark, engineui2_console_autocomplete_hover, engineui2_console_commandlist_changed |
| 5D7239 | 30 | buttonrow_demolist, devlist_button, engineui2_console_autocomplete, engineui2_console_autocomplete_dark |
| 222222 | 27 | copypaste_filebutton_line, copypaste_filebutton_line_even, engineui2_console_autocomplete, engineui2_console_input |
| F7F0EB | 24 | aiuitoggle, buttonstyle, clickableimage, container.popup.normal |
| FFFFFF/24 | 24 | SteamUserButton, SteamUserButton (1), SteamUserButton (10), SteamUserButton (11) |
| CD412B | 23 | devlist_button_favouritebutton, menuui2_button_warning_red, menuui2_loadingscreen_cancel, menuui2_serverbrowser_quitserver |
| E4DAD1/50 | 22 | engineui2_console_autocomplete, engineui2_console_autocomplete_dark, engineui2_console_autocomplete_hover, engineui2_console_commandlist_changed |
| F7EBE1/80 | 22 | rustbutton.servertag, rustbutton.servertag.black, rustbutton.servertag.premium, rustbutton.servertag.tutorial |
| C4C4C4/34 | 21 | rustslider.demo, rustslider.ioconfig, rustslider.workshopblue, rustslider.workshopcutoff |
| 738D45 | 19 | RustInput, rustbutton.chatbarbuttons, rustbutton.header, rustbutton.listitem |
| E8DDD4 | 18 | buttonstyle, clickableimage, container.popup.normal, form.horizontal.normal |
| FFFFFF/16 | 18 | SteamUserButton, SteamUserButton (1), SteamUserButton (10), SteamUserButton (11) |
| ECE3DB/47 | 18 | menuui2_loadingscreen_cancel, menuui2_serverbrowser_general, menuui2_serverbrowser_tag_hardcore, menuui2_serverbrowser_tag_premium |
| 333333 | 17 | engineui2_console_autocomplete, engineui2_console_autocomplete_dark, engineui2_console_autocomplete_hover, engineui2_console_commandlist_changed |
| E4DAD1/2 | 15 | engineui2_console_autocomplete, engineui2_console_autocomplete_dark, engineui2_console_autocomplete_hover, engineui2_console_commandlist_changed |
| 9DCF45 | 15 | menuui2_serverbrowser_checkbox, menuui2_serverbrowser_tag_premium, rustbutton.success, rustbutton.success.toggle.techtree |
| F5F5F5 | 14 | Cancel, CancelButton, DialogBackground, InputField |
| E4DAD1/53 | 13 | engineui2_console_input, menuui2_button_default_grey, menuui2_button_default_grey_alt, menuui2_button_default_grey_light |
| 2B2924 | 13 | Text, aiuitoggle, buttonstyle, container.popup.normal |
| F7EBE1/90 | 13 | SteamUserButton, SteamUserButton (1), SteamUserButton (10), SteamUserButton (11) |
| 605C51 | 12 | buttonstyle, clickableimage, container.popup.normal, dropdown.normal |
| F7EBE1/6 | 12 | rustslider.workshopblue, rustslider.workshopcutoff, rustslider.workshopgreen, rustslider.workshopred |
| 9DBF5F | 12 | vendingadminmenu_createsellorderstyle, vendingcustomer_buystyle |
| A2DB40 | 12 | SteamUserButton, SteamUserButton (1), SteamUserButton (10), SteamUserButton (11) |
| 9CC852/54 | 12 | SteamUserButton, SteamUserButton (1), SteamUserButton (10), SteamUserButton (11) |
| 52CFFD | 12 | SteamUserButton, SteamUserButton (1), SteamUserButton (10), SteamUserButton (11) |
| 418EAB | 12 | SteamUserButton, SteamUserButton (1), SteamUserButton (10), SteamUserButton (11) |
| 737373/44 | 12 | SteamUserButton, SteamUserButton (1), SteamUserButton (10), SteamUserButton (11) |
| 5E5E5E/16 | 12 | SteamUserButton, SteamUserButton (1), SteamUserButton (10), SteamUserButton (11) |
| B3AAA3 | 11 | clickableimage, container.popup.normal, form.horizontal.normal, form.vertical.normal |
| BAB1A8/40 | 11 | engineui2_console_autocomplete, engineui2_console_autocomplete_dark, engineui2_console_commandlist_changed, engineui2_devtools_tabbutton |
| F7EBE1/71 | 11 | Text, rustbutton.iotoggle, rustinput.assignfriend, rustinput.ioconfig |
| F8D4CE | 10 | rustbutton.danger, rustbutton.demodanger, rustbutton.mapmarkerlistdelete, rustbutton.sleepingbagdelete |
| D6E5BD | 10 | rustbutton.chatbarbuttons, rustbutton.success, rustslider.normal, rusttoggle.normal.off |
| E4DAD1/9 | 10 | menuui2_popup_buttongray, menuui2_popup_cartbutton, menuui2_popup_cartbutton_dark, menuui2_popup_cartbutton_incart |
| 33312B | 9 | buttonstyle, clickableimage, container.popup.normal, rustbutton.demoplayback |
| 371209 | 9 | rustbutton.dosstyle, rustbutton.dosstyleinverted |
| BCE07E | 9 | rustbutton.chatbarbuttons, rustbutton.success, rustslider.normal, rusttoggle.normal.off |
| AA4734 | 9 | menuui2_button_warning_grey, menuui2_button_warning_red, menuui2_navbar_optionsbtn_warning, menuui2_steaminventory_deletebutton |
| F1E6DB | 9 | menuui2_popup_cartbutton, menuui2_popup_cartbutton_dark, menuui2_popup_cartbutton_incart |
| 706B66 | 8 | container.popup.normal, form.horizontal.normal, form.vertical.normal, rustbutton.demoplayback |
| BAB1A8/20 | 8 | engineui2_toggletools_layer, menuui2_button_default_grey, menuui2_button_default_grey_alt, menuui2_button_default_grey_light |
| 000000/10 | 8 | menuui2_serverbrowser_general, menuui2_settings_option_bindresetbutton, rustinput.transparent, vendingadminmenu_amountbuttonstyle |
| C9C0B8/47 | 8 | engineui2_console_input, menuui2_hero_changelog, menuui2_serverbrowser_general, menuui2_store_cartrow |
| 1E547B | 8 | rustbutton.alt, rustbutton.altwithdisable, rustbutton.refresh.blue |
| D9D7D6 | 8 | menuui2_store_steambutton, menuui2_store_steambutton2 |
| BAB1A8/50 | 8 | menuui2_store_steambutton, menuui2_store_steambutton2 |
| F7EBE1/50 | 8 | ui.tweaks.dropdown.item |
| 000000/44 | 7 | menuui2_settings_option_bindkey_off, menuui2_settings_option_bindkey_on, menuui2_settings_option_configurecontrolsbutton, menuui2_settings_option_resetbutton |
| 40403D | 7 | menuui2_button_default_grey_alt, menuui2_button_rustplus_paired, menuui2_button_rustplus_unpaired, menuui2_popup_buttongray |
| 403C33 | 7 | tabcontrol.button.normal, tabcontrol.normal, tabcontrol.sidebar, timelinemarker |
| C8C8C8 | 7 | Cancel, CancelButton, DialogBackground, InputField |
| C8C8C8/50 | 7 | Cancel, CancelButton, DialogBackground, InputField |
| 748E48/50 | 6 | menuui2_settings_option_bindkey_off, menuui2_settings_option_bindkey_on, menuui2_settings_option_configurecontrolsbutton, menuui2_settings_option_resetbutton |
| 000000/60 | 6 | menuui2_button_blacktransparent, menuui2_button_closeicon, menuui2_serverbrowser_entry, menuui2_serverbrowser_entry_favourites |
| 000000/30 | 6 | menuoption.normal, menuui2_serverbrowser_entry_odd, menuui2_settings_option_bindresetbutton, menuui2_settings_option_dropdownitem |
| EDE4DD | 6 | menuui2_serverbrowser_entry, menuui2_serverbrowser_entry_favourites, menuui2_serverbrowser_entry_odd |
| 96B75B | 6 | rustbutton.buttongroup.normal, rustbutton.chatbarbuttons, rustbutton.success, rusttoggle.normal.off |
| C55A46 | 6 | vendingadminmenu_removeallstyle |
| 605A4C | 6 | aiuitoggle, rustbutton.listitem, rustbutton.toggle, rustbutton.toggle.workshop |
| 843225 | 6 | rustbutton.alert |
| D9CFC4 | 6 | engineui2_console_input, menuui2_popup_buttoncart, menuui2_popup_buttongreen, menuui2_store_cartrow |
| FFFFFF/6 | 6 | rustbutton.iotoggle |
| D6D6D6 | 6 | menuui2_serverbrowser_connecttoserver, menuui2_serverbrowser_quitserver |
| 8EC62E | 6 | menuui2_store_backbutton |
| B44A36 | 6 | vendingadminmenu_removestyle |
| 000000/19 | 5 | menuui2_settings_option_bindkey_on, menuui2_settings_option_configurecontrolsbutton, menuui2_settings_option_resetbutton, menuui2_settings_option_safemodebutton |
| ECE3DB/70 | 5 | menuui2_settings_option_bindkey_off, menuui2_settings_tabstyle, vendingadminmenu_amountbuttonstyle, vendingadminmenu_itemsearch_dark |
| 414B31 | 5 | RustButton.Normal, dropdown.normal, rustbutton.buttongroup.normal, rustinput.normal |
| 0D0C0C/33 | 5 | rustbutton.servertag, rustbutton.servertag.black, rustbutton.servertag.tutorial, rustinput.serverbrowser |
| 413F3D/29 | 5 | menuui2_popup_buttongray, menuui2_popup_cartbutton, menuui2_popup_cartbutton_dark, menuui2_popup_cartbutton_incart |
| 7E9A4E/50 | 5 | menuui2_serverbrowser_general, menuui2_serverbrowser_tag_hardcore, menuui2_serverbrowser_tag_premium, menuui2_serverbrowser_tag_regular |
| F7EBE1/78 | 5 | rustbutton.accessorytoggle |
| 5D7239/60 | 5 | menuui2_settings_option_dropdownitemselected, rustbutton.accessorytoggle |
| C9C0B8/40 | 5 | menuui2_button_map, menuui2_chat_collapse_button, menuui2_home_quickjoin_row, menuui2_serverbrowser_button |
| E0D6CD | 5 | rustbutton.demodanger, rustbutton.mapmarkerlistdelete |
| 787160 | 5 | aiuitoggle, rustbutton.toggle, rustbutton.toggle.workshop, tabcontrol.button.normal |
| 34312B | 5 | aiuitoggle, rustbutton.toggle, rustbutton.toggle.workshop, tabcontrol.button.normal |
| 8B836F | 5 | aiuitoggle, rustbutton.toggle, rustbutton.toggle.workshop, tabcontrol.button.normal |
| 111111/60 | 5 | menuui2_settings_optionstyle, menuui2_settings_optionstyle_nopress, menuui2_settings_optionstyle_slider |
| 4D483D | 5 | aiuitoggle, rustbutton.listitem, rustbutton.toggle, tabcontrol.button.normal |
| 0096FF | 5 | rustbutton.alt, rustbutton.altwithdisable, rustbutton.refresh.blue |
| 5D7238 | 5 | menuui2_popup_cartbutton_incart, menuui2_serverbrowser_connecttoserver, menuui2_store_backbutton |
| 2B2B2B | 5 | engineui2_console_input, menuui2_popup_cartbutton_dark, menuui2_store_tabsubbutton |
| 16160D | 5 | menuui2_serverbrowser_calltoaction |
| 8EC531 | 4 | rustbutton.demoshot, rustbutton.videoplayer.volume |
| 8DC531 | 4 | rustbutton.deathscreen.respawn, rustbutton.demoshot, rustbutton.videoplayer.volume |
| 92B35B/50 | 4 | menuui2_settings_option_bindkey_on, menuui2_settings_option_configurecontrolsbutton, menuui2_settings_option_resetbutton, menuui2_settings_option_safemodebutton |
| ECE3DB/79 | 4 | menuui2_button_blacktransparent, menuui2_button_primary_green, menuui2_button_warning_red, menuui2_steaminventory_deletebutton |
| ECE3DB/12 | 4 | menuui2_settings_tabstyle, vendingadminmenu_amountbuttonstyle, vendingadminmenu_itemsearch_dark, vendingadminmenu_itemsearch_light |
| ECE3DB/4 | 4 | vendingadminmenu_amountbuttonstyle, vendingadminmenu_existingsellorder, vendingadminmenu_itemsearch_dark, vendingadminmenu_itemsearch_light |
| 8A837D | 4 | menuui2_chat_inputfield, menuui2_searchbar |
| 86817D/69 | 4 | menuui2_serverbrowser_button, menuui2_serverbrowser_entry, menuui2_serverbrowser_entry_favourites, menuui2_serverbrowser_entry_odd |
| FF7E69 | 4 | rustbutton.danger, rustbutton.sleepingbagdelete, rustbutton.tab.red |
| 524E4B | 4 | menuui2_settings_gesturewidget, menuui2_settings_gesturewidgetempty |
| 1B1A17 | 4 | menuui2_hero_readmore |
| BBD988 | 4 | rustbutton.chatbarbuttons, rustbutton.success, rustbutton.success.toggle.techtree, rusttoggle.success.on |
| DBEEBC | 4 | rustbutton.chatbarbuttons, rustbutton.success, rusttoggle.success.off, rusttoggle.success.on |
| E6DBD0 | 4 | menuui2_popup_buttoncart, menuui2_popup_buttongray, menuui2_popup_buttongreen, menuui2_settings_crosshairpreviewbutton |
| 908B87 | 4 | rustimagebutton.toggle.danger, rustimagebutton.toggle.success |
| 9C9692 | 4 | rustimagebutton.toggle.danger, rustimagebutton.toggle.success |
| 222121 | 4 | menuui2_store_inventorybutton_red |
| B5DD6F | 4 | Text, rustinput.normal |
| C9C0B8/76 | 4 | engineui2_console_input, menuui2_store_cartrow, menuui2_store_searchbar, vendingadminmenu_searchlight |
| 333333/48 | 4 | menuui2_button_rustplus_disabled |
| BAB1A8/15 | 4 | menuui2_button_rustplus_disabled |
| 333333/15 | 4 | menuui2_button_rustplus_disabled |
| 1E1E1E | 4 | menuui2_serverbrowser_needspremium |
| 9DBF5F/15 | 4 | vendingadminmenu_createsellorderstyle, vendingcustomer_buystyle |
| 000000/15 | 4 | UI.Dialog.AssignToFriend, UI.Dialog.AuthorizeFriend, UI.Dialog.SleepingBag.Rename, menuui2_settings_option_dropdownitem |
| FF0000 | 4 | menu.normal, menuui2_steaminventory_cratebutton, menuui2_steaminventory_itembutton, menuui2_store_skinitem |
| 0D0D16 | 4 | ui_apartmentterminal_tab |
| 1E1E1E/80 | 4 | rustbutton.servertag.premium |
| FFFFFF/39 | 4 | Buttons, CassettePanel, Friends, Panel |
| 8FC432 | 3 | rustbutton.demoshot, rustbutton.videoplayer.volume |
| 92BC48 | 3 | rustbutton.deathscreen.respawn |
| 504D48/50 | 3 | menuui2_settings_option_applychangesbutton, rustbutton.clan.checkbox |
| BAB1A8/14 | 3 | menuui2_button_default_grey_light, menuui2_settings_searchbar |
| C4C4C4/17 | 3 | rustslider.ioconfig |
| F7EBE1/14 | 3 | rustslider.ioconfig |
| 000000/50 | 3 | menuui2_button_blacktransparent, rustbutton.clan.action, rustbutton.clan.tab |
| ECE3DB/28 | 3 | vendingadminmenu_amountbuttonstyle, vendingadminmenu_itemsearch_dark, vendingadminmenu_itemsearch_light |
| 565A54/30 | 3 | menuui2_serverbrowser_entry, menuui2_serverbrowser_entry_favourites, menuui2_serverbrowser_entry_odd |
| EDE4DD/95 | 3 | menuui2_serverbrowser_entry, menuui2_serverbrowser_entry_favourites, menuui2_serverbrowser_entry_odd |
| C9C0B8/20 | 3 | menuui2_serverbrowser_entry, menuui2_serverbrowser_entry_favourites, menuui2_serverbrowser_entry_odd |
| AAEE31/94 | 3 | menu.normal, rustbutton.buttongroup.normal, rustbutton.menu-notice-banreport |
| 141313 | 3 | menuui2_settings_gesturereset, menuui2_settings_gesturewidget, menuui2_settings_gesturewidgetempty |
| 000000/20 | 3 | menuui2_serverbrowser_entry, menuui2_serverbrowser_entry_favourites, menuui2_settings_option_applychangesbutton |
| 8EC62F | 3 | devlist_button_givebutton, rustbutton.missiontoggle |
| 8D4545 | 3 | rustslider.workshopred |
| DA320E | 3 | rustbutton.dosstyle, rustbutton.dosstyleinverted |
| F7EBE1/30 | 3 | InputField, RustInput.InputField, rustinput.assignfriend |
| E4DAD1/30 | 3 | menuui2_navbar_main_button, menuui2_navbar_optionsbtn_grey, menuui2_navbar_optionsbtn_warning |
| E4DAD1/80 | 3 | menuui2_navbar_main_button, menuui2_notification_seen |
| D2CAC0 | 3 | menuui2_settings_gesturewidget, menuui2_settings_gesturewidgetempty |
| 000000/13 | 3 | devlist_button, rustbutton.clan.action, rustbutton.clan.tab |
| 87A159 | 3 | rustbutton.chatbarbuttons, rustbutton.success, rusttoggle.success.on |
| 525B42 | 3 | rustbutton.chatbarbuttons, rustbutton.success, rusttoggle.success.on |
| 738D45/36 | 3 | rustbutton.chatbarbuttons, rustbutton.success, rusttoggle.success.on |
| 738D45/33 | 3 | rustbutton.chatbarbuttons, rustbutton.success, rusttoggle.success.on |
| 5E5E5E | 3 | menuui2_popup_cartbutton, menuui2_steaminventory_deletebutton |
| 000000/17 | 3 | menuui2_popup_buttongray, menuui2_popup_buttongreen, menuui2_store_tabstyle |
| 000000/40 | 3 | devlist_button_favouritebutton, menuui2_serverbrowser_general, rustbutton.menu-dark |
| 2B2B2B/40 | 3 | menuui2_serverbrowser_tag_hardcore, menuui2_serverbrowser_tag_regular, menuui2_serverbrowser_tag_softcore |
| 918A84 | 3 | menuui2_serverbrowser_tag_regular, menuui2_serverbrowser_tag_softcore |
| CD7467 | 3 | rustbutton.danger, rustbutton.demodanger, rustbutton.mapmarkerlistdelete |
| F8E3E0 | 3 | rustbutton.danger, rustbutton.demodanger, rustbutton.mapmarkerlistdelete |
| F7EBE1/23 | 3 | rustbutton.menu-dark, rustbutton.menu-optionstoggle, rustbutton.menu-right |
| F7EBE1/96 | 3 | rustbutton.menu-dark, rustbutton.menu-optionstoggle, rustbutton.menu-right |
| 000000/22 | 3 | rustbutton.menu-dark, rustinput.transparent |
| 111111/30 | 3 | menuui2_settings_optionstyle, menuui2_settings_optionstyle_nopress, menuui2_settings_optionstyle_slider |
| FFD272/33 | 3 | rustslider.workshopcutoff |
| 475235 | 3 | rustslider.normal |
| 363636 | 3 | menuui2_popup_cartbutton_dark, menuui2_serverbrowser_needspremium |
| F7EBE1/4 | 3 | ImageContainer, Loot.Header, rustbutton.serverbrowser |
| E4DAD1/40 | 3 | menuui2_button_primary_green, menuui2_button_warning_red, menuui2_settings_option_dropdownitemselected |
| 000000/16 | 3 | menuui2_popup_buttongreen, menuui2_settings_gesturelistbutton_locked, menuui2_settings_gesturelistbutton_unlocked |
| BAB1A8/13 | 3 | menuui2_settings_gesturelistbutton_locked, menuui2_settings_gesturelistbutton_unlocked, rustbutton.clan.tab |
| 0D0C0C/15 | 3 | rustbutton.servertag, rustbutton.servertag.black, rustbutton.servertag.tutorial |
| 6F8C38 | 3 | menuui2_notification, menuui2_notification_seen |
| B23925 | 3 | rustbutton.danger, rustbutton.sleepingbagdelete |
| 938D87 | 3 | menuui2_steaminventory_cratebutton |
| 236493 | 3 | rustbutton.alt, rustbutton.altwithdisable, rustbutton.demofolder |
| 5193C3 | 3 | rustbutton.demofolder |
| 5F7538 | 3 | menuui2_chat_collapse_button |
| C4C4C4/4 | 3 | rustslider.demo |
| F7EBE1/1 | 3 | ui.tweaks.dropdown.item |
| 1F6BA0 | 3 | rusttoggle.normal.on |
| AA4735 | 3 | menuui2_settings_optionstyle_slider |
| E4DAD1/18 | 3 | menuui2_store_searchbar, vendingadminmenu_searchlight |
| 45538D | 3 | rustslider.workshopblue |
| 86FF7C | 3 | Center Text, Lower Text, MainText |
| 323232 | 3 | InputField, RustInput, RustInput.InputField |
| 333824 | 2 | rustbutton.demoshot, rustbutton.videoplayer.volume |
| 3E432E | 2 | rustbutton.demoshot, rustbutton.videoplayer.volume |
| 445425 | 2 | rustbutton.demoshot, rustbutton.videoplayer.volume |
| 92BC48/94 | 2 | rustbutton.deathscreen.respawn |
| 504D48 | 2 | menuui2_settings_option_applychangesbutton, rustbutton.clan.checkbox |
| BAB1A8/2 | 2 | menuui2_button_default_grey_light, menuui2_settings_searchbar |
| FFF4EB/35 | 2 | vendingadminmenu_amountbuttonstylelight |
| 8A837D/80 | 2 | menuui2_chat_inputfield, menuui2_searchbar |
| 8A837D/45 | 2 | menuui2_chat_inputfield, menuui2_searchbar |
| 8A837D/50 | 2 | menuui2_chat_inputfield, menuui2_searchbar |
| 8A837D/40 | 2 | menuui2_chat_inputfield, menuui2_searchbar |
| 222222/20 | 2 | menuui2_chat_inputfield, menuui2_searchbar |
| 8A837D/30 | 2 | menuui2_chat_inputfield, menuui2_searchbar |
| 141313/76 | 2 | menuui2_settings_gesturereset, menuui2_settings_gesturewidgetempty |
| C9C0B8/21 | 2 | menuui2_settings_gesturereset |
| 000000/78 | 2 | devlist_button_givebutton |
| FFFFFF/1 | 2 | engineui2_devtools_tabbutton, menuui2_settings_gesturelistbutton_unlocked |
| 222222/60 | 2 | engineui2_devtools_tabbutton, menuui2_store_tabbutton |
| 0D0C0C/45 | 2 | rustinput.serverbrowser |
| F7EBE1/25 | 2 | rustinput.assignfriend |
| BAB1A8/10 | 2 | menuui2_serverbrowser_checkbox, vendingadminmenu_existingsellorder |
| 5D7238/60 | 2 | menuui2_serverbrowser_checkbox, menuui2_serverbrowser_connecttoserver |
| 161515 | 2 | menuui2_settings_gesturewidget, menuui2_settings_gesturewidgetempty |
| 5A6A38 | 2 | menuui2_settings_gesturewidget, menuui2_settings_gesturewidgetempty |
| E4DAD1/43 | 2 | menuui2_settings_gesturewidgetempty |
| 6D8643 | 2 | devlist_button, menuui2_button_primary_green |
| F7EBE1/52 | 2 | rustbutton.transparent, rustbutton.transparentteamdock |
| D9CEC4/77 | 2 | menuui2_popup_buttongray, menuui2_settings_crosshairpreviewbutton |
| 000000/21 | 2 | rustbutton.accessorytoggle |
| 8FC631 | 2 | rustbutton.accessorytoggle |
| 5B524B/70 | 2 | menuui2_button_map, menuui2_serverbrowser_button |
| 151413/50 | 2 | serveradmin_ugc_stub_expand |
| 252621 | 2 | rustbutton.header |
| 171714 | 2 | rustbutton.header |
| A3FF00 | 2 | rustbutton.header, rustbutton.toolbar.normal |
| AA4734/35 | 2 | menuui2_button_warning_red, vendingadminmenu_removeallstyle |
| C55A46/30 | 2 | vendingadminmenu_removeallstyle |
| 4F4E4C | 2 | rustimagebutton.toggle.danger, rustimagebutton.toggle.success |
| 757471 | 2 | rustimagebutton.toggle.danger, rustimagebutton.toggle.success |
| 222222/90 | 2 | menuui2_home_quickjoin_row, vendingadminmenu_itemsearch_dark |
| A9A29C | 2 | menuui2_home_quickjoin_row, menuui2_small_rounded_button |
| 111111 | 2 | menuui2_home_quickjoin_row, rustbutton.servertag |
| 403E36 | 2 | form.horizontal.normal, form.vertical.normal |
| 383E2D | 2 | rustbutton.toggle.workshop |
| 222121/80 | 2 | menuui2_store_inventorybutton_red |
| 222121/33 | 2 | menuui2_store_inventorybutton_red |
| B5DD6F/35 | 2 | Icon, rustinput.normal |
| 7D7A75 | 2 | rustbutton.demotimeline |
| E2DACE | 2 | rustbutton.demotimeline |
| 2D3840 | 2 | rusttoggle.normal.off |
| 5D7239/10 | 2 | menuui2_store_cartrow |
| F7EBE1/18 | 2 | Extra, rustbutton.menu |
| 111111/50 | 2 | menuui2_settings_optionstyle, menuui2_settings_tabstyle |
| 444444 | 2 | menuui2_popup_cartbutton |
| ECE9E3/35 | 2 | rustbutton.grey |
| 464442 | 2 | menuui2_settings_crosshairpreviewbutton |
| 565F65/40 | 2 | rustbutton.refresh.blue |
| 5D7239/80 | 2 | vendingadminmenu_createsellorderstyle, vendingcustomer_buystyle |
| 718C44/60 | 2 | vendingadminmenu_createsellorderstyle, vendingcustomer_buystyle |
| 5D7239/90 | 2 | vendingadminmenu_createsellorderstyle, vendingcustomer_buystyle |
| 5D7239/15 | 2 | vendingadminmenu_createsellorderstyle, vendingcustomer_buystyle |
| 181818/82 | 2 | copypaste_filebutton_line, copypaste_filebutton_line_even |
| BAB1A8/32 | 2 | menuui2_settings_gesturelistbutton_locked, menuui2_settings_gesturelistbutton_unlocked |
| 6F8C38/12 | 2 | menuui2_notification |
| 6F8C38/80 | 2 | menuui2_notification, menuui2_notification_seen |
| 222222/50 | 2 | menuui2_hero_changelog, vendingadminmenu_itemsearch_dark |
| B7B7B4/68 | 2 | menuui2_serverbrowser_connecttoserver, menuui2_serverbrowser_quitserver |
| B7B7B4/47 | 2 | menuui2_serverbrowser_connecttoserver, menuui2_serverbrowser_quitserver |
| B7B7B4/49 | 2 | menuui2_serverbrowser_connecttoserver, menuui2_serverbrowser_quitserver |
| FFAEA0 | 2 | rustbutton.danger, rustbutton.sleepingbagdelete |
| 8EC62E/33 | 2 | menuui2_store_backbutton |
| C9C0B8/19 | 2 | menuui2_button_primary_blue, menuui2_button_primary_green |
| C9C0B8/13 | 2 | menuui2_button_primary_blue, menuui2_button_primary_green |
| A3C0BF/3 | 2 | ui_apartmentterminal_plot, ui_apartmentterminal_tab |
| 838383/52 | 2 | dropdown.normal, rustoption.normal |
| 80BBE5 | 2 | rustbutton.alt, rustbutton.altwithdisable |
| C9E2F3 | 2 | rustbutton.alt, rustbutton.altwithdisable |
| 3BAEFF | 2 | rustbutton.alt, rustbutton.altwithdisable |
| 2578B4 | 2 | rustbutton.alt, rustbutton.altwithdisable |
| ADD0E9 | 2 | rustbutton.alt, rustbutton.altwithdisable |
| 000000/25 | 2 | rustbutton.clan.action, rustbutton.clan.tab |
| E4DAD1/14 | 2 | menuui2_settings_gesturewidget |
| E4DAD1/19 | 2 | menuui2_popup_buttongreen |
| 5D5855 | 2 | menu.normal, menuoption.normal |
| 4B4B4B | 2 | menu.normal, menuoption.normal |
| BAB1A8/53 | 2 | menuui2_settings_gesturelistbutton_locked |
| 141311/30 | 2 | menuui2_settings_gesturelistbutton_locked |
| 312E2D/50 | 2 | menuui2_small_rounded_button |
| 373737 | 2 | menuui2_store_steambutton2 |
| 2A2A22 | 2 | tabcontrol.sidebar |
| 5093C5 | 2 | menuui2_button_primary_blue |
| BBB0A7/8 | 2 | rustbutton.lootall |
| E4DBD1/31 | 2 | rustbutton.lootall |
| E4DBD1/71 | 2 | rustbutton.lootall |
| E4DBD1/55 | 2 | rustbutton.lootall |
| E4DBD1/50 | 2 | rustbutton.lootall |
| 92C2E5 | 2 | rusttoggle.normal.on |
| 272623 | 2 | menuui2_button_warning_grey |
| 111111/9 | 2 | menuui2_settings_optionstyle_nopress, menuui2_settings_optionstyle_slider |
| 2D2D2D | 2 | menuui2_notification_seen |
| 59FF4C/70 | 2 | HackingText, TimerText |
| F7EBE1/57 | 2 | AssignToAFriendText, TitleText |
| E97563/47 | 2 | Cancel, CancelButton |
| A8CEFF/75 | 2 | InputField, RustInput.InputField |
| 2B2924/99 | 2 | Text |
| 2D2C27 | 1 | rustbutton.demoplayback |
| 5D7238/30 | 1 | rustbutton.deathscreen.respawn |
| 5D7238/39 | 1 | rustbutton.deathscreen.respawn |
| 425227/39 | 1 | rustbutton.deathscreen.respawn |
| 5E8420 | 1 | rustbutton.videoplayer.volume |
| 504D48/25 | 1 | rustbutton.clan.checkbox |
| F8D4D4/9 | 1 | vendingadminmenu_amountbuttonstylelight |
| F8D4D4/12 | 1 | vendingadminmenu_amountbuttonstylelight |
| F8D4D4/10 | 1 | vendingadminmenu_amountbuttonstylelight |
| FFF4EB/40 | 1 | vendingadminmenu_amountbuttonstylelight |
| FAE6E6/4 | 1 | vendingadminmenu_amountbuttonstylelight |
| EEE6E0/4 | 1 | vendingadminmenu_amountbuttonstylelight |
| C9C0B8/49 | 1 | menuui2_button_blacktransparent |
| C9C0B8/10 | 1 | menuui2_button_blacktransparent |
| 000000/89 | 1 | menuui2_button_blacktransparent |
| 3A3333/90 | 1 | vendingadminmenu_itemsearch_light |
| 3A3333/50 | 1 | vendingadminmenu_itemsearch_light |
| 3A3333 | 1 | vendingadminmenu_itemsearch_light |
| 3C3C3C | 1 | menuui2_chat_inputfield |
| 1A1A1A/95 | 1 | rustbutton.buttongroup.normal |
| 212220 | 1 | rustbutton.buttongroup.normal |
| 595648 | 1 | rustbutton.buttongroup.normal |
| D2C8C0 | 1 | rustbutton.buttongroup.normal |
| DDD2C9 | 1 | rustbutton.buttongroup.normal |
| 1B1B1B | 1 | menuui2_settings_gesturereset |
| 6D9824 | 1 | devlist_button_givebutton |
| 5C6F41 | 1 | engineui2_console_autocomplete_hover |
| 4E4A41 | 1 | rustbutton.tab.red |
| 59554A | 1 | rustbutton.tab.red |
| 2E2929/31 | 1 | menuui2_navbar_main_button |
| 45423F | 1 | menuui2_settings_gesturewidgetempty |
| D09B43 | 1 | menuui2_hero_readmore |
| 1B1A17/60 | 1 | menuui2_hero_readmore |
| B28130 | 1 | menuui2_hero_readmore |
| 1B1A17/80 | 1 | menuui2_hero_readmore |
| 9F7329 | 1 | menuui2_hero_readmore |
| 2E2E2E | 1 | menuui2_steaminventory_deletebutton |
| F2533B | 1 | menuui2_steaminventory_deletebutton |
| 2E2929/40 | 1 | menuui2_serverbrowser_tag_premium |
| 000000/53 | 1 | menuui2_settings_option_bindkey_off |
| 000000/46 | 1 | menuui2_settings_option_bindkey_off |
| 242323/47 | 1 | vendingadminmenu_amountbuttonstyle |
| 1A1717/66 | 1 | vendingadminmenu_amountbuttonstyle |
| 3C3C3A/50 | 1 | menuui2_button_map |
| B6AEA7/50 | 1 | menuui2_button_map |
| 86817D/40 | 1 | menuui2_button_map |
| 40403D/90 | 1 | menuui2_button_map |
| C9C0B8/70 | 1 | menuui2_button_map |
| 242423/59 | 1 | serveradmin_ugc_stub_expand |
| B2E062 | 1 | rustbutton.header |
| E0D6CD/27 | 1 | rustbutton.mapmarkerlistdelete |
| E4DAD1/45 | 1 | menuui2_settings_option_applychangesbutton |
| C35F4C/47 | 1 | vendingadminmenu_removeallstyle |
| AA4734/81 | 1 | vendingadminmenu_removeallstyle |
| AA4734/10 | 1 | vendingadminmenu_removeallstyle |
| 3F221F | 1 | rustimagebutton.toggle.danger |
| 5A3228 | 1 | rustbutton.demodanger |
| FFFFFF/5 | 1 | menuui2_serverbrowser_header |
| 70664B | 1 | timelinemarker |
| 998C67 | 1 | timelinemarker |
| 8FB943 | 1 | timelinemarker |
| 2C2C2C | 1 | engineui2_console_autocomplete_dark |
| 8DBD38/50 | 1 | rustbutton.toggle.workshop |
| E04932 | 1 | menuui2_store_inventorybutton_red |
| AB3724 | 1 | menuui2_store_inventorybutton_red |
| CD412B/28 | 1 | menuui2_store_inventorybutton_red |
| B5DD6F/45 | 1 | rustinput.normal |
| 444D32 | 1 | rustinput.normal |
| 171715 | 1 | rustbutton.demotimeline |
| 2B2924/17 | 1 | rustbutton.menu-optionstoggle |
| 2B2924/62 | 1 | rustbutton.menu-optionstoggle |
| 000000/58 | 1 | devlist_button_favouritebutton |
| 111111/20 | 1 | buttonrow_demolist |
| 111111/40 | 1 | buttonrow_demolist |
| FFD272 | 1 | rustbutton.alert |
| CAA557 | 1 | rustbutton.alert |
| CAA557/54 | 1 | rustbutton.alert |
| 506879 | 1 | rusttoggle.normal.off |
| 5C778B | 1 | rusttoggle.normal.off |
| 9A2A18 | 1 | rustbutton.menu-right-alert |
| FFFFFF/94 | 1 | rustbutton.menu-right-alert |
| BAB1A8/25 | 1 | rustbutton.missiontoggle |
| B6AEA7 | 1 | menuui2_serverbrowser_button |
| 40403D/60 | 1 | menuui2_serverbrowser_button |
| 9E4845/90 | 1 | menuui2_button_rustplus_unpaired |
| 934340/50 | 1 | menuui2_button_rustplus_unpaired |
| A34A47 | 1 | menuui2_button_rustplus_unpaired |
| 87A159/31 | 1 | rustbutton.transparentteamdock |
| 5D7239/21 | 1 | menuui2_store_cartrow |
| 3A4627/6 | 1 | menuui2_store_cartrow |
| CFCFCF | 1 | rustbutton.menu |
| 000000/80 | 1 | menuui2_settings_optionstyle |
| 90B84B | 1 | tabcontrol.button.normal |
| 67823A | 1 | menuui2_popup_buttoncart |
| 84A44C | 1 | rustslider.normal |
| 8BB04A | 1 | rustslider.normal |
| 46443F | 1 | rustbutton.grey |
| 595650 | 1 | rustbutton.grey |
| D7CEC5 | 1 | rustbutton.grey |
| ECE9E3/40 | 1 | rustbutton.grey |
| 3A3834 | 1 | rustbutton.grey |
| B8B1A9 | 1 | rustbutton.grey |
| ECE3DB/73 | 1 | menuui2_settings_tabstyle |
| C8C7C7/6 | 1 | rustbutton.iotoggle |
| F7EBE1/64 | 1 | rustbutton.listitem |
| F7EBE1/17 | 1 | rustbutton.listitem |
| 413F3D | 1 | menuui2_settings_crosshairpreviewbutton |
| DBDBDB | 1 | menuui2_serverbrowser_needspremium |
| 778188/40 | 1 | rustbutton.refresh.blue |
| F7EBE1/13 | 1 | rustbutton.serverbrowser |
| F7EBE1/16 | 1 | rustbutton.serverbrowser |
| 738D45/69 | 1 | rustbutton.serverbrowser |
| 181818/72 | 1 | copypaste_filebutton_line_even |
| 4A5438 | 1 | rustbutton.menu-notice-banreport |
| 8AB937/94 | 1 | rustbutton.menu-notice-banreport |
| 323C21 | 1 | rustbutton.menu-notice-banreport |
| 4D5939 | 1 | rustbutton.menu-notice-banreport |
| 93BC49/94 | 1 | rustbutton.menu-notice-banreport |
| D7CDC2 | 1 | menuui2_popup_cartbutton_incart |
| 6C8441 | 1 | menuui2_popup_cartbutton_incart |
| 2E3A1A | 1 | rusttoggle.success.off |
| 53603C | 1 | rusttoggle.success.off |
| 6D8248 | 1 | rusttoggle.success.off |
| A5B48C | 1 | rusttoggle.success.off |
| ECE3DB/50 | 1 | menuui2_loadingscreen_cancel |
| CD412B/70 | 1 | menuui2_loadingscreen_cancel |
| 000000/35 | 1 | menuui2_settings_option_bindresetbutton |
| 413F3D/30 | 1 | menuui2_settings_option_dropdownitem |
| 0E0E0E/43 | 1 | menuui2_settings_gesturelistbutton_unlocked |
| BAB1A8/60 | 1 | menuui2_settings_gesturelistbutton_unlocked |
| 53682F/50 | 1 | menuui2_settings_gesturelistbutton_unlocked |
| 25A01F/40 | 1 | rustbutton.servertag.tutorial |
| 55462A | 1 | engineui2_console_commandlist_changed |
| 6F8C38/23 | 1 | menuui2_notification |
| C02939 | 1 | aiuitoggle |
| CD412B/63 | 1 | menuui2_serverbrowser_quitserver |
| 000000/24 | 1 | menuui2_social_dmpicker |
| 000000/4 | 1 | menuui2_social_dmpicker |
| 708944 | 1 | menuui2_store_backbutton |
| 3E4C25/28 | 1 | menuui2_store_backbutton |
| 5D7239/37 | 1 | menuui2_button_primary_green |
| 323B3D | 1 | ui_apartmentterminal_tab |
| 000000/66 | 1 | ui_apartmentterminal_tab |
| 5E6F73 | 1 | ui_apartmentterminal_tab |
| A3C0BF | 1 | ui_apartmentterminal_tab |
| D4EEAE | 1 | rustbutton.chatbarbuttons |
| 2A2A21 | 1 | rustoption.normal |
| 303026 | 1 | rustoption.normal |
| A1DD37 | 1 | rustoption.normal |
| 222222/80 | 1 | menuui2_hero_changelog |
| 879F9E/2 | 1 | ui_apartmentterminal_plot |
| D9FFFD/3 | 1 | ui_apartmentterminal_plot |
| 8A837E | 1 | menuui2_settings_gesturewidget |
| 141313/47 | 1 | menuui2_settings_gesturewidget |
| 34434A | 1 | rustbutton.demofolder |
| 3F6073 | 1 | rustbutton.demofolder |
| 161414/80 | 1 | menuui2_button_closeicon |
| 242020/10 | 1 | menuui2_button_closeicon |
| 000000/90 | 1 | menuui2_button_closeicon |
| 1F1D1D/95 | 1 | menuui2_button_closeicon |
| 242020/15 | 1 | menuui2_button_closeicon |
| 161414/90 | 1 | menuui2_button_closeicon |
| 838383 | 1 | menuoption.normal |
| 838383/27 | 1 | menuoption.normal |
| 95BF4B | 1 | menuoption.normal |
| CDEC96/86 | 1 | menuoption.normal |
| 0E0E0E/24 | 1 | menuui2_settings_gesturelistbutton_locked |
| 2B2924/31 | 1 | rustbutton.success.toggle.techtree |
| C9C0B8/31 | 1 | rustbutton.success.toggle.techtree |
| 706B66/31 | 1 | rustbutton.success.toggle.techtree |
| 6E8741 | 1 | menuui2_chat_collapse_button |
| 383838/80 | 1 | menuui2_small_rounded_button |
| 000000/32 | 1 | rustbutton.menu-dark |
| BAB1A8/6 | 1 | vendingadminmenu_existingsellorder |
| 000000/12 | 1 | vendingadminmenu_existingsellorder |
| 000000/28 | 1 | vendingadminmenu_existingsellorder |
| 000000/70 | 1 | vendingadminmenu_existingsellorder |
| 6C6C6C | 1 | menuui2_store_steambutton2 |
| 8A837D/60 | 1 | menuui2_searchbar |
| 413F3D/7 | 1 | menuui2_store_tabsubbutton |
| 5FAEE9 | 1 | menuui2_button_primary_blue |
| 245274 | 1 | menuui2_button_primary_blue |
| BBB0A7/16 | 1 | rustbutton.lootall |
| BBB0A7/12 | 1 | rustbutton.lootall |
| 153852 | 1 | rustbutton.altwithdisable |
| 5E8BAB | 1 | rustbutton.altwithdisable |
| 037BCF | 1 | rustbutton.altwithdisable |
| 353430 | 1 | rustbutton.toggle.demo |
| 575550 | 1 | rustbutton.toggle.demo |
| F5EDED | 1 | rustbutton.servertag.premium |
| FFFFFF/62 | 1 | rustbutton.servertag.premium |
| FFFFFF/52 | 1 | rustbutton.servertag.premium |
| F7EBE1/5 | 1 | ui.tweaks.dropdown.item |
| A1D0F3 | 1 | rusttoggle.normal.on |
| 1F6BA0/40 | 1 | rustbutton.servertag |
| BAB1A8/79 | 1 | menuui2_button_warning_grey |
| F2533B/70 | 1 | menuui2_button_warning_red |
| D09B42 | 1 | menuui2_serverbrowser_calltoaction |
| D2A252/67 | 1 | menuui2_serverbrowser_calltoaction |
| 16160D/40 | 1 | menuui2_serverbrowser_calltoaction |
| D09B42/60 | 1 | menuui2_serverbrowser_calltoaction |
| 667D3D/63 | 1 | menuui2_serverbrowser_connecttoserver |
| F3EEEB | 1 | menuui2_settings_optionstyle_slider |
| 823122/33 | 1 | menuui2_settings_optionstyle_slider |
| C9C0B8/15 | 1 | menuui2_settings_optionstyle_slider |
| FFBFB4 | 1 | rustbutton.danger |
| 2D2D2D/45 | 1 | menuui2_notification_seen |
| 6F8C38/78 | 1 | menuui2_notification_seen |
| E4DAD1/90 | 1 | menuui2_notification_seen |
| 2B2924/95 | 1 | menu.normal |
| 2B95DF | 1 | menu.normal |
| FFE8E8/4 | 1 | vendingadminmenu_searchlight |
| F8F1EB | 1 | vendingadminmenu_searchlight |
| D4BEAB/47 | 1 | vendingadminmenu_searchlight |
| FFE8E8/10 | 1 | vendingadminmenu_searchlight |
| FFE8E8/20 | 1 | vendingadminmenu_searchlight |
| FFE8E8/6 | 1 | vendingadminmenu_searchlight |
| 413F3D/24 | 1 | menuui2_store_searchbar |
| 222222/40 | 1 | serveradmin_playerentry |
| 464646/40 | 1 | serveradmin_playerentry |
| 181818/62 | 1 | copypaste_filebutton_line |
| ECE3DB/63 | 1 | menuui2_settings_searchbar_cancelbutton |
| ECE3DB/22 | 1 | menuui2_settings_searchbar_cancelbutton |
| 67784A/90 | 1 | menuui2_button_rustplus_paired |
| 67784A/50 | 1 | menuui2_button_rustplus_paired |
| 67784A | 1 | menuui2_button_rustplus_paired |
| AA4734/20 | 1 | vendingadminmenu_removestyle |
| AA4734/39 | 1 | vendingadminmenu_removestyle |
| AA4734/64 | 1 | vendingadminmenu_removestyle |
| AA4734/8 | 1 | vendingadminmenu_removestyle |
| B44A36/20 | 1 | vendingadminmenu_removestyle |
| B44A36/19 | 1 | vendingadminmenu_removestyle |
| BAE56F/94 | 1 | dropdown.normal |
| 586541 | 1 | dropdown.normal |
| 3C452D | 1 | dropdown.normal |
| BAE56F | 1 | dropdown.normal |
| 6E824A | 1 | dropdown.normal |
| 6E0000/84 | 1 | RawImage |
| F7EBE1/58 | 1 | Text |
| 8E7C5E/85 | 1 | room number label |
| 2B2924/85 | 1 | Panel |
| FFFFFF/18 | 1 | BlueprintIcon |
| 0E0E0E/95 | 1 | room number label |
| 838383/25 | 1 | Grey |
| 370000 | 1 | room number label |
| 2B2924/13 | 1 | FriendsList |
| 1D201F/17 | 1 | Image |
| FFFFFF/4 | 1 | BlueprintIcon |
| 1D201F/59 | 1 | Panel |
| 2B2924/44 | 1 | Placeholder |
| 2B2924/65 | 1 | Placeholder |
| F7EBE1/86 | 1 | Title |
| 1D0E04 | 1 | Image |
| C8BFB7 | 1 | RustInput |
| FFFFE6 | 1 | Panel |
| 000000/95 | 1 | PlayerNameText |
| 1D201F/93 | 1 | Panel |
| 92A76C | 1 | SetButton |
| 242424 | 1 | Label.Normal |
