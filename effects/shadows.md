# Shadows, outlines, gradients and borders

Read on 2026-12-04 from the Rust CLIENT game files (game update of 2026-12-03): `Bundles/shared/assetscenes.bundle` (the screens), `Bundles/ui/store.bundle` and `Bundles/shared/content.bundle`.

"Used" counts UI elements. One screen part repeated many times (a server list row, an inventory slot) counts every time, so a high number means common, not many different designs.

All of them, with up to 3 example places, are in `shadows.json`.

## Shadow (UnityEngine.UI.Shadow)

One copy of the graphic, moved. Negative y is down.

| Used | Colour | Offset x, y | Example |
|---|---|---|---|
| 617 | `000000/74.9` | [8.0, -8.0] | `View/Map-Main/Content/ClanContainer/ClanPosition (1)/NameTag` |
| 87 | `000000/78.04` | [0.0, -1.97] | `_Premium_SkinItem/AnimatedContainer/Container/Body/TagHeader` |
| 42 | `000000/26.27` | [0.0, -2.0] | `m_Plain/AnimatedContainer/Container/Header/OwnedTag/TagOwned` |
| 29 | `000000/20.78` | [0.0, -2.0] | `emode.prefab/WarningDialog/Box/Body/Footer/Button_Understand` |
| 13 | `000000/50` | [1.0, -1.0] | `dartsgame.ui.prefab/GameUI.Hud.Vitals.Main/Thirst/bar/text 1` |
| 12 | `000000/89.41` | [1.0, -1.0] | `rd/ui/dartsgame.ui.prefab/GameUI.Hud.Vitals.Main/Thirst/icon` |
| 10 | `2C2723/67.84` | [1.0, -1.0] | `ameUI.Hud.Crosshair.IOEntity/ParentPanel/Input (3)/RightText` |
| 10 | `2C2723/74.9` | [1.0, -1.0] | `GameUI.Hud.Crosshair.IOEntity/ParentPanel/Input (1)/LeftText` |
| 9 | `000000/73.33` | [1.0, -1.0] | `eathInfoLayout_LifeInfographic/WithWeapon/InfoBox/SpriteIcon` |
| 7 | `2B2B2B` | [0.0, -2.0] | `evelopertools_navigation.prefab/Navigation/Button_CopyPastes` |
| 7 | `000000` | [1.0, -1.0] | `s/ui.dialog.rccomputer.prefab/ActionPrompt/ActionPromptLabel` |
| 4 | `000000/50` | [2.0, -2.0] | `ui/ui.dialog.rentableshop.prefab/Panel/Top/Circle` |
| 2 | `2C2723/13.73` | [1.0, -1.0] | `onRackInfo/WeaponInfo/Scale/Header/TitleAreaDynamic/SkinName` |
| 2 | `000000/94.51` | [1.0, -1.0] | `hair/GameUI.Hud.Crosshair.IOEntity/WireInfo/CreativeModeText` |
| 1 | `000000` | [2.0, -2.0] | `OverlayCanvas/PerfText/Text` |
| 1 | `0F0F0F/50.2` | [0.0, -3.0] | `logs/ui.dialog.videoplayer.prefab/Canvas/Area/Controls/Close` |

## Outline (UnityEngine.UI.Outline)

Four copies around the graphic.

