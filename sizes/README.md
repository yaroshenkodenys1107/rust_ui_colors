# Sizes and spacing

Read on 2026-12-04 from the Rust CLIENT game files (game update of 2026-12-03): `Bundles/shared/assetscenes.bundle` (the screens), `Bundles/ui/store.bundle` and `Bundles/shared/content.bundle`.

"Used" counts UI elements. One screen part repeated many times (a server list row, an inventory slot) counts every time, so a high number means common, not many different designs.

Units are Unity UI units. Rust's screens are laid out for 1280x720 and scale with the window, which is also how CUI works, so the numbers can be used in a plugin as they are (as offsets).

All values, with up to 3 example places each, are in `sizes.json`.

## Item slots (ItemIcon)

Size 0 means the slot is sized by its grid.

| Used | Size | Selected | Condition bar | Cold condition | Example |
|---|---|---|---|---|---|
| 460 | [0.0, 0.0] | `1F6BA0/78.43` | `738D45` | `1F84A0` | `panels/lootpanel.hitchtrough.prefab/LootGrid/UI.Item.Icon 41` |
| 291 | [62.0, 62.0] | `1F6BA0/78.43` | `738D45` | `1F84A0` | `pkeep.prefab/ToolPanel/Construction storage/UI.Item.Icon (4)` |
| 48 | [40.0, 40.0] | `1F6BA0/78.43` | `738D45` | `1F84A0` | `Left/MeleeInformation/inner/Panel (1)/Panel/UI.Item.Icon (6)` |
| 36 | [60.0, 60.0] | `1F6BA0/78.43` | `738D45` | `1F84A0` | `meUI.Inventory.Backpack/Backpack Inventory/UI.Item.Icon (10)` |
| 29 | [54.0, 54.0] | `1F6BA0/78.43` | `738D45` | `1F84A0` | `ls/lootpanel.locker_single.prefab/LootGrid3/UI.Item.Icon (1)` |
| 10 | [64.0, 64.0] | `1F6BA0/78.43` | `738D45` | `1F84A0` | `els/lootpanel.engine.prefab/EngineArea/UI.Item.Icon Valves 2` |
| 5 | [0.0, 0.0] | `1F6BA0/78.43` | `738D45` | `1F84A0` | `efab/Biofuel/Contents/Input/LootGrid_Input/Item.Icon_Furnace` |
| 4 | [0.0, 95.0] | `1F6BA0/78.43` | `738D45` | `1F84A0` | `s/lootpanel.vehicleediting.prefab/EditGroup/Sockets/Socket 2` |
| 4 | [95.0, 95.0] | `1F6BA0/78.43` | `738D45` | `1F84A0` | `.vehicleediting.prefab/ContentsGroup/Output/UI.Item.Icon (3)` |
| 4 | [50.0, 50.0] | `1F6BA0/78.43` | `738D45` | `1F84A0` | `ertical/Horizontal/Left/Modifications/inner/UI.Item.Icon (2)` |

## Grids

Inventory, loot and belt slots are grids. The 4x4 grid is the tiny item amount dots inside a slot.

