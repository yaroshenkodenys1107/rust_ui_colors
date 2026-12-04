# Text

Read on 2026-12-04 from the Rust CLIENT game files (game update of 2026-12-03): `Bundles/shared/assetscenes.bundle` (the screens), `Bundles/ui/store.bundle` and `Bundles/shared/content.bundle`.

"Used" counts UI elements. One screen part repeated many times (a server list row, an inventory slot) counts every time, so a high number means common, not many different designs.

## Fonts

Rust's own UI text is TextMeshPro. Roboto Condensed Bold is the face of almost everything. The icon fonts draw small icons as letters.

| Font | Used |
|---|---|
| robotocondensed-bold | 13389 |
| materialdesignicons-webfont | 3451 |
| rusticon | 2509 |
| robotocondensed-regular | 481 |
| robotomono | 301 |
| roboto-regular | 268 |
| pressstart2p-regular | 189 |
| bootstrap robotocondensed-regular | 117 |
| robotomono-bold | 113 |
| notosanscjksc-bold latin | 100 |
| vcr_osd_mono | 81 |
| bootstrap robotocondensed-bold | 54 |
| permanentmarker | 48 |
| super chiby | 32 |
| adrip1 | 24 |
| rusticon - dynamic | 22 |
| materialdesignicons-webfont sdf - dynamic | 18 |
| lcd | 7 |
| robotomono-regular sdf noztest | 7 |
| droidsansmono | 5 |
| bootstrap roboto-regular | 3 |
| poxel | 2 |

`rusticon` is Font Awesome 5 Pro (Solid), `materialdesignicons-webfont` is Material Design Icons. Plugins cannot load these fonts. CUI offers `robotocondensed-bold.ttf`, `robotocondensed-regular.ttf`, `droidsansmono.ttf`, `permanentmarker.ttf` and `nonexistant.ttf` (no text).

## Text sizes

| Size | Used |
|---|---|
| 12.0 | 3731 |
| 14.0 | 2865 |
| 11.0 | 1663 |
| 18.0 | 1480 |
| 16.0 | 1453 |
| 15.0 | 927 |
| 10.0 | 768 |
| 13.0 | 428 |
| 20.0 | 302 |
| 9.6 | 280 |
| 22.0 | 158 |
| 24.0 | 144 |
| 32.0 | 131 |
| 60.0 | 101 |
| 19.0 | 85 |
| 30.0 | 73 |
| 17.0 | 62 |
| 6.8 | 39 |
| 8.0 | 37 |
| 9.0 | 34 |

## Text styles, most used first

Style: TextMeshPro flags, `UPPER CASE` means the game shows the text in capitals whatever is typed. Spacing is character spacing (1/100 em). Auto means the size shrinks between the two numbers.