| Used | Colour | Offset x, y | Example |
|---|---|---|---|
| 283 | `000000/50` | [1.0, -1.0] | `Consumable/inner/Panel (1)/HorseDungProductionBoost/Contents` |
| 116 | `000000` | [1.0, -1.0] | `c/easter/ui/gameui.hud.easterhuntnotify.prefab/Warning/Image` |
| 64 | `000000/70.2` | [1.0, -1.0] | `meui.hud.easterscoreboard.prefab/Layout/BunnyEntry/EggAmount` |
| 53 | `000000` | [2.0, 2.0] | `WorldUI/Lower Text` |
| 20 | `000000/50.98` | [1.0, -1.0] | `r/GameUI.Hud.Crosshair.IOEntity/ParentPanel/ActiveUsage/Icon` |
| 13 | `4A5167/44.71` | [-1.0, -1.0] | `efab/friends-list_footer-link-discord/Discord/Discord_Button` |
| 13 | `000000/50` | [2.0, -2.0] | `dingadminmenuold.prefab/Controls/NameControls/StoreNameTitle` |
| 3 | `000000/85.88` | [1.0, -1.0] | `ription/UI.InfoPanel.Armor/inner/Panel (1)/CandyVision/Label` |
| 2 | `000000` | [2.0, -2.0] | `player/player_nametag.prefab/Text` |
| 1 | `FFFFFF/35.29` | [0.003, 0.012] | `UIRoot/WorldUI/UI Box` |

## Soft shadow (UIEffect UIShadow)

Mostly a small 2 px drop under buttons and cards.

| Used | Colour | Offset x, y | Blur | Example |
|---|---|---|---|---|
| 436 | `000000/26.27` | [0.0, -2.0] | 1.0 | `tGroup/Body/Left/Box_Body/Texts/Body/Tags/Dates/Release Date` |
| 286 | `000000/29.8` | [0.0, -2.0] | 1.0 | `umSubscribe/Popup/SubscriptionInfo/Button_CancelSubscription` |
| 200 | `000000/37.65` | [0.0, -2.0] | 1.0 | `/ParentGroup/Body/ImageContainer/TextContainer/Tags/Variants` |
| 197 | `000000/20` | [0.0, -2.0] | 1.0 | `ayerinfopanel.prefab/Body/Body/MutePlayer/Input_MuteDuration` |
| 151 | `000000/50` | [0.0, -2.0] | 1.0 | `EngineUI2_Console_CommandListEntry` |
| 108 | `000000/17.65` | [0.0, -2.6] | 1.0 | `2_loadouts_popup_saveloadout.prefab/Scaled/Body/Button_Close` |
| 100 | `000000/20` | [0.0, -1.99] | 1.0 | `tore_pageoverlay_storageboxes.prefab/ParentGroup/Button_Back` |
| 72 | `000000/18.43` | [0.0, -2.0] | 1.0 | `aderBody/ServerInfo/Tags/MinigameTags/BuildServer/Background` |
| 37 | `000000/21.96` | [0.0, -2.0] | 1.0 | `General_OverlayCarouselButton/MovingParent/ImageParent/Image` |
| 21 | `000000/25.49` | [0.0, -1.62] | 1.0 | `lect.prefab/Body/SplitPanels/LeftPanel/Continents/Antarctica` |
| 20 | `000000/24.71` | [0.0, -2.0] | 1.0 | `Container/Body/Right/Body/Toasts/Toast_Delete/Button_Warning` |
| 17 | `000000/50` | [1.0, -1.0] | 1.0 | `deployable/dartboard/ui/new/leaderboardentry.prefab/Name` |
| 17 | `000000/25` | [0.0, -1.0] | 1.0 | `MenuUI2_Modal_PremiumPerk/Pages/Page` |
| 14 | `000000/46.67` | [0.0, -2.0] | 1.0 | `ertools_navigation.prefab/Navigation/ConsoleGroup/Button_Net` |
| 13 | `000000/0` | [0.0, -1.0] | 1.0 | `efab/friends-list_footer-link-discord/Discord/Discord_Button` |
| 10 | `000000/31.37` | [0.0, -2.0] | 1.0 | `al/menuui2_chatandparty.prefab/Party_Container/Button_Invite` |
| 9 | `000000/50.2` | [0.0, -2.0] | 1.0 | `t.prefab/TableContainer/Top Header/Right/EngineUI2_SearchBar` |
| 6 | `000000/10` | [0.0, -2.0] | 1.0 | `_header.prefab/Options/SettingsGroup/Options_Settings_Button` |
| 5 | `000000/15` | [0.0, -2.0] | 1.0 | `uui2_header.prefab/Options/SettingsGroup/Options_Quit_Button` |
| 5 | `000000/36.08` | [0.0, -2.0] | 1.0 | `eckoutresult.prefab/ParentGroup/SkinInfoTexts/TitleContainer` |
| 4 | `000000/27.84` | [0.0, -2.0] | 1.0 | `pup_Generic/Scaled/Body/Body/Button_Container/Button_Proceed` |
| 4 | `000000/6` | [0.0, -1.0] | 1.0 | `icationsGroup/Options_Notifications_Button/NotificationsIcon` |
| 3 | `000000/50` | [0.0, -1.0] | 1.0 | `ndingadminmenu.prefab/Flex/Left/Middle/ModifySellOrderButton` |
| 3 | `000000/50` | [2.0, -2.0] | 1.0 | `menu2/_pages/home/menuui2_home_advert_twitchcampaign.prefab` |
| 3 | `FFFFFF` | [0.0, -1.0] | 1.0 | `miumtile.prefab/AnimatedContainer/PremiumHeader/Text_Premium` |