| Used | Cell w, h | Spacing | Padding l, r, t, b | Constraint | Example |
|---|---|---|---|---|---|
| 1551 | [4.0, 4.0] | [1.0, 1.0] | [0, 0, 0, 0] | [1, 1] | `Item.Icon_Furnace/occupiedContents/slots` |
| 88 | [30.0, 30.0] | [0.0, 0.0] | [0, 0, 0, 0] | [0, 2] | `stPoint/EditPopup/BottomLayout/ColourRow/BackgroundHighlight` |
| 75 | [62.0, 62.0] | [0.0, 0.0] | [0, 0, 0, 0] | [1, 6] | `panel_oven.prefab/Contents/FurnaceRow_Output/LootGrid_Output` |
| 41 | [218.0, 12.0] | [0.0, 2.0] | [0, 0, 6, 0] | [0, 2] | `DescriptionContents/UI.InfoPanel.ArmorInsert/inner/Panel (1)` |
| 25 | [50.0, 12.0] | [0.0, 0.0] | [6, 6, 3, 3] | [2, 2] | `engine2/netgraph/netgraphrow.prefab/LabelPanel` |
| 17 | [38.0, 38.0] | [0.0, 0.0] | [-4, 0, 0, 38] | [1, 4] | `MenuUI2_Chat/ChatWindow/Chat/EmojiPopup/ScrollView/EmojiGrid` |
| 10 | [63.0, 88.0] | [8.0, 4.0] | [0, 0, 0, 0] | [1, 4] | `oyable/card table/ui/cardgameplayerwidget.prefab/CardsCanvas` |
| 7 | [54.0, 54.0] | [0.0, 0.0] | [0, 0, 0, 0] | [1, 7] | `lootpanels/lootpanel.locker_single.prefab/LootGrid3` |
| 6 | [242.6, 48.0] | [4.0, 4.0] | [8, 8, 8, 8] | [0, 2] | `UI.Dialog.AssignToFriend/Panel/Panel/FriendsList/Friends` |
| 5 | [52.0, 52.0] | [0.0, 0.0] | [0, 0, 0, 0] | [1, 6] | `oven/furnacerow_output.prefab/LootGrid_Furnace` |
| 5 | [60.0, 60.0] | [4.0, 4.0] | [0, 0, 0, 0] | [1, 6] | `lootpanels/lootpanel.lantern.prefab/LootGrid` |
| 5 | [100.0, 100.0] | [0.0, 0.0] | [256, 256, 20, 0] | [2, 1] | `airbench.prefab/GameUI.SkinPicker/Charms/Picker/Panel/Holder` |
| 3 | [1.2, 0.4] | [0.26, 0.1] | [0, 0, 0, 0] | [0, 2] | `Canvas/PayoutGrid` |
| 3 | [22.0, 22.0] | [4.0, 4.0] | [0, 0, 0, 0] | [1, 7] | `d/Inset/GameUI.Hud.Vitals/Notices/UI.Vital.Workbench 2/Icons` |
| 3 | [218.0, 12.0] | [0.0, 2.0] | [0, 0, 6, 0] | [2, 6] | `e/ItemDescriptionContents/UI.InfoPanel.Armor/inner/Panel (1)` |
| 3 | [62.0, 62.0] | [0.0, 0.0] | [0, 0, 0, 0] | [1, 5] | `fab/OvenInventory/Contents/FurnaceRow_Output/LootGrid_Output` |
| 2 | [116.0, 18.0] | [2.0, 2.0] | [4, 4, 4, 4] | [1, 2] | `GameUI.Inventory/Controller hints/Hints` |
| 2 | [60.0, 60.0] | [4.0, 4.0] | [0, 0, 0, 0] | [2, 3] | `aller.prefab/DiallingRoot/DialingPanel/DialView/Numbers/Grid` |
| 2 | [270.0, 48.0] | [2.0, 2.0] | [20, 20, 0, 0] | [0, 2] | `refab/Panel/Window/FindPlayer/ContentMuteList/MuteList/Muted` |
| 2 | [70.0, 70.0] | [10.0, 10.0] | [0, 0, 8, 0] | [0, 2] | `Inset/Crafting Menu/Panel/Left/Blueprints/List/Content/Inner` |
| 1 | [186.0, 64.0] | [8.0, 4.0] | [0, 0, 0, 0] | [1, 2] | `oven/oveninventorygrid.prefab/Grid` |
| 1 | [62.0, 62.0] | [0.0, 0.0] | [0, 0, 0, 0] | [1, 3] | `oven/lootgrid_furnace.prefab` |
| 1 | [250.0, 30.0] | [0.0, 0.0] | [0, 0, 0, 0] | [1, 2] | `s/ui.dialog.trophy.prefab/Panel/Scroll View/Viewport/Content` |
| 1 | [100.0, 114.0] | [10.0, 20.0] | [10, 10, 10, 10] | [1, 6] | `er.prefab/Panel/Items/FavouritesScroller/FavouritesContainer` |
| 1 | [104.0, 40.0] | [4.0, 8.0] | [0, 8, 8, 8] | [1, 10] | `ialog.satellitecontrol.prefab/PanelControl/ThrusterContainer` |
| 1 | [90.0, 90.0] | [0.0, 0.0] | [0, 0, 40, 0] | [1, 8] | `nselect.prefab/Panel/Panel/SkinPicker/Pick Skin/Panel/Holder` |
| 1 | [275.0, 56.0] | [4.0, 4.0] | [0, 0, 0, 0] | [2, 12] | `alog.conveyorfilter.prefab/Panel/SellItemSearchListContainer` |
| 1 | [196.0, 196.0] | [0.0, 0.0] | [0, 0, 0, 0] | [0, 2] | `i/ui.map.shopmarkercluster.prefab/ScaleRoot/OpenRoot/Content` |
| 1 | [190.0, 50.0] | [0.0, 0.0] | [0, 0, 0, 0] | [0, 2] | `lootpanels/lootpanel.chickencoop.prefab/StatusColumns` |
| 1 | [60.0, 60.0] | [0.0, 0.0] | [-2, 0, 0, -2] | [1, 4] | ` Menu/Container/GameUI.Inventory.Backpack/Backpack Inventory` |
| 1 | [64.0, 64.0] | [0.0, 0.0] | [0, 0, 0, 0] | [0, 2] | `lootpanels/lootpanel.slotmachine.prefab/Spins/Bets` |
| 1 | [52.0, 52.0] | [0.0, 0.0] | [0, 0, 0, 0] | [1, 7] | `lootpanels/lootpanel.player_corpse.prefab/LootGridClothing` |
| 1 | [218.0, 12.0] | [0.0, 2.0] | [0, 0, 6, 0] | [1, 1] | `le/ItemDescriptionContents/UI.InfoPanel.Ammo/inner/Panel (1)` |
| 1 | [150.0, 20.0] | [2.0, 2.0] | [2, 2, 2, 2] | [1, 2] | `GameUI.AI/PopupList` |
| 1 | [100.0, 100.0] | [0.0, 0.0] | [256, 256, 20, 0] | [1, 10] | `/Panel/Panel/GameUI.Crafting.CharmPicker/Picker/Panel/Holder` |
| 1 | [64.0, 64.0] | [0.0, 0.0] | [-2, -2, 0, 0] | [0, 2] | `set/Inventory Menu/Container/Right/Contents/QuickCraft/Panel` |
| 1 | [54.0, 54.0] | [0.0, 0.0] | [-2, 0, 0, -2] | [1, 7] | `GameUI.Inventory/Inset/Inventory Menu/Container/Loadout/Wear` |
| 1 | [50.0, 50.0] | [0.0, 0.0] | [8, 8, 16, 16] | [0, 2] | `op/SelectedItem/Vertical/Horizontal/Left/Modifications/inner` |
| 1 | [64.0, 64.0] | [0.0, 0.0] | [0, 0, 0, 0] | [1, 6] | `eUI.Inventory/Inset/Inventory Menu/Container/Inventory/Icons` |
| 1 | [64.0, 64.0] | [10.0, 0.0] | [0, 0, 0, 0] | [0, 2] | `lootpanels/lootpanel.bigwheel.prefab/Bets` |

## Rows and columns (layout groups)