| Used | Font | Size | Colour | Style | Align | Spacing | Auto | Example |
|---|---|---|---|---|---|---|---|---|
| 2090 | robotocondensed-bold | 12.0 | `918A84` | UPPER CASE | left | 0.0 |  | `_Name/ServerInfo/Tags/RegionTags/EastAsia/Label  "East Asia"` |
| 417 | robotocondensed-bold | 14.0 | `C9C0B8` | UPPER CASE | left | 0.0 |  | `/Left/Box_Body/Texts/Body/Tags/Type/Text_Type  "Hazmat Suit"` |
| 304 | robotocondensed-bold | 16.0 | `ECE3DB` | UPPER CASE | left | 0.0 |  | `t_Button/AnimatedParent/TextContainer/Text_ItemName  "Nomad"` |
| 297 | robotocondensed-bold | 11.0 | `F8D4CE` | UPPER CASE | left | 0.0 |  | `ineUI.DemoPlayback.Folder/ShotList/ShotEntry (2)/Delete/Text` |
| 287 | robotocondensed-bold | 18.0 | `C9C0B8` | UPPER CASE | left | 2.0 | [16.0, 18.0] | `i2_settings_tweakkeybind.prefab/TH_Name/Text_Name  "Forward"` |
| 271 | robotocondensed-bold | 9.6 | `1A1716` | normal | center | 0.0 | [8.0, 13.0] | `MonumentSignText/WorldUI/Label.Small  "Monument Name Here"` |
| 264 | robotocondensed-bold | 14.0 | `F7EBE1/57.65` | normal | left | 0.0 |  | `reen.Respawn.Sleepingbag.Cluster (2)/TimeLocked/Text  "333s"` |
| 213 | robotocondensed-bold | 14.0 | `BAB1A8` | UPPER CASE | left | 2.0 |  | `ainer/TextContainer/Tags/Variants/Text_Title  "{0} variants"` |
| 204 | robotocondensed-bold | 18.0 | `ECE3DB` | UPPER CASE | left | 0.0 |  | `MenuUI2_Settings_TweakColorPicker_Item/Text_Item  "Teal"` |
| 190 | robotocondensed-bold | 12.0 | `FFF7D0` | UPPER CASE | left | 2.0 |  | `y/HeaderBody/ServerInfo/Tags/AccessPass/Label  "Access Pass"` |
| 169 | robotocondensed-bold | 10.0 | `C9C0B8` | UPPER CASE | left | 4.0 |  | `hat/ChatPopup/ToggleGlobalMute/TextMuteGlobal  "Mute Global"` |
| 164 | robotocondensed-bold | 14.0 | `C9C0B8/15.69` | normal | left | 2.0 |  | `y.prefab/Holder/Right/TH_Players/Text_PlayerMaxCount  "1000"` |
| 158 | robotocondensed-bold | 18.0 | `E4DAD1` | UPPER CASE | center | 0.0 | [6.0, 18.0] | `kkeybind.prefab/TH_CONTROLS/Bind 1/Container/Text_Bind1  "E"` |
| 148 | robotocondensed-bold | 16.0 | `F7EBE1/57.65` | UPPER CASE | left | 0.0 |  | `SteamUserButton/Text  "Player Name"` |
| 148 | robotocondensed-bold | 11.0 | `B5DD6F` | UPPER CASE | left | 0.0 |  | `serButton (1)/Extra/RustButton.Normal/Text  "My Sexy Button"` |
| 148 | robotocondensed-bold | 10.0 | `F7EBE1/18.04` | UPPER CASE | left | 0.0 |  | `ndsList/Friends/SteamUserButton/Extra  "1716251456546675464"` |
| 144 | robotocondensed-bold | 11.0 | `C9C0B8` | UPPER CASE | left | 0.0 |  | `otList/ShotEntry (1)/DeleteRoot/RustButton.Normal/Text  "NO"` |
| 144 | robotocondensed-bold | 11.0 | `BBD988` | UPPER CASE | left | 0.0 |  | `fab/Root/ShotList/NewFolderRoot/NewFolder/Text  "New folder"` |
| 140 | robotocondensed-bold | 11.0 | `BBD988/0` | UPPER CASE | left | 0.0 |  | `ints/UI.Map.InterestPoint/EditPopup/Header/DeleteButton/Text` |
| 132 | robotocondensed-bold | 14.0 | `F7EBE1` | normal | left | 0.0 |  | `.prefab/EditPopup/BottomLayout/LabelRow/Label.Normal  "NAME"` |
| 124 | robotocondensed-bold | 16.0 | `E4DAD1` | UPPER CASE | left | 0.0 |  | `ody/Body/Buttons/Button_Teleport/TextParent/Text  "Teleport"` |
| 117 | robotocondensed-bold | 10.0 | `BAB1A8` | UPPER CASE | left | 3.0 |  | `dy/context-menu/invite-to-party/body/Text  "Invite To Party"` |
| 116 | robotocondensed-bold | 15.0 | `F7EBE1` | UPPER CASE | left | 0.0 |  | `athscreen.Respawn.Sleepingbag.Cluster (2)/BagName  "BAGname"` |
| 113 | robotocondensed-bold | 14.0 | `9DCF45` | UPPER CASE | left | 0.0 |  | `ainer/Container/Header/OwnedTag/TagOwned/Text_Owned  "Owned"` |
| 106 | robotocondensed-bold | 16.0 | `C9C0B8` | UPPER CASE | left | 0.0 |  | `ody/Left/Box_Body/Button_AddToCart/Price/Text_Price  "£1.99"` |
| 105 | robotocondensed-bold | 12.0 | `C9C0B8` | UPPER CASE | left | 2.0 |  | `.prefab/Filters/UseCache_TabButton/Stats (1)/Text_value  "-"` |
| 105 | robotocondensed-bold | 24.0 | `E4DAD1` | UPPER CASE | left | 0.0 |  | `itleContainer/Text_Title  "Shipping Container Building Skin"` |
| 100 | robotocondensed-bold | 60.0 | `E4DAD1` | UPPER CASE | left | 0.0 |  | `p/Body/Left/Box_Body/Texts/Text_Title  "Retro Tool Cupboard"` |
| 99 | robotocondensed-bold | 11.0 | `B5DD6F` | normal | left | 0.0 |  | `hotEntry (1)/RenameRoot/RustInput.Normal/Text Area/Text  "​"` |
| 95 | robotocondensed-bold | 16.0 | `BAB1A8` | UPPER CASE | left | 0.0 |  | `eloadout.prefab/Scaled/Footer/Buttons/Button2/Text  "Cancel"` |
| 95 | robotocondensed-bold | 12.0 | `CD412B` | UPPER CASE | left | 0.0 |  | `Name/ServerInfo/Tags/GamemodeTags/Hardcore/Label  "Hardcore"` |
| 95 | robotocondensed-bold | 12.0 | `5D7239` | UPPER CASE | left | 0.0 |  | `xt/MenuUI2_Play_Tags/GamemodeTags/Softcore/Label  "Softcore"` |
| 95 | robotocondensed-bold | 12.0 | `918A84` | UPPER CASE | center | 0.0 |  | `/MenuUI2_Play_Tags/WipeScheduleTags/Monthly/Label  "Monthly"` |
| 92 | robotocondensed-bold | 12.0 | `9DCF45` | UPPER CASE | left | 2.0 |  | `ome_QuickJoin_Row (2)/Left/Subtext/Friend/Text_Date  "lewis"` |
| 89 | robotocondensed-bold | 12.0 | `C9C0B8/46.67` | UPPER CASE | left | 2.0 |  | `Home_QuickJoin_Row/Left/Subtext/Date/Text_Date  "2 days ago"` |
| 87 | robotocondensed-bold | 12.0 | `BAB1A8` | UPPER CASE | left | 0.0 |  | `fab/Instructions/Base/ControlsEntry (4)/Instruction  "THROW"` |
| 86 | robotocondensed-bold | 15.0 | `F7EBE1` | normal | left | 0.0 |  | `dShot/RecordingInProgress/RecordingTime/Time  "ELAPSED TIME"` |
| 85 | notosanscjksc-bold latin | 22.0 | `0E0E0E/94.51` | UPPER CASE | center | -8.0 |  | `room number label  "201"` |
| 84 | robotocondensed-bold | 14.0 | `000000` | UPPER CASE | left | 0.0 |  | `rice/AnimatedContainer/Container/Body/TagNew/Text_New  "New"` |
| 84 | robotocondensed-bold | 14.0 | `C9C0B8/46.67` | normal | left | 2.0 |  | `lder/Right/TH_Name/ServerInfo/Text_MapType  "Procedural Map"` |
| 82 | robotocondensed-bold | 11.0 | `9DCF45` | UPPER CASE | center | 0.0 |  | `prefab/Holder/Right/TH_Mode/Tag_Survival/Text_Tag  "vanilla"` |
| 82 | robotocondensed-bold | 12.0 | `4F93C5` | UPPER CASE | center | 0.0 |  | `ry.prefab/Holder/Right/TH_Players/Tag_Queue/Text_Tag  "1000"` |
| 82 | robotocondensed-bold | 14.0 | `C9C0B8` | normal | left | 2.0 |  | `entry.prefab/Holder/Right/TH_Players/Text_PlayerCount  "909"` |
| 82 | robotocondensed-bold | 19.0 | `EDE4DD` | normal | left | 2.0 |  | `_Name/Text_value  "RustReborn.gg EU - Bedwars | AimTrain | "` |
| 81 | robotocondensed-bold | 18.0 | `C9C0B8/46.67` | UPPER CASE | left | 0.0 |  | `_settings_tweaktoggle.prefab/TH_CONTROLS/OFF/Text_OFF  "OFF"` |
| 79 | robotocondensed-bold | 18.0 | `E4DAD1/50.2` | UPPER CASE | center | 0.0 | [6.0, 18.0] | `eakkeybind.prefab/Button_Reset/Container/Text_Reset  "Reset"` |
| 78 | bootstrap robotocondensed-regular | 14.0 | `C9C0B8/19.61` | normal | left | 0.0 | [12.0, 14.0] | `ds_Content/Friends_InGame/Players/Section_Header/amount  "2"` |
| 74 | robotocondensed-bold | 11.0 | `E4DAD1` | normal | left | 0.0 | [6.0, 11.0] | `lRow/RustInput.Normal/Text Area/Placeholder  "Enter Text..."` |
| 70 | roboto-regular | 18.0 | `C9C0B8/46.67` | normal | left | 0.0 |  | `Text_Description  "A smooth building material made of earth"` |
| 68 | robotocondensed-bold | 18.0 | `C9C0B8` | UPPER CASE | left | 0.0 |  | `slider.prefab/TH_CONTROLS/RustInput/Text Area/Text  "25.00​"` |
| 66 | robotocondensed-bold | 12.0 | `85B631` | UPPER CASE | left | 0.0 |  | `structions/Base/ControlsEntry/KeyHolder/Label.Small  "Space"` |
| 62 | robotocondensed-bold | 32.0 | `ECE3DB` | UPPER CASE | left | 0.0 |  | `itle_Cart/Container/Left/Text_Title  "Industrial Decor Pack"` |
| 62 | robotocondensed-bold | 10.0 | `B5DD6F` | normal | left | 0.0 |  | `StateFinishedEvent/Event/FloatValueInput/Text Area/Text  "​"` |
| 62 | robotocondensed-bold | 10.0 | `B5DD6F/34.9` | normal | left | 0.0 | [6.0, 18.0] | `vent/Event/FloatValueInput/Text Area/Placeholder  "Duration"` |
| 61 | robotocondensed-bold | 18.0 | `ECE3DB` | UPPER CASE | center | 0.0 |  | `ui2_settings_tweaktoggle.prefab/TH_CONTROLS/ON/Text_ON  "on"` |
| 60 | robotocondensed-bold | 14.0 | `FFFFFF/58.82` | UPPER CASE | left | 5.0 |  | `klist/Column Container (1)/Tracklist_Row (3)/Name  "Thunder"` |
| 60 | robotocondensed-bold | 14.0 | `F1583D` | UPPER CASE | left | 0.0 |  | `racklist/Column Container/Tracklist_Row_Alt (4)/Number  "10"` |
| 60 | robotocondensed-bold | 14.0 | `C9C0B8/58.82` | UPPER CASE | left | 0.0 |  | `cklist/Column Container/Tracklist_Row_Alt (3)/Length  "3:07"` |
| 56 | robotocondensed-bold | 14.0 | `BAB1A8` | UPPER CASE | left | 0.0 |  | `/Navigation/ConsoleGroup/Button_Info/TextParent/Text  "Info"` |
| 54 | robotocondensed-bold | 15.0 | `C9C0B8` | UPPER CASE | left | 6.0 |  | `Right/Body/Top/BreaksDown/Items/Row_Metal/Text_Type  "Metal"` |
| 54 | robotocondensed-bold | 11.0 | `BAE56F/94.12` | UPPER CASE | left | 0.0 |  | `ReloadingEvent/Event/MemoryInputSlotDropDown /Text  "Ent 0"` |
| 49 | robotocondensed-bold | 12.0 | `F7EBE1/80` | normal | left | 0.0 |  | `verbrowser_tagslist.prefab/TagGroup/Vanilla/Label  "Vanilla"` |
| 46 | robotocondensed-bold | 12.0 | `BBB0A7` | UPPER CASE | left | 0.0 |  | `ven.prefab/Contents/FurnaceRow_Output/Label.Normal  "output"` |
| 46 | robotocondensed-bold | 20.0 | `F7EBE1/87.06` | normal | left | 0.0 | [12.0, 20.0] | `leepingbag.prefab/ConfirmDelete/Label.Small  "Are you sure?"` |
| 46 | robotocondensed-regular | 16.0 | `ECE3DB/58.82` | UPPER CASE | left | 2.0 |  | `dy/Text_Subtitle  "Skins and bundles available all year rou"` |
| 45 | robotocondensed-bold | 15.0 | `F7EBE1` | normal | left | 0.0 | [10.0, 15.0] | `amInterestPoint/EditPopup/Header/Label.Normal  "EDIT MARKER"` |
| 42 | robotocondensed-bold | 11.0 | `787160` | UPPER CASE | left | 0.0 |  | `tionMemorySetEvent/Event/InvertToggle/Text  "My Sexy Button"` |
| 41 | robotocondensed-bold | 12.0 | `E4DAD1` | UPPER CASE | left | 0.0 |  | `ttings_GestureDraggable (10)/Button_Store/Text_Cart  "Store"` |
| 41 | robotocondensed-bold | 15.0 | `BAB1A8` | UPPER CASE | left | 0.0 |  | `pture.prefab/Right/Container/BrushType/Header/Label  "Brush"` |
| 40 | robotomono | 12.0 | `BAB1A8/71.76` | UPPER CASE | left | 0.0 |  | `tton.prefab/Header/Left/Details/Date/Text_Date  "23/04/2025"` |
| 40 | robotocondensed-bold | 15.0 | `BAB1A8` | UPPER CASE | left | 0.0 |  | `eRoot/OpenRoot/TopContent/SleepingBagHeader  "SLEEPING BAGS"` |
| 39 | robotocondensed-bold | 11.0 | `F7EBE1/22.35` | normal | left | 0.0 |  | `misc/marketplace/ui.dialog.search.itementry.prefab` |
| 39 | robotocondensed-bold | 32.0 | `E4DAD1` | UPPER CASE | left | 0.0 |  | `veloadout.prefab/Scaled/Body/Texts/Text_Title  "New Loadout"` |
| 39 | robotocondensed-bold | 14.0 | `F1E6DB` | UPPER CASE | left | 0.0 |  | `/Container/Header/Cart/CartButton/Price/Text_Price  "£10.99"` |
| 39 | robotocondensed-bold | 14.0 | `C9C0B8/46.67` | UPPER CASE | left | 2.0 | [12.0, 14.0] | `iends_Content/Friends_Offline/Section_Header/name  "Offline"` |
| 39 | robotocondensed-bold | 6.8 | `B5DD6F/34.9` | normal | left | 0.0 | [6.0, 18.0] | `veyorFilter.ItemIcon (6)/MaxInput/Text Area/Placeholder  "-"` |
| 37 | robotocondensed-bold | 18.0 | `ECE3DB` | UPPER CASE | left | 0.0 | [12.0, 18.0] | `MenuUI2_DropdownOption/Text_Item  "Teal"` |
| 36 | robotocondensed-bold | 14.0 | `BAB1A8` | UPPER CASE | left | 0.0 |  | `estockanimal.status.prefab/Facts/Pregnancy/Label  "Pregnant"` |
| 36 | robotocondensed-bold | 20.0 | `F7EBE1/80.78` | normal | left | 0.0 | [10.0, 20.0] | `stPoints/UI.Map.InterestPoint/LabelBackground/Label  "label"` |
| 36 | robotocondensed-regular | 16.0 | `FFFFFF` | normal | left | 0.0 |  | `agClusters/UI.Map.SleepingBagCluster (1)/Icon/CountText  "5"` |
| 36 | robotocondensed-bold | 11.0 | `FFFFFF` | normal | left | 0.0 |  | `t/ModifyRoot/RenameRoot/RustInput.Normal/Text Area/Text  "​"` |
| 36 | robotocondensed-bold | 20.0 | `F7EBE1/86.27` | UPPER CASE | left | 0.0 |  | `misc/note/notepanel.prefab/Title  "Note"` |
| 36 | robotocondensed-bold | 11.0 | `F7EBE1/22.35` | normal | left | 0.0 | [5.0, 11.0] | `/UI.Dialog.ConveyorFilter.ItemIcon (4)/BufferInput  "Buffer"` |
| 36 | robotocondensed-bold | 13.0 | `FFFFFF` | normal | left | 0.0 |  | `graphic.linestatgeneric.prefab/StatName  "Time in Monuments"` |
| 34 | robotocondensed-bold | 14.0 | `1D1D1D` | UPPER CASE | left | 0.0 |  | `iner/Header/HeaderText/Text_NewItemsAdded  "New items added"` |
| 33 | robotomono-bold | 13.0 | `BAB1A8` | normal | left | 0.0 |  | `/Body/Buttons/Vending Machines/Text_Name  "Vending Machines"` |
| 31 | robotocondensed-bold | 20.0 | `ECE3DB` | UPPER CASE | left | 0.0 | [16.0, 20.0] | `tainer/Container/Body/Texts/Text_Title  "Shipping container"` |
| 31 | robotocondensed-bold | 15.0 | `F7EBE1` | UPPER CASE | left | 0.0 |  | `State/Header/TextStateName  "idle"` |
| 30 | roboto-regular | 13.0 | `C9C0B8` | UPPER CASE | left | 8.0 | [12.0, 13.0] | `ontainer/Container/Body/Texts/Text_Subtitle  "Building skin"` |
| 30 | robotocondensed-bold | 16.0 | `BAB1A8/52.55` | UPPER CASE | left | 0.0 |  | `ings_GestureDraggable (14)/Body/Text_GestureName  "Friendly"` |
| 30 | robotocondensed-bold | 15.0 | `00FFFF/94.12` | normal | left | 0.0 | [10.0, 15.0] | `y/Bottom/Chat/GameUI.Hud.Chat/Input Bar/DM Target/Colon  ":"` |
| 30 | robotocondensed-regular | 10.0 | `FFFFFF` | normal | center | 0.0 |  | `UI.Crafting/Controller hints/Hints/Confirm/Action  "Confirm"` |
| 30 | robotocondensed-regular | 12.0 | `EEB436` | normal | left | 0.0 |  | `/Panel/UI.InfoPanel.Constructable.Ingredient/Amount  "1,000"` |
| 29 | robotocondensed-bold | 15.0 | `F7EBE1` | UPPER CASE | center | 0.0 |  | `moPlayback/DemoDubbing/RotationYPan/RecordLabel  "Recording"` |
| 29 | robotomono | 10.0 | `E4DAD1` | normal | left | 0.0 |  | `lder/AutoCompleteButton (5)/BaseHolder/Text  "auto.complete"` |
| 29 | robotomono | 13.0 | `E4DAD1/29.8` | normal | left | 0.0 |  | `ody/User Data/OwnerSteamID/Left/Text_Title  "Owner Steam ID"` |
| 29 | robotomono | 10.0 | `5BB4B3` | UPPER CASE | left | 6.0 |  | `older/AutoCompleteButton (7)/BaseHolder/RealmTag  "[CLIENT]"` |
| 29 | roboto-regular | 16.0 | `BAB1A8` | normal | left | 0.0 |  | `iner/Text_Answer  "Open Manage subscription in the Premium "` |
| 27 | robotocondensed-bold | 14.0 | `9DCF45` | UPPER CASE | center | 0.0 |  | `m.prefab/Body/Texts/Tags/Tag_Tradeable/Text_Tag  "Tradeable"` |
| 27 | robotocondensed-bold | 10.0 | `F7EBE1/22.35` | normal | left | 0.0 |  | `AggressionTimerEvent/Event/EventName  "Event Name"` |
| 26 | robotocondensed-bold | 14.0 | `4C4C4C` | UPPER CASE | left | 0.0 | [8.0, 14.0] | `astMessage/Text_Toast  "Break down this item into materials"` |
| 26 | robotocondensed-bold | 14.0 | `458ACF` | UPPER CASE | left | 2.0 | [12.0, 14.0] | `s_Content/Friends_Party/Players/Section_Header/name  "Party"` |
| 25 | robotocondensed-bold | 18.0 | `BAB1A8` | UPPER CASE | left | 0.0 |  | `.RecordShot/PreRecord/Top/DemoRecorderLabel  "shot recorder"` |
| 25 | robotomono-bold | 15.0 | `BAB1A8` | UPPER CASE | left | 0.0 |  | `ation/Navigation/Button_Vehicles/TextParent/Text  "Vehicles"` |
| 25 | robotocondensed-bold | 16.0 | `DFD9D4` | small caps | left | 0.0 |  | `table/ui/availableinputui.prefab/Description  "Abandon game"` |
| 25 | robotocondensed-bold | 20.0 | `DFD9D4` | normal | center | 0.0 |  | `iner/Frames/Body/Options/Frame 3/Background/Label.Large  "3"` |
| 25 | robotocondensed-bold | 16.0 | `A1CD44` | UPPER CASE | left | 0.0 |  | `Header/Cart/SteamButton/Price/Discount/Text_Discount  "-50%"` |
| 24 | robotocondensed-bold | 14.0 | `F7EBE1/22.35` | UPPER CASE | left | 0.0 |  | `.prefab/Controls/Panel/On/Switch Off/Label.Small  "Turn Off"` |
| 23 | robotocondensed-bold | 16.0 | `DFD9D4` | small caps | right | 0.0 | [10.0, 16.0] | `ployable/card table/ui/availableinputui.prefab/Extra  "9999"` |
| 23 | robotocondensed-bold | 16.0 | `E4DAD1` | UPPER CASE | left | 0.0 | [10.0, 16.0] | `yerwidget.prefab/Background/InfoText/ScrapTotal  "{0} Scrap"` |
| 23 | robotocondensed-bold | 12.0 | `DFD9D4` | UPPER CASE | center | 0.0 |  | `able/ui/availableinputui.prefab/LeftPadding/Key/Key  "Space"` |
| 22 | robotocondensed-bold | 18.0 | `F7EBE1` | normal | left | 0.0 |  | `leepingBag.Rename/Panel/Panel/InputField/Text Area/Text  "​"` |
| 22 | pressstart2p-regular | 30.0 | `371209` | UPPER CASE | left | 0.0 |  | `inui.prefab/Display/Inner/MainWindow/User/Title/Text  "User"` |
| 22 | pressstart2p-regular | 80.0 | `4DD82D` | normal | left | 0.0 |  | `ealer.prefab/OuterBacking/InnerBacking/FaceUp/SuitText  "10"` |
| 21 | robotocondensed-bold | 18.0 | `F7EBE1` | normal | center | 0.0 |  | `bag.rename.prefab/Panel/Panel/InputField/Text Area/Text  "​"` |
| 21 | robotocondensed-bold | 18.0 | `BAB1A8` | UPPER CASE | left | 0.0 |  | `ontainer/Body/Right/Body/Top/Text_ItemType  "Large Backpack"` |
| 21 | robotocondensed-bold | 12.0 | `A8A097` | UPPER CASE | left | 0.47 |  | `der/ServerTags/InfoBox/Region/TitleContainer/Title  "Region"` |
| 21 | robotocondensed-bold | 16.0 | `ECE3DB` | UPPER CASE | center | 0.0 |  | `upported/Message  "This server has disabled the companion a"` |
| 21 | robotocondensed-bold | 16.0 | `D9D7D6` | UPPER CASE | left | 0.0 |  | `dy/ViewOnSteam/Button_ViewOnSteam/Text_Steam  "Buy on Steam"` |
| 20 | robotocondensed-bold | 14.0 | `B5DD6F/34.9` | normal | left | 0.0 | [6.0, 18.0] | `tEntry (1)/RenameRoot/RustInput.Normal/Text Area/Placeholder` |