## Real soft shadow (TrueShadow)

Used on menu cards, popups and store tiles.

| Used | Colour | Blur px | Spread | Angle | Distance px | Inset | Example |
|---|---|---|---|---|---|---|---|
| 113 | `000000/18.43` | 32.0 | 0.29 | 90.0 | 36.6 | 0 | `ks/_misc/rpg/menuui2_store_pageoverlay_rpg.prefab/SkinViewer` |
| 70 | `000000/36.86` | 8.0 | 0.0 | 90.0 | 0.0 | 0 | `iumSubscribe/Popup/Plans/Plan_Monthly/Button_Subscribe/Price` |
| 40 | `000000/40.39` | 6.43 | 0.0 | 90.0 | 0.0 | 0 | `ures/ui_settings_gesturewheel.prefab/Gesture_1/Normal/Circle` |
| 37 | `000000/60` | 32.0 | 0.0 | 90.0 | 12.0 | 0 | `elopertools/copypastes/engineui2_copypaste_filebutton.prefab` |
| 18 | `FFFFFF` | 5.29 | 0.3 | 90.0 | 1.09 | 0 | `deployable/pooltable/ui/newball.prefab/Inner/Highlight` |
| 18 | `000000/91.37` | 9.06 | 0.28 | 90.0 | 4.81 | 0 | `deployable/pooltable/ui/newball.prefab` |
| 18 | `4D2727/80` | 12.24 | 0.14 | 90.0 | 0.5 | 1 | `deployable/pooltable/ui/newball.prefab/Inner` |
| 18 | `000000/68.24` | 28.2 | 0.0 | 90.0 | 12.0 | 0 | `MenuUI2_Store_CheckoutResult_Button/AnimatedParent/Image` |
| 16 | `000000` | 1.56 | 0.09 | 90.0 | 0.0 | 1 | `deployable/pooltable/ui/newball.prefab/Inner/STRIPES/Bottom` |
| 16 | `000000/9.02` | 12.43 | 0.55 | 90.0 | 0.0 | 0 | `MenuUI2_Store_Premium_SkinItem_Plain/AnimatedContainer` |
| 15 | `CD412B/14.12` | 60.0 | 0.0 | 90.0 | 0.0 | 0 | `/modals/menuui2_component_popup_warning.prefab/WarningDialog` |
| 14 | `000000/15` | 35.0 | 0.0 | 90.0 | 29.0 | 0 | `elopertools/loadouts/engineui2_loadouts_loadoutbutton.prefab` |
| 13 | `FFDA47/60` | 6.7 | 0.0 | 90.0 | 0.0 | 0 | `aledParent/Body/Container/Body/Right/Body/Top/Tags/Tag_Glows` |
| 13 | `000000/15` | 17.0 | 0.0 | 90.0 | 14.0 | 0 | `/GameUI.Hud.Chat/DMPickerList/friends-list_body/context-menu` |
| 12 | `000000/31.76` | 32.0 | 0.0 | 90.0 | 0.0 | 0 | `ner/Container/ImageContainer/ScaledParent/HttpImage/RawImage` |
| 9 | `000000/43.92` | 50.0 | 0.0 | 90.0 | 0.0 | 0 | `i2_steaminventory_modal_bagcrafting.prefab/ScaledParent/Body` |
| 6 | `000000/40` | 32.0 | 0.0 | 90.0 | 12.0 | 0 | `ages/home/social/menuui2_friendlist.prefab/Body/friends-list` |
| 4 | `000000/41.96` | 13.76 | 0.0 | 90.0 | 12.0 | 0 | `u2/_pages/workshop/menuui2_workshop_itembutton.prefab/Shadow` |
| 3 | `000000/27.84` | 5.0 | 0.0 | 90.0 | 4.0 | 0 | `Tooltip_MenuUI2/ScaleRoot/Layout` |
| 3 | `000000/48.24` | 35.6 | 0.32 | 0.0 | 0.0 | 0 | `dmin/ugc/engineui2_serveradmin_ugcfilteringpanel.prefab/Body` |
| 3 | `73736B/14.66` | 8.57 | 0.0 | 90.0 | 0.0 | 1 | `s/adminsellorderholder.prefab/SellOrder/ItemHolder/Spotlight` |
| 3 | `000000/92.16` | 0.39 | 0.0 | 90.0 | 0.84 | 0 | `trap.prefab/PageContainer/InteractionModal/Holder/Right/Exit` |
| 3 | `000000/24.71` | 32.0 | 0.0 | 90.0 | 12.0 | 0 | `/_pages/play/menuui2_play_connectmodal.prefab/Body/Container` |
| 2 | `000000/15.69` | 24.3 | 0.32 | 0.0 | 0.0 | 0 | `erveradmin/engineui2_serveradmin_playerinfopanel.prefab/Body` |
| 2 | `000000/30.59` | 32.0 | 0.15 | 90.0 | 34.0 | 0 | `DraggedGesture/Normal` |