| Used | Kind | Spacing | Padding l, r, t, b | Example |
|---|---|---|---|---|
| 86 | Vertical | 0.0 | [0, 0, 0, 0] | `BagClusters/UI.Map.SleepingBagCluster (2)/ScaleRoot/OpenRoot` |
| 64 | Vertical | 4.0 | [0, 0, 0, 0] | `oven/oveninventorygrid.prefab` |
| 55 | Vertical | 6.0 | [0, 0, 0, 0] | `oven/lootpanel_oven.prefab` |
| 51 | Vertical | 1.0 | [0, 0, 0, 0] | `deUI/Middle/ItemDescriptionContents/UI.InfoPanel.ArmorInsert` |
| 38 | Horizontal | 4.0 | [0, 0, 0, 0] | `UI.Dialog.SleepingBag.Rename/Panel/Panel/Buttons` |
| 35 | Horizontal | 0.0 | [0, 0, 0, 0] | `engine2/netgraph/netgraphrow.prefab` |
| 27 | Vertical | 2.0 | [0, 0, 0, 0] | `engine2/netgraph/engineui.netgraph.prefab/Panel` |
| 25 | Horizontal | 0.0 | [5, 5, 5, 5] | `oyable/card table/ui/availableinputui.prefab/LeftPadding/Key` |
| 25 | Horizontal | 2.0 | [4, 0, 0, 0] | `engine2/netgraph/netgraphrow.prefab/Panel` |
| 25 | Horizontal | 5.0 | [5, 5, 5, 5] | `deployable/card table/ui/availableinputui.prefab` |
| 25 | Horizontal | 0.0 | [5, 0, 5, 5] | `deployable/card table/ui/availableinputui.prefab/LeftPadding` |
| 17 | Horizontal | -28.0 | [0, 12, 0, 0] | `ages/home/social/menuui2_chatold.prefab/EmojiPopup/SkinArray` |
| 16 | Horizontal | 4.0 | [0, 0, 0, 0] | `ui.dialog.satellitecontrol.prefab/PanelControl/FuelContainer` |
| 12 | Vertical | 0.0 | [0, 0, 32, 16] | `oven/lootpanel_bbq.prefab/Contents` |
| 11 | Horizontal | 0.0 | [0, 0, 0, 0] | `demoplayback.recordshot.prefab/PreRecord/Bottom/RecordButton` |
| 10 | Horizontal | 10.0 | [0, 0, 0, 0] | `deployable/card table/ui/cardgameplayerwidget.prefab` |
| 10 | Horizontal | 16.5 | [0, 0, 0, 0] | `misc/easter/ui/gameui.hud.easterhuntnotify.prefab/Warning` |
| 10 | Vertical | 4.0 | [0, 0, 0, 0] | `ard table/ui/cardgameplayerwidget.prefab/Background/InfoText` |
| 10 | Vertical | 6.0 | [0, 0, 0, 0] | `State/Scroll View/Viewport/Content` |
| 9 | Vertical | 0.0 | [4, 4, 3, 3] | `els/lootpanel.workbench.prefab/Item/Right/Workbench3Required` |
| 7 | Horizontal | 6.0 | [0, 0, 0, 0] | `GameUI.Hud/Building controller hints/Bindings/Rotate` |
| 6 | Horizontal | -5.0 | [0, 0, 0, 0] | `elauncher/ui.dialog.homingmissilelauncher.prefab/ScopeCircle` |
| 6 | Horizontal | 0.0 | [4, 4, 2, 2] | `CraftingQueue.Icon/Time` |
| 5 | Vertical | 0.0 | [25, 25, 25, 25] | `loyable/card table/ui/cardgameui.prefab/Outer/PlayerLeftInfo` |
| 5 | Horizontal | 0.0 | [10, 10, 4, 4] | `lootpanels/lootpanel.generic.prefab/Loot.Header` |
| 5 | Horizontal | 0.0 | [30, 30, 0, 0] | `/RespawnPointsContent/UI.Deathscreen.Respawn.Sleepingbag (1)` |
| 5 | Horizontal | 1.0 | [0, 0, 0, 0] | `t/Inventory Menu/Container/Center Top/SelectedItem/Splitting` |
| 4 | Vertical | 2.0 | [0, 0, 0, 0] | `lootpanels/livestockanimal.status.prefab/Genetics/Rows` |
| 4 | Vertical | 2.0 | [0, 0, 4, 4] | `lootpanels/livestockanimal.status.prefab/Conditions` |
| 4 | Horizontal | 5.0 | [0, 0, 0, 0] | `/GameUI.ConversationScreen.MissionInfo/Contents/RewardHeader` |

## Flex boxes (FlexElement)

Facepunch's own flexbox, used in the newer menus. Only boxes with a gap or padding are listed.