All 1167 styles are in `text.json`.

## Text effects (TextMeshPro materials)

Outlines and shadows on text are set in the font material, not on the element. Offsets and widths are in the font's distance-field units (0 to 1), not pixels.

| Material | Used | Effect |
|---|---|---|
| RobotoCondensed-Bold SDF - Menu Drop Shadow | 1186 | shadow values set but switch off in the file: shadow (underlay) 000000/16 offset 0.0,-0.342 dilate 0.0 softness 0.0 |
| NotoSansCJKsc-Bold SDF ApartmentMediums | 85 | outline 0.109 000000; shadow (underlay) 030303 offset 0.225,-0.05 dilate 0.85 softness 0.15; bevel; face dilate -0.3; face 8B6F6F |
| VCR_OSD_MONO SDF | 81 | shadow values set but switch off in the file: shadow (underlay) 000000 offset 1.0,-1.0 dilate 1.0 softness 0.0 |
| Roboto-Regular DropShadow SDF | 50 | shadow (underlay) 000000/16 offset 0.0,-0.342 dilate 0.0 softness 0.0 |
| Super Chiby SDF - Lit DepthOffset | 32 | bevel |
| PermanentMarker SDF Material - Lit | 26 | bevel |
| adrip1 SDF Apartments Slummy | 23 | bevel; face 7F7F7F |
| RobotoCondensed-Bold SDF - IOEntity Info | 16 | shadow (underlay) 050404/75 offset 0.2,-0.2 dilate 0.0 softness 0.0 |
| RobotoCondensed-Bold SDF - Lit | 15 | face 3A3A3A |
| RobotoCondensed-Bold SDF - Team List | 12 | outline 0.12 000000; face dilate 0.1 |
| RobotoCondensed-Bold SDF - Underline | 11 | shadow (underlay) 000000 offset 0.139,-0.182 dilate 0.095 softness 0.0 |
| RobotoCondensed-Bold SDF - Outline Bold | 9 | outline 0.07 000000; shadow values set but switch off in the file: shadow (underlay) 000000/64 offset 0.067,-0.145 dilate 0.069 softness 0.247; face dilate 0.075 |
| NotoSansCJKsc-Bold SDF ApartmentMailboxes | 8 | outline 0.109 000000; shadow (underlay) 030101 offset 0.225,-0.05 dilate 0.85 softness 0.15; bevel; face dilate -0.3; face 8B7777 |
| NotoSansCJKsc-Bold SDF ApartmentPenthouses | 7 | outline 0.109 000000; shadow (underlay) 030101 offset 0.225,-0.05 dilate 0.85 softness 0.15; bevel; face dilate -0.3; face 8B7777 |
| RobotoCondensed-Bold SDF - PlayerName | 6 | shadow (underlay) 000000 offset 0.0,0.0 dilate 0.25 softness 0.0 |
| RobotoCondensed-Bold SDF - Chat | 4 | shadow (underlay) 000000 offset 0.1,-0.1 dilate 0.25 softness 0.0 |
| RobotoCondensed-Bold SDF - Outline 2 | 3 | shadow (underlay) 000000 offset 0.0,0.0 dilate 0.38 softness 0.0 |
| RobotoCondensed-Bold SDF - DeepSea | 2 | shadow (underlay) 000000/74 offset 0.0,-0.3 dilate 0.0 softness 0.0 |
| RobotoMono-Regular SDF NoSoftness | 2 | shadow values set but switch off in the file: shadow (underlay) 000000/74 offset 0.0,-0.731 dilate 0.0 softness 0.0 |
| LCD Rangefinder SDF | 1 | glow FFFFFF/50 power 0.126; face dilate -0.05 |
| RobotoCondensed-Bold SDF - Title | 1 | shadow (underlay) 000000/64 offset 0.067,-0.145 dilate 0.069 softness 0.247 |
| RobotoCondensed-Bold SDF - Outline | 1 | outline 0.07 000000; shadow values set but switch off in the file: shadow (underlay) 000000/64 offset 0.067,-0.145 dilate 0.069 softness 0.247 |
| RobotoCondensed-Bold - PlayerName | 0 | outline 0.5 000000; shadow values set but switch off in the file: shadow (underlay) 000000 offset 1.0,-1.0 dilate 1.0 softness 0.477; face dilate 0.3 |
| materialdesignicons-webfont SDF Material | 0 | plain |
| RustIcon - ESPPlayerInfo - Outline | 0 | shadow (underlay) 000000 offset 0.0,0.0 dilate 0.25 softness 0.0 |
| RobotoCondensed-Bold SDF - Lit DepthOffset | 0 | outline 0.05 000000; bevel |
| materialdesignicons-webfont SDF Material | 0 | plain |
| materialdesignicons-webfont Underlay | 0 | shadow (underlay) 000000/25 offset 0.0,-0.371 dilate 0.0 softness 0.0 |
| materialdesignicons-webfont Outline Atlas Material | 0 | outline 0.1 000000/50; shadow (underlay) 000000 offset 0.0,0.0 dilate 0.1 softness 0.25 |
| materialdesignicons-webfont Outline Atlas Material | 0 | outline 0.1 000000/50; shadow (underlay) 000000 offset 0.0,0.0 dilate 0.1 softness 0.25 |
| RobotoCondensed-Regular SDF - Drop Shadow | 0 | shadow (underlay) 000000/45 offset 0.0,-0.259 dilate 0.0 softness 0.0 |
| materialdesignicons-webfont Atlas Material | 0 | plain |
| RobotoCondensed-Bold - Title | 0 | shadow (underlay) 000000 offset 0.047,-1.0 dilate 1.0 softness 1.0 |
| materialdesignicons-webfont Atlas Material | 0 | plain |