## Gradients (UIEffect UIGradient)

Vertical: colour 1 at the top, colour 2 at the bottom. The gradient is multiplied with the element's own colour.

| Used | Dir | Colour 1 | Colour 2 | Offset | Rotation | Example |
|---|---|---|---|---|---|---|
| 160 | vertical | `413F3D` | `2F2D2B` | 0.609 | 0.0 | `ings/menuui2_settings_tweakkeybind.prefab/TH_CONTROLS/Bind 2` |
| 95 | vertical | `BFC3C0` | `D7BEBA` | -0.366 | 0.0 | `t/Subtext/MenuUI2_Play_Tags/GamemodeTags/Hardcore/Background` |
| 95 | vertical | `BCC3BF` | `B5C3AD` | -0.366 | 0.0 | `ght/TH_Name/ServerInfo/Tags/GamemodeTags/Softcore/Background` |
| 67 | vertical | `413F3D` | `2F2D2B` | 0.5 | 0.0 | `douts_popup_saveloadout.prefab/Scaled/Footer/Buttons/Button2` |
| 19 | vertical | `FFFFFF/7.06` | `FFFFFF/2.75` | 0.0 | 0.0 | `Body/Content/DLCs/Grid/Voice Props/Footer/Button_ViewOnSteam` |
| 18 | vertical | `413F3D` | `352627` | 0.0 | 0.0 | `I2_Store_CheckoutResult_Button/AnimatedParent/Image/HttpIcon` |
| 13 | vertical | `68823A` | `5D7238` | 0.5 | 0.0 | `douts_popup_saveloadout.prefab/Scaled/Footer/Buttons/Button1` |
| 11 | vertical | `000000/0` | `000000/0` | 0.5 | 0.0 | `ts/header/menuui2_header.prefab/Navigation/NavButton_Session` |
| 10 | vertical | `413F3D` | `2F2D2B` | 0.0 | 0.0 | `steam inventory/menuui2_steaminventory_item.prefab/Container` |
| 9 | vertical | `2E2C2A` | `242220` | 0.0 | 0.0 | `MenuUI2_Modal_PremiumSubscribe/Popup/Main` |
| 9 | vertical | `000000/0` | `000000/50.2` | 0.0 | 0.0 | `ab/ScaledParent/Body/Container/Body/Left/SkinViewer/Gradient` |
| 9 | vertical | `3D1F14/0` | `3D1F14/55.29` | 0.0 | 0.0 | `arentGroup/Body/ImageContainer/ImageVideo Container/Gradient` |
| 7 | diagonal | `B9AADC` | `D39EA2` | 0.0 | 0.0 | `i2_footer.prefab/Right/User/PremiumFrame/InnerBand/_UIBorder` |
| 7 | vertical | `636363` | `75786B` | 0.067 | 0.0 | `menu2/_modals/menuui2_modal_premiumfaq.prefab/Body` |
| 7 | diagonal | `8B71C4` | `B55E64` | 0.0 | 0.0 | `ents/menuui2_footer.prefab/Right/User/PremiumFrame/_UIBorder` |
| 6 | vertical | `383634` | `2E2C2A` | 0.0 | 0.0 | `outs/engineui2_loadouts_popup_saveloadout.prefab/Scaled/Body` |
| 6 | vertical | `050504/80` | `27241D/80` | 0.0 | 0.0 | `odals/premium/menuui2_modal_premium.prefab/Background/Accent` |
| 4 | vertical | `1A140B/70.98` | `372914` | 0.0 | 0.0 | `mium_SkinItem_Plain/AnimatedContainer/Container/GlowGradient` |
| 4 | vertical | `2E2C2A` | `463A27` | 0.0 | 0.0 | `MenuUI2_Modal_PremiumSubscribe/Popup/Plans` |
| 4 | vertical | `D09B43/0` | `D09B43/40` | 0.0 | 0.0 | `2/_modals/premium/menuui2_modal_premium.prefab/Body/Owned/Bg` |
| 4 | vertical | `27241D` | `FFD99A` | 0.402 | 0.0 | `ui2_store_checkoutresult_premium.prefab/ParentGroup/Gradient` |
| 4 | vertical | `111111/0` | `CD412B/14.9` | 0.328 | 0.0 | `menu2/_components/sidebarcontainer.prefab/Gradient` |
| 3 | horizontal | `FFFFFF/19.22` | `FFFFFF/1.96` | 0.036 | 0.0 | `tools/map/ui/vendorlist.prefab/Gradient` |
| 3 | vertical | `1D1A15` | `3A1F17` | 0.0 | 0.0 | `e_Weekly_SkinItem_Featured/AnimatedContainer/Container/RedBG` |
| 2 | vertical | `D09B43/6` | `D09B43/20` | 0.0 | 0.0 | `MenuUI2_Store_Premium_PerkTile/AnimatedContainer` |