| Used | Direction | Gap | Padding l, r, t, b | Example |
|---|---|---|---|---|
| 2561 | 0 | 6.0 | [6.0, 6.0, 0.0, 0.0] | `i2_play_serverentry.prefab/Holder/Right/TH_Mode/Tag_Survival` |
| 545 | 0 | 8.0 | [0.0, 0.0, 0.0, 0.0] | `ings_GesturePack/List/UI_Settings_GestureDraggable (14)/Body` |
| 529 | 0 | 5.0 | [0.0, 0.0, 0.0, 0.0] | `menu2/_pages/play/menuui2_play_tags.prefab/TutorialTags` |
| 485 | 2 | 8.0 | [0.0, 0.0, 0.0, 0.0] | `MenuUI2_Store_CheckoutResult_Button` |
| 369 | 2 | 4.0 | [0.0, 0.0, 0.0, 0.0] | `MenuUI2_Store_CartItem/Body/Right/Items` |
| 359 | 0 | 8.0 | [8.0, 8.0, 0.0, 0.0] | `g/vendingmachineentryalt.prefab/Right/AmountBox/Button.Minus` |
| 336 | 0 | 4.0 | [8.0, 10.0, 4.0, 4.0] | `tGroup/Body/Left/Box_Body/Texts/Body/Tags/Dates/Release Date` |
| 323 | 0 | 8.0 | [16.0, 16.0, 0.0, 0.0] | `evelopertools_navigation.prefab/Navigation/Button_CopyPastes` |
| 322 | 0 | 8.0 | [0.0, 0.0, 0.0, 0.0] | `s/engineui2_developertools.prefab/Body/Navigation/Navigation` |
| 286 | 0 | 0.0 | [16.0, 6.0, 6.0, 6.0] | `engine2/developertools/common/engineui2_dropdown.prefab` |
| 264 | 0 | 3.0 | [0.0, 0.0, 0.0, 0.0] | `play/menuui2_play_serverentry.prefab/Holder/Right/TH_Players` |
| 200 | 0 | 8.0 | [0.0, 7.0, 0.0, 0.0] | `/ParentGroup/Body/ImageContainer/TextContainer/Tags/Variants` |
| 151 | 0 | 0.0 | [16.0, 16.0, 4.0, 4.0] | `sholder.prefab/Instructions/Base/ControlsEntry (4)/KeyHolder` |
| 150 | 0 | 4.0 | [6.0, 6.0, 0.0, 0.0] | `.prefab/Body/Bottom/Chat/GameUI.Hud.Chat/ChatPopup/AddToTeam` |
| 141 | 0 | 6.0 | [0.0, 0.0, 0.0, 0.0] | `/developertools/common/engineui2_dropdown.prefab/TH_CONTROLS` |
| 136 | 0 | 4.0 | [4.0, 4.0, 4.0, 4.0] | `min_playerinfopanel.prefab/Body/Body/User Data/SteamID/Right` |
| 132 | 0 | 12.0 | [0.0, 0.0, 0.0, 0.0] | `dmin_playerinfopanel.prefab/Body/Body/User Data/OwnerSteamID` |
| 116 | 0 | 4.0 | [0.0, 0.0, 0.0, 0.0] | `onents/vending/vendingmachineentryalt.prefab/Right/AmountBox` |
| 115 | 2 | 2.0 | [0.0, 0.0, 0.0, 0.0] | `MenuUI2_Modal_PremiumManage/Popup/Main/Content/Header` |
| 113 | 2 | 20.0 | [0.0, 0.0, 0.0, 0.0] | `weaponracks.prefab/ParentGroup/Body/Left/Box_Body/Texts/Body` |
| 100 | 2 | 4.0 | [40.0, 40.0, 40.0, 40.0] | `00space.prefab/ParentGroup/Body/ImageContainer/TextContainer` |
| 100 | 0 | 0.0 | [10.0, 10.0, 3.0, 3.0] | `ParentGroup/Body/ImageContainer/TextContainer/TitleContainer` |
| 100 | 0 | 0.0 | [25.0, 25.0, 0.0, 0.0] | `erlay_spacestation.prefab/ParentGroup/Footer/Carousel/Arrows` |
| 100 | 0 | 16.0 | [0.0, 0.0, 0.0, 100.0] | `ageoverlay_arctic.prefab/ParentGroup/Footer/Carousel/Content` |
| 100 | 0 | 0.0 | [52.0, 52.0, 50.0, 100.0] | `uui2_store_pageoverlay_frontier.prefab/ParentGroup/Body/Left` |
| 100 | 0 | 4.0 | [8.0, 8.0, 4.0, 4.0] | `tGroup/Body/Left/Box_Body/Texts/Body/Tags/Dates/Updated Date` |
| 100 | 2 | 10.0 | [0.0, 0.0, 0.0, 100.0] | `erlay_coconutunderwear.prefab/ParentGroup/Body/Left/Box_Body` |
| 100 | 0 | 0.0 | [20.0, 20.0, 0.0, 0.0] | `ontainer.prefab/ParentGroup/Body/ImageContainer/ArrowButtons` |
| 100 | 0 | 0.0 | [125.0, 125.0, 25.0, 0.0] | `uui2_store_pageoverlay_factorydoor.prefab/ParentGroup/Footer` |
| 100 | 0 | 0.0 | [64.0, 0.0, 0.0, 0.0] | `_store_pageoverlay_shippingcontainer.prefab/ParentGroup/Body` |

## Fixed sizes (LayoutElement)

-1 means not set.

| Used | Min w, h | Preferred w, h | Flexible | Example |
|---|---|---|---|---|
| 1216 | [-1.0, -1.0] | [-1.0, -1.0] | [-1.0, -1.0] | `Tooltip/ScaleRoot/Layout/Shadow` |
| 944 | [64.0, 64.0] | [64.0, 64.0] | [-1.0, -1.0] | `Item.Icon_Furnace` |
| 150 | [64.0, -1.0] | [-1.0, 30.0] | [0.1, -1.0] | `engine2/netgraph/netgraphrow.prefab/Panel/RowItem (4)` |
| 149 | [-1.0, 40.0] | [-1.0, 40.0] | [-1.0, -1.0] | `SteamUserButton` |
| 111 | [240.0, -1.0] | [-1.0, 45.0] | [-1.0, -1.0] | `Root/OpenRoot/UI.Deathscreen.Respawn.Sleepingbag.Cluster (2)` |
| 85 | [-1.0, 24.0] | [-1.0, 24.0] | [-1.0, -1.0] | `Fuel Category` |
| 61 | [-1.0, 21.0] | [-1.0, 21.0] | [-1.0, -1.0] | `misc/summer_dlc/photo/signpanel.prefab/Loot.Header` |
| 52 | [-1.0, 20.0] | [-1.0, 18.0] | [-1.0, -1.0] | `ddle/ItemDescriptionContents/UI.InfoPanel.ArmorInsert/header` |
| 48 | [-1.0, -1.0] | [-1.0, 512.0] | [-1.0, -1.0] | `iddle/ItemDescriptionContents/UI.InfoPanel.ArmorInsert/inner` |
| 38 | [-1.0, -1.0] | [-1.0, -1.0] | [1.0, -1.0] | `engine2/netgraph/netgraphrow.prefab/Panel/Space` |
| 37 | [-1.0, 128.0] | [-1.0, -1.0] | [-1.0, -1.0] | `BagClusters/UI.Map.SleepingBagCluster (2)/ScaleRoot/OpenRoot` |
| 37 | [-1.0, -1.0] | [-1.0, 39.0] | [-1.0, -1.0] | `/UI.Map.SleepingBagCluster (1)/ScaleRoot/OpenRoot/TopContent` |
| 36 | [360.0, 30.0] | [360.0, 30.0] | [-1.0, -1.0] | `lootpanels/livestockanimal.status.prefab/Facts/Yield` |
| 30 | [13.0, 13.0] | [13.0, 13.0] | [-1.0, -1.0] | `t/ConsumableInformation/inner/Panel (1)/Genes/Genes/Gene (2)` |
| 27 | [135.0, 28.0] | [135.0, 28.0] | [-1.0, -1.0] | `OnPositionMemorySetEvent` |
| 26 | [-1.0, 30.0] | [-1.0, 30.0] | [-1.0, -1.0] | `engine2/netgraph/netgraphrow.prefab` |
| 25 | [40.0, -1.0] | [50.0, -1.0] | [-1.0, -1.0] | `deployable/card table/ui/availableinputui.prefab/Extra` |
| 25 | [-1.0, -1.0] | [-1.0, -1.0] | [999.0, -1.0] | `able/card table/ui/availableinputui.prefab/LeftPadding/Space` |
| 25 | [20.0, -1.0] | [-1.0, -1.0] | [-1.0, -1.0] | `oyable/card table/ui/availableinputui.prefab/LeftPadding/Key` |
| 25 | [-1.0, -1.0] | [-1.0, -1.0] | [50.0, -1.0] | `deployable/card table/ui/availableinputui.prefab/Description` |
| 25 | [-1.0, -1.0] | [65.0, -1.0] | [1.0, -1.0] | `deployable/card table/ui/availableinputui.prefab/LeftPadding` |
| 25 | [15.0, 15.0] | [15.0, 15.0] | [-1.0, -1.0] | `al/Left/SeedInformation/inner/Panel (1)/Genes/Genes/Link (4)` |
| 21 | [-1.0, -1.0] | [48.0, -1.0] | [-1.0, -1.0] | `c/easter/ui/gameui.hud.easterhuntnotify.prefab/Warning/Image` |
| 19 | [-1.0, 70.0] | [-1.0, -1.0] | [-1.0, -1.0] | `dialogs/vending machine/ui.sellorderadmindisplay.prefab` |
| 17 | [-1.0, -1.0] | [16.0, 16.0] | [-1.0, -1.0] | `GameUI.ConversationScreen.AnimalSaleInfo/NameEntry/QuestIcon` |