The most used text material is `robotocondensed-bold sdf - menu drop shadow` (about 1,200 texts in the menus). Its shadow is black at 16% moved 0.342 down, the same values as `Roboto-Regular DropShadow SDF`, where the switch is on. In CUI the closest match is an `Outline` component with `0 0 0 0.16` and distance `0 -1`.

## Old Unity text (UnityEngine.UI.Text)

Used for item amounts and a few older panels. Font is the built-in one unless noted.

| Used | Size | Colour | Style | Align | Example |
|---|---|---|---|---|---|
| 839 | 14 | `FFFFFF/32.2` | bold | lower right | `Item.Icon_Furnace/occupiedContents/amount  "32"` |
| 724 | 12 | `FFFFFF/32.2` | bold | lower right | `ineUI2_Loadouts_LoadoutButton_Item/Content/Text_Amount  "32"` |
| 463 | 80 | `97D52E` | normal | middle center | `micMarkerContainer/UI.Map.DeathPoint/NameTag  "Pee Pee 9000"` |
| 364 | 10 | `F7EBE1` | normal | middle right | `onsumableInformation/inner/Panel (1)/BaitValue/Label  "Bait"` |
| 276 | 12 | `F7EBE1` | normal | middle left | `able/inner/Panel (1)/HorseDungProductionBoost/Contents  "+1"` |
| 200 | 10 | `FFFFFF/58.82` | normal | upper right | `tgraph/netgraphrow.prefab/Panel/RowItem (2)/TotalCount  "10"` |
| 175 | 10 | `FFFFFF` | normal | middle left | ` (4)/Panel/Label  " efwef  wefw efw ef wef weewf efwe fw ew"` |
| 154 | 80 | `C91ED8` | normal | middle center | `ntent/ClanContainer/ClanPosition (1)/NameTag  "Pee Pee 9000"` |
| 150 | 10 | `FFFFFF/58.82` | normal | lower right | `etgraph/netgraphrow.prefab/Panel/RowItem (3)/Bytes  "3.45kb"` |
| 107 | 12 | `F7EBE1/38.43` | normal | middle left | `/WaterResilience/Slider/Handle Slide Area/Handle/amount  "8"` |
| 48 | 48 | `86FF7C` | normal | middle right | `WorldUI/Lower Text` |
| 45 | 11 | `F7EBE1/34.1` | normal | upper left | `ontents/UI.InfoPanel.ArmorInsert/header/title  "INFORMATION"` |
| 44 | 48 | `86FF7C` | normal | middle center | `WorldUI/Center Text` |
| 39 | 48 | `86FF7C` | normal | upper center | `WorldUI/MainText  "CHIPPY"` |
| 36 | 16 | `BEBEBE` | normal | middle center | `r/ui/gameui.hud.easterscoreboard.prefab/Title  "Top bunnies"` |
| 36 | 10 | `323232` | normal | middle center | `ain panel only)/Pickers/APickerBackground/APicker/Label  "A"` |
| 36 | 13 | `F7EBE1/45.88` | normal | middle right | `lootpanels/lootpanel.generic.prefab/Loot.Header/unlocked` |
| 32 | 16 | `BEBEBE` | normal | middle right | `ud.easterscoreboard.prefab/Layout/BunnyEntry/EggAmount  "55"` |
| 32 | 16 | `BEBEBE` | normal | middle left | `sterscoreboard.prefab/Layout/BunnyEntry/UserName  "Helkster"` |
| 30 | 11 | `78736F` | bold | middle center | `ion/inner/Panel (1)/Genes/Genes/Gene (4)/Child/TextGene  "H"` |
| 25 | 10 | `FFFFFF/58.82` | normal | lower left | `gine2/netgraph/netgraphrow.prefab/LabelPanel/Bytes  "3.45kb"` |
| 25 | 12 | `78736F` | bold | middle center | `anel.Seed/inner/Panel (1)/Genes/Genes/Link (1)/TextGene  "-"` |
| 23 | 20 | `F7EBE1/86.27` | normal | upper left | `hicleediting.prefab/InternalLiquidsPanel/lootTitle  "Module"` |
| 23 | 40 | `1D201F/56.08` | normal | middle center | `refab/DiallingRoot/DialingPanel/DialView/Numbers/C/Text  "C"` |
| 17 | 13 | `F7EBE1/78.43` | normal | middle left | `efab/InternalItemPanel/Loot.Header/title  "INTERNAL STORAGE"` |
| 16 | 18 | `F7EBE1/70.98` | normal | middle center | `omputerstation/rcbookmarkentry.prefab/Connect (1)/Text  "OK"` |
| 16 | 14 | `BAB1A8` | bold | middle left | `fab/Genetics/Rows/GeneLine/RecessiveLabel  "RECESSIVE GENES"` |
| 16 | 14 | `F7EBE1/50.2` | normal | middle left | `game.ui.prefab/GameUI.Hud.Vitals.Main/ShieldHelath/text  "0"` |
| 15 | 24 | `78736F` | bold | middle center | `/PlantInfo/Pivot/Scale/Genetics/GenesRow1/Link/TextGene  "-"` |
| 14 | 12 | `FFFFFF/32.2` | bold | lower center | `tLayout/UI.VirtualItemIcon (2)/occupiedContents/amount  "32"` |
| 13 | 16 | `FFFFFF/80` | bold | middle left | `nfo/Pivot/Scale/Conditions/InfoBars/Ground/Right/Value  "0%"` |
| 13 | 11 | `FFFFFF` | normal | middle left | `healthTip/PlanterBoxInfo/ParentPanel/Water/LeftText  "Water"` |
| 13 | 11 | `FFFFFF` | normal | upper right | `ealthTip/PlanterBoxInfo/ParentPanel/Water/RightText  "500mL"` |
| 12 | 13 | `F7EBE1/45.88` | normal | upper left | `rage/Right/desc1  "Please ensure you take your winnings bef"` |
| 12 | 18 | `78736F` | bold | middle center | `/Pivot/Scale/Genetics/GenesRow1/Gene (3)/Child/TextGene  "H"` |
| 10 | 12 | `85CDFF` | normal | middle left | `.Achievements/AchievmentItem (4)/Text  "Open Inventory Menu"` |
| 9 | 14 | `C30000` | normal | upper left | `UIRoot/WorldUI (1)/CycleText  "CYCLE COMPLETION : STANDBY"` |
| 9 | 21 | `F7EBE1/50.2` | normal | middle left | `/dartsgame.ui.prefab/GameUI.Hud.Vitals.Main/Thirst/text  "0"` |
| 9 | 13 | `F7EBE1/50.2` | normal | middle left | `tpanel.dropboxentry.prefab/Controls/Header/title  "Controls"` |
| 9 | 14 | `F7EBE1` | normal | middle center | `icleediting.prefab/DestroyPanel/RepairButton/Text  "DESTROY"` |