## Borders (UIBorder)

Lines drawn inside the element's edge.

| Used | Colour | Width top, right, bottom, left | Radius | Example |
|---|---|---|---|---|
| 190 | `D19B43` | [1.0, 1.0, 1.0, 1.0] | [0.0, 0.0, 0.0, 0.0] | `oin_Row/Left/Subtext/MenuUI2_Play_Tags/AccessPass/Background` |
| 95 | `9C7D75` | [1.0, 1.0, 1.0, 1.0] | [0.0, 0.0, 0.0, 0.0] | `t/Subtext/MenuUI2_Play_Tags/GamemodeTags/Hardcore/Background` |
| 95 | `8A9C75` | [1.0, 1.0, 1.0, 1.0] | [0.0, 0.0, 0.0, 0.0] | `ght/TH_Name/ServerInfo/Tags/GamemodeTags/Softcore/Background` |
| 36 | `455155` | [2.0, 2.0, 2.0, 2.0] | [0.0, 0.0, 0.0, 0.0] | `/Body/Left/Body/Viewport/Plots/Plot1 (1)/Right/Data/EstValue` |
| 34 | `2B2B2B` | [2.0, 2.0, 2.0, 2.0] | [0.0, 0.0, 0.0, 0.0] | `s/menuui2_settings_tweakdropdown.prefab/TH_CONTROLS/Dropdown` |
| 14 | `FFFFFF` | [1.0, 1.0, 1.0, 1.0] | [0.0, 0.0, 0.0, 0.0] | `r.prefab/Right/Notification/UI.Chat.Item/Avatar/PremiumFrame` |
| 6 | `262C2D` | [2.0, 2.0, 2.0, 0.0] | [0.0, 0.0, 0.0, 0.0] | `apartmentterminal/ui_apartmentterminal_plot.prefab/Right` |
| 4 | `D09B43` | [0.0, 2.0, 2.0, 2.0] | [0.0, 0.0, 0.0, 0.0] | `MenuUI2_Modal_PremiumSubscribe/Popup/Plans` |
| 4 | `9DCF45/0` | [3.0, 3.0, 3.0, 3.0] | [0.0, 0.0, 0.0, 0.0] | `Item_LaunchReward/AnimatedContainer/Container/SelectedBorder` |
| 4 | `D09B43` | [2.0, 2.0, 2.0, 2.0] | [0.0, 0.0, 0.0, 0.0] | `MenuUI2_Modal_PremiumSubscribe/Popup/Main/Art/Border` |
| 4 | `FFFFFF/28` | [2.0, 2.0, 2.0, 2.0] | [8.0, 8.0, 8.0, 8.0] | `menu2/_modals/premium/menuui2_modal_premium.prefab/Body/Buy` |
| 2 | `FFFFFF/28` | [1.0, 1.0, 1.0, 0.0] | [0.0, 0.0, 0.0, 0.0] | `umSubscribe/Popup/SubscriptionInfo/Button_CancelSubscription` |
| 2 | `4D4F4A` | [2.0, 2.0, 2.0, 2.0] | [7.0, 0.0, 0.0, 7.0] | `prefab/Body/Texts/AccountContainer/Container/Account/Account` |
| 2 | `4D4F4A` | [2.0, 2.0, 2.0, 0.0] | [0.0, 7.0, 7.0, 0.0] | `efab/Body/Texts/AccountContainer/Container/PremiumStatus/Box` |
| 1 | `455154` | [2.0, 0.0, 0.0, 0.0] | [0.0, 0.0, 0.0, 0.0] | `terminal/ui_apartmentterminal.prefab/Body/ApartmentList/Body` |
| 1 | `455154` | [2.0, 2.0, 2.0, 2.0] | [0.0, 0.0, 0.0, 0.0] | `i_apartmentterminal.prefab/Body/ApartmentList/Body/Left/Body` |
| 1 | `455154` | [6.0, 6.0, 6.0, 6.0] | [0.0, 0.0, 0.0, 0.0] | `apartmentterminal/ui_apartmentterminal.prefab/Body` |
| 1 | `455154` | [0.0, 0.0, 2.0, 0.0] | [0.0, 0.0, 0.0, 0.0] | `rminal/ui_apartmentterminal.prefab/Body/ApartmentList/Header` |
| 1 | `455154` | [0.0, 0.0, 0.0, 6.0] | [0.0, 0.0, 0.0, 0.0] | `al/ui_apartmentterminal.prefab/Body/ApartmentList/Body/Right` |