## Buttons, inputs, toggles and sliders by size

Size 0, 0 means the control is stretched by its anchors.

| Used | Control | Size w, h | Style | Example |
|---|---|---|---|---|
| 1048 | RustButton | [0.0, 0.0] | own colours | `Row/BackgroundHighlight/UI.Map.InterestPoint.MarkerStyle (1)` |
| 206 | RustButton | [0.0, 0.0] | own colours | `fab/ParentGroup/Body/ImageContainer/ArrowButtons/Button_Left` |
| 178 | RustButton | [105.2, 18.0] | rustbutton.servertag.premium | `_Home_QuickJoin_Row/Left/Subtext/MenuUI2_Play_Tags/QueueSkip` |
| 156 | RustButton | [215.2, 48.0] | menuui2_settings_option_bindkey_on | `/Keybinds/Binds/Movements/Container/+left/TH_CONTROLS/Bind 1` |
| 148 | RustButton | [15.0, 15.0] | rustinput.normal | `SteamUserButton/Extra/RustButton.Normal` |
| 126 | RustButton | [30.0, 30.0] | own colours | `Row/BackgroundHighlight/UI.Map.InterestPoint.MarkerStyle (3)` |
| 125 | RustButton | [992.0, 60.0] | menuui2_settings_optionstyle | `Body/Content/Keybinds/Binds/Context Menu/Container/+prevskin` |
| 122 | RustButton | [300.0, 48.0] | own colours | `ntent/Graphics/Rendering/Container/NVidia Reflex/TH_CONTROLS` |
| 111 | RustButton | [24.0, 24.0] | rustbutton.sleepingbagdelete | `/UI.Deathscreen.Respawn.Sleepingbag.Cluster (1)/DeleteButton` |
| 101 | RustButton | [0.0, 0.0] | menuui2_button_default_grey | `al/menuui2_chatandparty.prefab/Party_Container/Button_Invite` |
| 100 | RustButton | [44.0, 46.1] | menuui2_store_backbutton | `tore_pageoverlay_storageboxes.prefab/ParentGroup/Button_Back` |
| 95 | RustButton | [35.7, 18.0] | menuui2_serverbrowser_tag_regular | `prefab/Holder/Right/TH_Name/ServerInfo/Tags/MinigameTags/PvE` |
| 95 | RustButton | [65.6, 18.0] | menuui2_serverbrowser_tag_regular | `fab/Left/Subtext/MenuUI2_Play_Tags/WipeScheduleTags/Biweekly` |
| 95 | RustButton | [86.6, 18.0] | menuui2_serverbrowser_tag_regular | `older/Right/TH_Name/ServerInfo/Tags/MinigameTags/BuildServer` |
| 95 | RustButton | [49.3, 18.0] | menuui2_serverbrowser_tag_regular | `uUI2_Home_QuickJoin_Row/Left/Subtext/MenuUI2_Play_Tags/Nexus` |
| 95 | RustButton | [54.6, 18.0] | menuui2_serverbrowser_tag_regular | `menu2/_pages/play/menuui2_play_tags.prefab/Secure` |
| 95 | RustButton | [55.4, 18.0] | menuui2_serverbrowser_tag_regular | `_row.prefab/Left/Subtext/MenuUI2_Play_Tags/RegionTags/Europe` |
| 95 | RustButton | [60.9, 18.0] | menuui2_serverbrowser_tag_regular | `efab/Holder/Right/TH_Name/ServerInfo/Tags/RegionTags/Oceania` |
| 95 | RustButton | [96.5, 18.0] | menuui2_serverbrowser_tag_regular | `ages/play/menuui2_play_tags.prefab/MinigameTags/BattleRoyale` |
| 95 | RustButton | [67.8, 18.0] | menuui2_serverbrowser_tag_regular | `b/Holder/Right/TH_Name/ServerInfo/Tags/MinigameTags/Roleplay` |
| 95 | RustButton | [65.8, 18.0] | menuui2_serverbrowser_tag_regular | `pages/play/menuui2_play_tags.prefab/WipeScheduleTags/Monthly` |
| 95 | RustButton | [81.9, 18.0] | menuui2_serverbrowser_tag_regular | `pages/play/menuui2_play_tags.prefab/MinigameTags/Battlefield` |
| 95 | RustButton | [70.7, 18.0] | menuui2_serverbrowser_tag_regular | `ainer_960-1440/Left/Info/ServerInfo/Tags/RegionTags/WestAsia` |
| 95 | RustButton | [65.2, 18.0] | menuui2_serverbrowser_tag_regular | `prefab/Body/HeaderBody/ServerInfo/Tags/MinigameTags/Creative` |
| 95 | RustButton | [99.3, 18.0] | menuui2_serverbrowser_tag_regular | `efab/Body/HeaderBody/ServerInfo/Tags/RegionTags/SouthAmerica` |
| 95 | RustButton | [68.9, 18.0] | menuui2_serverbrowser_tag_regular | `l.prefab/Body/HeaderBody/ServerInfo/Tags/RegionTags/EastAsia` |
| 95 | RustButton | [68.1, 18.0] | menuui2_serverbrowser_tag_regular | `Row (2)/Left/Subtext/MenuUI2_Play_Tags/MinigameTags/Minigame` |
| 95 | RustButton | [52.8, 18.0] | menuui2_serverbrowser_tag_regular | `oin_Row (1)/Left/Subtext/MenuUI2_Play_Tags/RegionTags/Africa` |
| 95 | RustButton | [55.7, 18.0] | menuui2_serverbrowser_tag_regular | `r_960-1440/Left/Info/ServerInfo/Tags/WipeScheduleTags/Weekly` |
| 95 | RustButton | [65.9, 18.0] | menuui2_serverbrowser_tag_regular | `Row (1)/Left/Subtext/MenuUI2_Play_Tags/TutorialTags/Tutorial` |
| 95 | RustButton | [100.0, 18.0] | menuui2_serverbrowser_tag_regular | `w (1)/Left/Subtext/MenuUI2_Play_Tags/RegionTags/NorthAmerica` |
| 95 | RustButton | [93.3, 18.0] | menuui2_serverbrowser_tag_regular | ` (1)/Left/Subtext/MenuUI2_Play_Tags/MinigameTags/CombatTrain` |
| 94 | RustButton | [68.6, 18.0] | menuui2_serverbrowser_tag_softcore | `prefab/Body/HeaderBody/ServerInfo/Tags/GamemodeTags/Softcore` |
| 94 | RustButton | [59.4, 18.0] | menuui2_serverbrowser_tag_regular | `Join_Row/Left/Subtext/MenuUI2_Play_Tags/GamemodeTags/Vanilla` |
| 94 | RustButton | [67.7, 18.0] | menuui2_serverbrowser_tag_regular | `/_pages/play/menuui2_play_tags.prefab/GamemodeTags/Primitive` |
| 94 | RustButton | [70.6, 18.0] | menuui2_serverbrowser_tag_hardcore | `prefab/Body/HeaderBody/ServerInfo/Tags/GamemodeTags/Hardcore` |
| 87 | RustButton | [0.0, 0.0] | rustbutton.success | `oint/EditPopup/BottomLayout/ButtonRow/RustButton.Success (1)` |
| 85 | RustButton | [22.0, 22.0] | rustbutton.transparent | `/Bottom/Chat/GameUI.Hud.Chat/EmojiPopup/SkinArray/SkinPicker` |
| 80 | RustButton | [0.0, 0.0] | menuui2_serverbrowser_entry | `nu2/_pages/play/menuui2_play_serverentry.prefab/Holder/Right` |
| 59 | RustButton | [0.0, 0.0] | menuui2_store_tabbutton | `ertools_navigation.prefab/Navigation/ConsoleGroup/Button_Net` |
| 54 | RustInput | [57.0, 11.0] | rustinput.normal | `StateFinishedEvent/Event/FloatValueInput` |
| 53 | RustButton | [5000.0, 5000.0] | own colours | `mon/engineui2_dropdown.prefab/TH_CONTROLS/Dropdown/Dismisser` |
| 50 | RustButton | [141.0, 24.0] | menuui2_button_default_grey | `DMPickerList/friends-list_body/context-menu/add-friend-steam` |
| 47 | RustButton | [40.0, 40.0] | rustbutton.danger | `gBags/UI.Map.SleepingBag (4)/ConfirmDelete/RustButton.Danger` |
| 46 | RustButton | [30.0, 30.0] | rustbutton.sleepingbagdelete | `ain/Content/SleepingBags/UI.Map.SleepingBag (1)/DeleteButton` |
| 46 | RustButton | [40.0, 40.0] | rustbutton.normal | `ui/ui.map.sleepingbag.prefab/ConfirmDelete/RustButton.Normal` |
| 45 | RustButton | [0.0, 0.0] | menuui2_popup_buttongray | `douts_popup_saveloadout.prefab/Scaled/Footer/Buttons/Button2` |
| 44 | RustInput | [180.0, 32.0] | rustinput.transparent | `terestPoint/EditPopup/BottomLayout/LabelRow/RustInput.Normal` |
| 44 | RustButton | [30.0, 30.0] | rustbutton.transparent | `Pings/UI.Map.TeamInterestPoint/EditPopup/Header/DeleteButton` |
| 44 | RustButton | [992.0, 60.0] | menuui2_settings_optionstyle_nopress | `ner/Body/Content/Gamepad/Menu Cursor/Container/Map Pan Speed` |
| 44 | RustSlider | [300.0, 48.0] | menuui2_settings_optionstyle_slider | `/Content/Audio/Volume/ListContainer/Music Volume/TH_CONTROLS` |
| 44 | RustInput | [41.7, 21.1] | own colours | `smount/Container/Aquatic Dismount Time/TH_CONTROLS/RustInput` |
| 43 | RustButton | [0.0, 0.0] | menuui2_button_default_grey_light | `lect.prefab/Body/SplitPanels/LeftPanel/Continents/Antarctica` |
| 42 | RustButton | [0.0, 0.0] | engineui2_console_autocomplete | `EngineUI2_Console_CommandListEntry` |
| 42 | RustButton | [0.0, 24.0] | menuui2_popup_buttoncart | `turePack/List/UI_Settings_GestureDraggable (14)/Button_Store` |
| 42 | RustButton | [0.0, 0.0] | menuui2_store_skinitem | `MenuUI2_Store_General_SkinTile` |
| 40 | RustButton | [30.0, 0.0] | rustbutton.chatbarbuttons | `efab/Body/Bottom/Chat/GameUI.Hud.Chat/Input Bar/OpenMuteList` |
| 39 | RustInput | [-35.0, 14.0] | rustinput.normal | `itesContainer/UI.Dialog.ConveyorFilter.ItemIcon (6)/MaxInput` |
| 36 | RustButton | [24.0, 24.0] | own colours | `urePack/List/UI_Settings_GestureDraggable (12)/Button_Delete` |
| 35 | RustInput | [0.0, 0.0] | menuui2_store_searchbar | `t.prefab/TableContainer/Top Header/Right/EngineUI2_SearchBar` |