## Icons drawn with the icon fonts

| Used | Font | Size | Colour | Example |
|---|---|---|---|---|
| 281 | materialdesignicons-webfont | 25.0 | `ECE3DB/47.06` | `entGroup/Body/Left/Box_Body/Button_AddToCart/Owned/Icon_Cart` |
| 240 | rusticon | 15.0 | `FF7E69` | `UI.Deathscreen.Respawn.Sleepingbag.Cluster/DeleteButton/Icon` |
| 221 | rusticon | 18.0 | `ECE3DB/47.06` | `ineui2_dropdown.prefab/TH_CONTROLS/DropdownButton/Arrow/Icon` |
| 200 | materialdesignicons-webfont | 80.0 | `FFFFFF/34.9` | `arentGroup/Body/ImageContainer/ArrowButtons/Button_Left/Icon` |
| 200 | materialdesignicons-webfont | 28.9 | `E4DAD1/5.1` | `.prefab/ParentGroup/Footer/Carousel/Arrows/Button_Right/Icon` |
| 188 | materialdesignicons-webfont | 20.0 | `E4DAD1/11.37` | `p/Body/Left/Box_Body/Texts/Body/Tags/Dates/Release Date/Icon` |
| 170 | rusticon | 12.0 | `706B66` | `ab/Body/Bottom/Chat/GameUI.Hud.Chat/ChatPopup/AddToTeam/Icon` |
| 148 | rusticon | 5.0 | `B5DD6F/34.9` | `st/Friends/SteamUserButton (10)/Extra/RustButton.Normal/Icon` |
| 135 | materialdesignicons-webfont | 24.0 | `E4DAD1/40` | `layerinfopanel.prefab/Body/Body/Buttons/Button_Spectate/Icon` |
| 129 | rusticon | 15.0 | `9DCF45` | `moplayback.prefab/Root/ShotList/NewFolderRoot/NewFolder/Icon` |
| 114 | materialdesignicons-webfont | 16.0 | `BAB1A8/20` | `kerList/friends-list_body/context-menu/leave-party/body/Icon` |
| 107 | rusticon | 18.0 | `E4DAD1/11.37` | `fab/ParentGroup/Body/Left/Box_Body/Texts/Body/Tags/Type/Icon` |
| 103 | rusticon | 15.0 | `F7EBE1` | `.prefab/GameUI.Hud.Chat/EmojiPopup/SkinArray/SkinPicker/Icon` |
| 100 | materialdesignicons-webfont | 30.4 | `8EC62E` | `eoverlay_bowlesscrossbow.prefab/ParentGroup/Button_Back/Icon` |
| 98 | materialdesignicons-webfont | 20.0 | `9DCF45/50.2` | `p/Body/Left/Box_Body/Texts/Body/Tags/Dates/Updated Date/Icon` |
| 97 | materialdesignicons-webfont | 25.0 | `FFFFFF` | `y/Left/Box_Body/Button_AddToCart/AddToCart/Loading/Icon_Cart` |
| 96 | rusticon | 15.0 | `706B66` | `der/ShotList/ShotEntry (1)/DeleteRoot/RustButton.Normal/Icon` |
| 92 | materialdesignicons-webfont | 16.0 | `9DCF45` | `Body/MenuUI2_Home_QuickJoin_Row (1)/Left/Subtext/Friend/Icon` |
| 89 | materialdesignicons-webfont | 16.0 | `C9C0B8/46.67` | `b/Body/MenuUI2_Home_QuickJoin_Row (2)/Left/Subtext/Date/Icon` |
| 82 | materialdesignicons-webfont | 22.0 | `ECE3DB/47.06` | `erentry.prefab/Holder/Left/TH_Favourite/IconHolder/EmptyIcon` |
| 82 | materialdesignicons-webfont | 12.0 | `4F93C5` | `ay_serverentry.prefab/Holder/Right/TH_Players/Tag_Queue/Icon` |
| 82 | materialdesignicons-webfont | 22.0 | `D45A47/80` | `rentry.prefab/Holder/Left/TH_Favourite/IconHolder/FilledIcon` |
| 79 | materialdesignicons-webfont | 22.4 | `E4DAD1/50.2` | `ttings_tweakkeybind.prefab/Button_Reset/Container/Icon_Reset` |
| 76 | materialdesignicons-webfont | 24.0 | `BAB1A8/40` | `ist.prefab/TableContainer/Top Header/Left/Button_Server/Icon` |
| 71 | rusticon | 12.0 | `BAE56F/94.12` | `ts.prefab/StatsUI/TimescaleFilter/Dropdown.Normal/OptionIcon` |
| 64 | rusticon | 14.7 | `586541` | `ReloadingEvent/Event/MemoryInputSlotDropDown /Icon` |
| 60 | rusticon | 14.0 | `C9C0B8/46.67` | `Column Container (1)/Tracklist_Row (4)/toggle-music/off/Icon` |
| 60 | rusticon | 14.0 | `9DCF45` | `list/Column Container/Tracklist_Row (7)/toggle-music/on/Icon` |
| 56 | rusticon | 9.6 | `E7DCD1/0` | `ntainer/Container/Header/Cart/CartButton/Cart/Icon_Checkmark` |
| 52 | rusticon | 12.0 | `F7EBE1` | `ints/UI.Map.InterestPoint/EditPopup/Header/DeleteButton/Icon` |