## Item slot border (SquareBorder)



| Used | Colour | Size px | Example |
|---|---|---|---|
| 375 | `BBB0A7` | 2.0 | `mal-storage.prefab/StorageGrid/UI.Item.Icon (5)/squareBorder` |
| 4 | `BAB0A6/20` | 1.0 | `Contents/Input/LootGrid_Input/Item.Icon_Furnace/squareBorder` |
| 3 | `DDD8D3/11.37` | 2.0 | `Item.Icon_Furnace/squareBorder` |
| 1 | `AC5745/60` | 1.5 | `tpanel.biofuel.prefab/Biofuel/Contents/StirStatus/Bar/Border` |

## Rounded corners (UIRoundedCorners)

Most Rust panels have square corners; these few are in the newer menus.

| Used | Radius tl, tr, br, bl | Example |
|---|---|---|
| 4 | [5.0, 5.0, 5.0, 5.0] | `ts/AccountContainer/Container/Account/Account/ProfilePicture` |
| 4 | [8.0, 8.0, 8.0, 8.0] | `menu2/_modals/premium/menuui2_modal_premium.prefab/Body/Buy` |
| 2 | [4.0, 4.0, 4.0, 4.0] | `remium/menuui2_modal_premium.prefab/Body/Owned/Info/NextDrop` |
| 2 | [7.0, 0.0, 0.0, 7.0] | `prefab/Body/Texts/AccountContainer/Container/Account/Account` |
| 2 | [0.0, 7.0, 7.0, 0.0] | `efab/Body/Texts/AccountContainer/Container/PremiumStatus/Box` |