## Unity controls

Unity's colour tint: the colour is multiplied with the graphic.

| Used | Control | Size | Normal, hover, pressed, selected, disabled | Fade s | Example |
|---|---|---|---|---|---|
| 137 | Button | [0.0, 0.0] | - | None | `.prefab/Body/Bottom/Chat/GameUI.Hud.Chat/ChatPopup/AddToTeam` |
| 120 | Button | [0.0, 0.0] | `FFFFFF/0`, `FFFFFF/23.53`, `FFFFFF/15.69`, `FFFFFF/23.53`, `5E5E5E/16.08` | 0.0 | `ToFriend/Panel/Panel/FriendsList/Friends/SteamUserButton (9)` |
| 116 | Slider | [116.9, 10.0] | `FFFFFF`, `F5F5F5`, `C8C8C8`, `F5F5F5`, `C8C8C8/50.2` | 0.1 | `r/Slider/Handle Slide Area/Handle/PositiveModificationSlider` |
| 114 | Button | [28.0, 28.0] | `FFFFFF/52.55`, `F5F5F5`, `C8C8C8`, `F5F5F5`, `C8C8C8/50.2` | 0.1 | `/UI.Deathscreen.Respawn.Sleepingbag.Cluster (2)/DeleteButton` |
| 105 | Button | [240.0, 45.0] | `FFFFFF/0`, `F5F5F5`, `C8C8C8`, `F5F5F5`, `C8C8C8/0` | 0.1 | `Root/OpenRoot/UI.Deathscreen.Respawn.Sleepingbag.Cluster (2)` |
| 82 | Button | [64.0, 64.0] | `FFFFFF`, `F5F5F5`, `C8C8C8`, `F5F5F5`, `C8C8C8/50.2` | 0.1 | `tools/map/ui/ui.map.sleepingbag.prefab` |
| 60 | Button | [142.5, 20.0] | - | None | `/menuui2_chat.prefab/ChatWindow/Chat/ChatPopup/ViewInDiscord` |
| 60 | Toggle | [0.0, 0.0] | `FFFFFF`, `F5F5F5`, `C8C8C8`, `F5F5F5`, `C8C8C8/50.2` | 0.1 | `racklist/Column Container/Tracklist_Row_Alt (5)/toggle-music` |
| 59 | Toggle | [0.0, 0.0] | `FFFFFF`, `F5F5F5`, `C8C8C8`, `F5F5F5`, `C8C8C8/50.2` | 0.1 | `ure.prefab/Right/Container/BrushType/Body/ShapeSelection/OBB` |
| 54 | Dropdown | [57.0, 11.0] | - | None | `HealthBelowEvent/Event/MemoryOutputSlotDropDown` |
| 46 | Button | [20.0, 20.0] | `FFFFFF`, `F5F5F5`, `C8C8C8`, `F5F5F5`, `C8C8C8/50.2` | 0.1 | `arkerContainer/LeaderInterestPoints/UI.Map.TeamInterestPoint` |
| 30 | Button | [0.0, 0.0] | `FFFFFF`, `F5F5F5`, `C8C8C8`, `F5F5F5`, `C8C8C8/50.2` | 0.1 | `UI.Dialog.AssignToFriend/Panel/Panel/Panel/Cancel` |
| 27 | Button | [0.0, 0.0] | `FFFFFF`, `F5F5F5`, `C8C8C8`, `F5F5F5`, `C8C8C8/50.2` | 0.1 | `UI.Dialog.AssignToFriend/DialogBackground` |
| 27 | Scrollbar | [0.0, 0.0] | `FFFFFF`, `F5F5F5`, `C8C8C8`, `F5F5F5`, `C8C8C8/50.2` | 0.1 | `le_commandlist.prefab/TableContainer/Scroll/Scrollbar/Scroll` |
| 24 | Button | [270.0, 48.0] | `FFFFFF/0`, `FFFFFF/23.53`, `FFFFFF/15.69`, `FFFFFF/23.53`, `5E5E5E/16.08` | 0.0 | `indPlayer/SearchList/PlayerList/Players/SteamUserButton (19)` |
| 23 | TMP_InputField | [0.0, 0.0] | `FFFFFF`, `F5F5F5`, `C8C8C8`, `F5F5F5`, `C8C8C8/50.2` | 0.1 | `ayback.RecordShot/PreRecord/Middle/NameInput/Right/NameInput` |
| 22 | Button | [90.0, 0.0] | `FFFFFF`, `F5F5F5`, `C8C8C8`, `F5F5F5`, `C8C8C8/50.2` | 0.1 | `oven/lootpanel_oven.prefab/Controls/Panel/On/Switch Off` |
| 22 | Toggle | [32.0, 32.0] | `FFFFFF`, `F5F5F5`, `C8C8C8`, `F5F5F5`, `C8C8C8/50.2` | 0.1 | `.prefab/Right/Container/BrushType/Body/BuiltinPumpkin/Spray1` |
| 18 | Scrollbar | [0.0, 20.0] | `FFFFFF`, `F5F5F5`, `C8C8C8`, `F5F5F5`, `C8C8C8/50.2` | 0.1 | `g.rccomputer.prefab/Devices/Scroll View/Scrollbar Horizontal` |
| 17 | Button | [200.0, 48.0] | `FFFFFF`, `F5F5F5`, `C8C8C8`, `F5F5F5`, `C8C8C8/50.2` | 0.1 | `GameUI.Inventory/Inset/GameUI.Navigation/Layout/Clan` |