## Blur behind

Modal dialogs blur the game behind them (see README.md, Blur materials).

| Used | Part | Amount | Example |
|---|---|---|---|
| 103 | UIBlurCanvasesBehind | None | `UI.Dialog.AssignToFriend/DialogBackground/Panel` |
| 39 | UIBackgroundBlur | 1.0 | `UI.Dialog.AssignToFriend` |

## Group fade (CanvasGroup)

Alpha 0 groups are shown later by code.

| Used | Alpha | Clickable | Example |
|---|---|---|---|
| 3088 | 1.0 | True | `Item.Icon_Furnace` |
| 2041 | 1.0 | False | `Tooltip` |
| 1831 | 0.0 | False | `Item.Icon_Furnace/occupiedContents` |
| 48 | 0.0 | True | `ypastes/engineui2_copypaste_headerbutton.prefab/Icons/UpIcon` |
| 18 | 0.1 | True | `item.prefab/ScaledParent/Body/Container/Gallery/Arrows/Right` |
| 16 | 0.8 | False | `ntory Menu/Container/Center Top/SelectedItem/Protection/fire` |
| 15 | 0.4 | True | `et/Crafting Menu/Panel/Left/Blueprints/Categories/Electrical` |
| 8 | 1.0 | False | `lootpanels/livestockanimal.status.prefab/Header/NameInput` |
| 7 | 0.8 | True | `ntory Menu/Container/Loadout/Panel/Contents/Protections/cold` |
| 6 | 0.7 | False | `gine2/demo/engineui.demoplayback.recordshot.prefab/Recording` |
| 6 | 1.0 | True | `voiceaudio/boombox/ui.dialog.radio.prefab/Panel/Mid/Left` |
| 5 | 0.5 | True | `ctercreator_character_slot_holder.prefab/Slot1/PortraitHover` |
| 5 | 0.45 | False | `attackhelicopter/ui.attackhelimonitor.prefab/ZoomArrowShadow` |
| 5 | 0.6 | False | `er/ui.dialog.attackheli.prefab/UIMargin/CrosshairOuterShadow` |
| 3 | 0.9 | False | `dialogs/ui.dialog.rccomputer.prefab/GameUI.ProgressBar/Bar` |