## Screens

The biggest screens and parts, with how many elements they have.

| Screen | Elements |
|---|---|
| `menu2/_pages/play/menuui2_play.prefab` | 19591 |
| `engine2/developertools/loadouts/engineui2_loadouts.prefab` | 7110 |
| `GameUI.Inventory` | 5063 |
| `menu2/_pages/settings/menuui2_settings.prefab` | 4721 |
| `GameUI.Hud` | 4355 |
| `UICanvas` | 2504 |
| `GameUI.Crafting` | 1409 |
| `GameUI.DeathScreen` | 1399 |
| `lootpanels/lootpanel.animal-storage.prefab` | 1350 |
| `lootpanels/lootpanel.toolcupboard.prefab` | 1336 |
| `lootpanels/lootpanel.apartment-upkeep.prefab` | 1336 |
| `lootpanels/lootpanel.locker.prefab` | 1325 |
| `lootpanels/lootpanel.locker_single.prefab` | 1325 |
| `dialogs/ui.dialog.techtree.prefab` | 1288 |
| `lootpanels/lootpanel.hitchtrough.prefab` | 1262 |
| `lootpanels/lootpanel.generic_resizable.prefab` | 1261 |
| `vehicles/mlrs/ui.dialog.mlrs.prefab` | 1225 |
| `vehicles/mlrs/ui.mlrsmainui.prefab` | 1224 |
| `dialogs/vending machine/ui.vendingadminmenu.prefab` | 1224 |
| `RootScaled` | 1216 |
| `lootpanels/lootpanel.player_corpse.prefab` | 1189 |
| `misc/marketplace/ui.dialog.marketterminal.prefab` | 1171 |
| `satellitecrash/ui/ui.dialog.satellitecontrol.prefab` | 1141 |
| `satellitecrash/ui/ui.satellitemapui.prefab` | 1111 |
| `lootpanels/lootpanel.reclaim.prefab` | 980 |
| `menu2/menuui2.prefab` | 973 |
| `lootpanels/lootpanel.generic_large.prefab` | 972 |
| `lootpanels/lootpanel.generic.prefab` | 834 |
| `lootpanels/lootpanel.powerplant_fuse.prefab` | 833 |
| `MonumentSignText` | 828 |
| `menu2/_pages/store/menuui2_store.prefab` | 798 |
| `lootpanels/lootpanel.rentableshopinventory.prefab` | 726 |
| `menu2/_pages/home/menuui2_home.prefab` | 702 |
| `lootpanels/lootpanel.vendingmachine.storage.prefab` | 696 |
| `dialogs/ui.dialog.tattoo.update.prefab` | 649 |
| `GameUI.ConversationScreen` | 648 |
| `menu2/_pages/home/menuui2_home_quickjoin.prefab` | 638 |
| `lootpanels/lootpanel.industrialcrafter.prefab` | 616 |
| `dialogs/ui.dialog.sign.update.neon.prefab` | 601 |
| `deployable/card table/ui/cardgameui.prefab` | 589 |
| `engine2/developertools/loadouts/engineui2_loadouts_loadoutbutton.prefab` | 587 |
| `EngineUI2_Loadouts_LoadoutButton` | 587 |
| `dialogs/ui.dialog.sign.update.prefab` | 585 |
| `lootpanels/lootpanel.shopfront.prefab` | 580 |
| `lootpanels/lootpanel.attackhelirockets.prefab` | 576 |
| `menu2/_pages/session/menuui2_session.prefab` | 556 |
| `deployable/pooltable/ui/pooltable.ui.dialog.prefab` | 542 |
| `menu2/_pages/steam inventory/menuui2_steaminventory.prefab` | 511 |
| `dialogs/ui.dialog.sign.update.pumpkin.prefab` | 507 |
| `engine2/netgraph/engineui.netgraph.prefab` | 458 |
| `menu2/_pages/play/menuui2_play_connectmodal.prefab` | 450 |
| `engine2/demo/engineui.demoplayback.prefab` | 437 |
| `dialogs/ui.dialog.muteplayer.prefab` | 424 |
| `GameUI.Clan` | 416 |
| `deployable/dartboard/ui/dartsgame.ui.prefab` | 408 |
| `WorldUI` | 401 |
| `lootpanels/lootpanel.vehicleediting.prefab` | 390 |
| `dialogs/ui.dialog.sign.update.sculpture.prefab` | 379 |
| `lootpanels/lootpanel.chickencoop.prefab` | 377 |
| `menu2/_pages/store/general/menuui2_store_general.prefab` | 354 |
| `deployable/playerioents/industrialconveyor/ui.dialog.conveyorfilter.prefab` | 354 |
| `menu2/_pages/store/dlc/_dlc/soundtrack/menuui2_store_dlc_soundtrack.prefab` | 336 |
| `MenuUI2_Store_DLC_Soundtrack` | 336 |
| `dialogs/ui.dialog.rccomputer.prefab` | 316 |
| `lootpanels/lootpanel.recycler.prefab` | 310 |
| `engine2/developertools/serveradmin/engineui2_serveradmin.prefab` | 290 |
| `lootpanels/lootpanel.mailboxcontents.prefab` | 282 |
| `lootpanels/lootpanel.genericsmall.prefab` | 270 |
| `menu2/_pages/loading screen/menuui2_loadingscreen.prefab` | 269 |
| `lootpanels/lootpanel.mannequin.prefab` | 259 |
| `lootpanels/lootpanel.dropboxcontents.prefab` | 258 |
| `dialogs/ui.dialog.reportplayer.prefab` | 253 |
| `voiceaudio/telephone/ui/phonedialler.prefab` | 245 |
| `menu2/_pages/play/menuui2_play_serverentry.prefab` | 230 |
| `MenuUI2_Play_ServerEntry` | 230 |
| `lootpanels/lootpanel.vehicleturret.prefab` | 230 |
| `menu2/_modals/premium/menuui2_modal_premium.prefab` | 229 |
| `lootpanels/lootpanel.biofuel.prefab` | 224 |
| `lootpanels/lootpanel.workbench_upgrades.prefab` | 216 |
| `lootpanels/lootpanel.engine.prefab` | 212 |

All 853 screens are in `sizes.json`.
