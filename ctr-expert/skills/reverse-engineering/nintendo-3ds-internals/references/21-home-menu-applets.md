# 3DS Home Menu and System Applets

## Home Menu

The Home Menu is the core 3DS process: it launches games/applications and hosts flows like the friends list. It is launched by NS and always runs in the background in 3DS-mode, except while other programID-high `00040030` applications (Internet Browser, Friend List, etc.) run. It keeps running while System Settings is open, but System Settings offers no direct return to Home Menu. If the process crashes/terminates, the system normally relaunches it; if that relaunch happens while Home Menu is active, Home Menu shows an error telling the user to manually reboot.

### System versions (CVer/NVer)

- Two update channels: **CUP** (Card Updates — data from an update partition on retail gamecards; core features only: Home Menu, Download Play, not System Transfer/Browser/StreetPass Mii Plaza/eShop) and **NUP** (Network Updates — downloaded from Nintendo's CDN; core + network features).
- Displayed version format: `<CVer Major>.<CVer Minor>.<CVer Micro>-<NUP Version><NUP Region>` (e.g. `2.1.0-2U` = CVer `2.1.0`, NUP `2U`). CUPs never update NVer; NUPs won't bump NVer unless network features actually update.
- CUPs are implemented by adding a System Update CFA to retail NCSD gamecard images; CUPs generally follow NUP releases.
- Example 4.5.0-6 → 4.5.0-10 title install order: Health and Safety Information, Nintendo 3DS Camera, eShop, System Transfer, Internet Browser, `0004009B00014102`, `0004009B00014202`, `0004009B00014302`, NVer, AGB_FIRM.

Version history (system version, release date, Home Menu title version where updated): `1.0.0-0` (Feb 26 2011, HM `0`), `1.1.0-1`, `2.0.0-2` (HM `1029`, eShop/browser/System Transfer), `2.1.0-3` (HM `2049`, Ridge Racer freeze fix), `2.1.0-4`, `2.2.0` (CUP-only, "join game" in Friend List), `3.0.0-5` (HM `4111`, 3D video recording, QR URLs, NZone 3D streaming), `3.0.0-6`, `3.1.0-6`, `4.0.0-7` (HM `5131`, folders added, game patching), `4.1.0-8` (no PIN needed for future updates), `4.2.0-9` (HM `6146`), `4.3.0-10`, `4.4.0-10`, `4.4.0-10C` (CHN-only, System Settings only), `4.5.0-10`, `5.0.0-11` (HM `7172`, homebrew blocked), `5.1.0-11`, `6.0.0-12 (-11U)` (HM `8198`, save-data backup), `6.1.0-12 (-11U)`, `6.1.0-12U` (USA-only, Jul 11 2013), `6.2.0-12` (StreetPass relay), `6.3.0-12`, `6.4.0-12` (KOR/TWN), `7.0.0-13` (HM `9230`), `7.1.0-14/15/16`, `7.2.0-17`, `8.0.0-18`, `8.1.0-18/19`, `8.1.0-0` (New3DS, Sep 26 2014), `8.1.0-19` (JPN-only stub New_3DS title added), `9.0.0-20` (HM `v11272`), `9.1.0-20J` (HM `v14336` JPN title), `9.2.0-20` … `11.17.0-50` (May 23 2023, final entry). Source table also tracks security-flaw fixes and 3DS-mode homebrew impact per version.

### Auto-boot

On load, NS-checks gamecard `ExeFS:/icon` for an auto-boot flag; if set, the cartridge app loads and Home Menu does not stay operational. Auto-booted software: no Activity Log usage history, bypasses Parental Controls, Forced Game Card Updates, and Initial 3DS Setup, has no friends-list presence, but is still region-locked (wrong region → "An Error has Occurred"; gamecard update-partition checks are skipped). Demos generally disable the home button (New Super Mario Bros 2 demo kept it plus an inactivity quit timer).

Key-combo auto-boot paths (checked after the gamecard flag, in order):

| Keys | Action |
|---|---|
| R, L, X | System Settings touchscreen calibration |
| R, L, Y | System Settings circle-pad calibration |

Only when the low u16 of config block `0x00110000` is zero (setup required): R+X+Y+A+B with a 3DS gamecard inserted launches the gamecard application (HOME there only shuts down); otherwise System Settings system setup launches.

### Region lockout

Region-lockout data lives in each title's ICN data. Six regions with own lockout: Japan, USA, Europe (incl. Nintendo Australia), China, Taiwan, Korea — plus an exempt value making a title region-free. The ICN region field is only checked when Home Menu itself launches a title (not via NS requests). Out-of-region titles are simply not shown (out-of-region SD titles briefly appear then disappear during SD processing); kiosk-style launches show "an error has occurred". A gamecard update-partition region mismatch (likely missing correct CVer title) yields "This Game Card cannnot be used". Identical main CXI across regions also means identical savedata keyY (except pre-`v2.2` games with different cardIDs).

### SpotPass usage

- System notifications: `https://a248.e.akamai.net/f/248/103046/10m/npdl.c.app.nintendowifi.net/p01/nsa/<regionID>/<filename>/<langcode>/<filename>` (`<filename>` = `bashoX`/`sysmsgX`, X=0-3; langcode = two-char config language code).
- `https://pls.c.shop.nintendowifi.net/pl/upload` — uploads Home Menu NAND shared extdata every 24 hours (purpose unknown).
- `https://npul.c.app.nintendowifi.net/p01/recv/<regionID>/<filename>` — uploads unknown extdata; filenames: `phu`, `tiu` (POST contains BOSS taskIDs, seems Nintendo titles only), `splu`, `sendmgn` (POST of Launcher.dat-origin data).
- Region IDs: JPN `gWr4JXxb2mKTG3lq`, NA `uuI82221UKkqmtbp`, EUR/Others `UrXSeurnxhPrq7AS`. Notification payload = header + icon + UTF-16 text + metadata.
- BOSS: 4 hard-coded NsDataIds `0x1`–`0x4` written to `bashotorya.dat` in one loop.

### VersionList

Startup loads `/versionList.dat` from NAND extdata `0xf000000e`; downloaded raw over HTTPS from `https://tagaya-ctr.cdn.nintendo.net/tagaya/versionlist` (retail) or `tagaya-dev-ctr.cdn.nintendo.net` (dev). Lists eShop title updates Home Menu uses to decide if the selected app needs updating; skipped entirely when offline/wifi disabled.

| Offset | Size | Description |
|---|---|---|
| 0x0 | 0x10 | First u32 normally `0x1`, rest zero |
| 0x10 | Filesize-0x10 | Title entries, 0x10 bytes each: u64 TitleID, u32 titleversion, u32 unknown (usually zero) |

### Error messages

`"An error has occured. Please save your data ... then restart the system"` — shown when a system applet (incl. Home Menu) crashes/terminates, and for system errors.

### Themes support

As of `11.0.0-33`, themes only supported on USA/EUR/JPN. CHN Home Menu last updated at v7.0; TWN has no theme settings menu; KOR has the code but it's unusable since extdataID `0x0` is used for theme extdata in non-JPN/USA/EUR regions (invalid).

### Launcher.dat (NAND System_SaveData)

| Offset | Size | Description |
|---|---|---|
| 0x0 | 0x1 | Format version |
| 0x2 | 0x2 | u16 cart launcher position |
| 0x8 | 0xB40 | 360 u64 NAND titleIDs (unused = `~0`); main-screen icons |
| 0xB51 | 0x1 | u8 rows-1 (range 0..5) |
| 0xB5C | 0x2 | u16 cursor position |
| 0xB5E | 0x2 | u16 horizontal scroll level (÷rows = hidden columns) |
| 0xD80 | 0x2/0x4 | u16/u32 next folder number (starts at 1) |
| 0xD9A | 0x2D0 | 360 s16 icon positions (linear index; format v4.0.0-X) |
| 0x106A | 0x168 | 360 s8 folder IDs (-1 = not in folder, else outbuf+0xB40+60 icons*s8val; range -1..59) |
| 0x11DC | 0x78 | 60 s16 folder positions (-1 = deleted/unused) |
| 0x1434 | 0x3C | 60 u8 rows per folder (default 2) |
| 0x1470 | 0x78 | 60 u16 cursor per folder (default 0) |
| 0x14E8 | 0x78 | 60 u16 scroll level per folder (default 0) |
| 0x1560 | 0x7F8 | 60 folder names, UTF-16, 0x22 bytes each (0x11 chars, not NULL-terminated) |
| 0x1D58 | 0xF0 | 60 u32 counts per folder |

### SD ExtData (Home Menu)

Tree since `2.0.0-X`: `root/{icon, boss, user/{SaveData.dat, Cache.dat, CacheD.dat}}`. `icon` = stub, always image `00000002`, 0x4 bytes. `SaveData.dat` = image `00000003`, 0x2cb0 bytes (0x2da0 from `4.0.0-7`). `Cache.dat` = image `00000004`, 0x1688 bytes. `CacheD.dat` = image `00000005`, 0x4cfe00 bytes. Cache holds up to 360 icons for all Home Menu apps incl. DSi NAND titles and DS(i) cartridges (DS(i) icon data same 0x36c0 size, format unknown). Cache.dat: 8-byte header (first byte = format version), then 16-byte entries (u64 LE TitleID + 2 unknown u32s); unused entries have TitleID `0xff`-filled. CacheD.dat: concatenated icons, first at 0x0.

SaveData.dat layout: 0x0 format version u8; 0x8 `0xB40` 360 u64 SD titleIDs; 0xB48 `0x168` s8 0/1 array (360); 0xCB0 `0x2D0` s16 icon array (v2); 0xF80 `0x168` s8 icon array (v2); 0x13b8 `0x8` regular theme entry; 0x13c0 `0x50` array of 10 theme entries for shuffle; 0x141b u8 flag 0=one theme, 1=shuffle. Theme entry (8 bytes): u32 theme index (DLC content-index or built-in array index), u8 normally-zero low 8 bits of source DLC titleID, u8 theme type 0..5 (0=none, 1=built-in Home Menu RomFS, 2=SD cache/content archive, 3–5=?), 2 normally-zero bytes. Validity: type 1 → index <9; type 2 → index non-zero and u8@0x4 <10. Theme types ≥2 handled identically by the loader, but AM DLC code only runs for type 2 (after an unknown Home Menu state flag check).

Format versions: `0` = 0x2CB0 (2.0.0-X), `2` = 0x2DA0 (4.0.0-X), `3` = 0x2DA0 (9.0.0-X), `4` = 0x2DA0 (9.3.0-X; latest as of v10.6–v11.0). Resize bug: FSFile:SetSize fails on extdata (error ignored, result `0xE0E046C1`), so filesize never grows from an older format unless extdata is deleted manually.

### Theme SD ExtData (9.0.0-20)

`user/{ThemeManage.bin, BodyCache.bin, BgmCache.bin, nsalist}`:

| File | Size | Image ID | Notes |
|---|---|---|---|
| ThemeManage.bin | 0x800 (must match) | 00000003 | Loaded at startup |
| BodyCache.bin | 0x150000 (must match) | 00000004 | Cached `body_LZ.bin`; all-zero if no theme |
| BgmCache.bin | 0x337000 (must match) | 00000005 | Cached `bgm.bcstm`; all-zero if no theme |
| nsalist | — | 00000007 | DLC theme IDs+prices via SpotPass |

Since `9.3.0-X`, shuffle files: `theme:/ThemeManage.bin`, `theme:/BgmCache_%02d.bin`, `theme:/BodyCache_rd.bin`. ThemeManage.bin: u32@0x0 normally `0x1`; u32@0x8 = cached body_LZ.bin size; u32@0xC = cached bgm.bcstm size; u32@0x18 = DLC content-index when selected; u32@0x1C usually `0x200` when cache used; rest zero (total 0x800).

### Badge SD ExtData (9.0.0-20)

`user/{BadgeData.dat (0xF4DF80), BadgeMngFile.dat (0xD4A8, size must match)}`. BadgeData.dat: 100×16×0x8A UTF-16 set titles @0x0; 1000×16×0x8A badge titles @0x35E80; 100×0x2000 tiled RGB565 64x64 set icons @0x250F80; 1000×0x2800 64x64 RGB565+A4 icons @0x318F80; 1000×0xA00 32x32 RGB565+A4 icons @0xCDCF80.

BadgeMngFile.dat: u32@0 must be 0; counts: badge sets @0x4, unique badges @0x8, placed @0xC; selected set @0x10 (`0xFFFFFFFF` = All Badges); selected column @0x14; total badges @0x18; NNID @0x1C; used badge slots bitmask @0x358 (0x80); used set slots @0x3D8 (0x10); 1000×0x28 BadgeInfo @0x3E8; 100×0x30 BadgeSetInfo @0xA028; 360×0x18 BadgeLayoutSlot @0xB2E8. BadgeIdentifier: u32 unknown, u32 Badge ID, u32 Badge Set ID, u16 Badge Index, u16 Sub ID (multi-part). BadgeInfo: identifier + u16 Number Placed + u16 Quantity + u32 unknown + u64[2] shortcut TitleID. BadgeSetInfo: set identifier (u32s usually `0xFFFFFFFF`,`0xFFFFFFFF`,`0x0`,`0x2710`) + Set ID, Set Index, unique/total counts, start index. BadgeLayoutSlot: identifier + u32 Position + u32 Folder (`0xF0FF` = folder icon, `0xFFFFFFFF` = none).

### Theme layout SD ExtData (9.6.0-24)

`user/MngFile.dat`, size must be `0x004D1280`, image `00000003`. u32@0 must be 0; 8×u8 slot-set flags @0x4; layout entries (each `0x2558` copy of System_SaveData Launcher.dat + `0xAA8` padding) from 0xC; SaveData.dat entries (0x2DA0×8) @0x18010; BadgeMngFile entries (0xD4A8×8) @0x2ED10; top-screen 400x240 and bottom-screen 320x240 screenshots (BGR8 tiled, rotated 90°, 256px wide with 16 black cols) @0x99280/0x2F1280. Accessed only from the layout-settings menu.

### Jump parameters (APT:JumpToHomeMenu)

Command header: magic `"ASHP"` (0x0, 0x4) + u8 Command ID (0x4); padded so extra arguments start at 0x8 (else 5 bytes total).

| ID | Action | Extra args |
|---|---|---|
| 0x0 | Does nothing | None |
| 0x1 | Open Instruction Manual | None |
| 0x2 | Download Theme from Theme Shop | 4-byte ID (total 0xC): ÷1000000 = titleID variation, remainder = DLC content index; ID 0 breaks shop, invalid ID returns to home after DLC init |
| 0x3 | Open Badge Picker | None |

### Startup sequence (9.4.0-21, condensed)

srv handles for `ns:s`, `ptm:sysm`, `cfg:s`; `CfgS:SecureInfoGetByte101` + `CfgS:GetLocalFriendCodeSeed` (errors → `ERR:Throw`); `Cfg:GetSystemModel`; language/CountryInfo via `CfgS:GetConfigInfoBlk2` + `Cfg:SecureInfoGetRegion`; fs:USER init, CXI RomFS mount, `FSUSER:GetPriority`; APT init; NAND shared extdata `0xe0000000` open attempt (normally fails); AM `0x00130040` (input u8 0x0); `hid:SPVR`; `PTMSYSM:GetShellStatus`; `FSUSER:GetCardType` + gamecard programID → `ExeFS:/icon` auto-boot flag check, setup-required flag; RomFS messages `/message/<Region>_<Language>/menu_msbt_LZ.bin`, `RI_mstl_LZ.bin`, `/message_hud/.../hud_msbt_LZ.bin`, `RI_mstl_LZ.bin`; `APT:GetSharedFont`; `/font/Hud_JP.bcfnt`; cfg blkID `0x50005`; GPU shaders, DSP, GSP init; `APT:GetCaptureInfo`; `PTMSYSM:GetSoftwareClosedFlag`/`ClearSoftwareClosedFlag`; System_SaveData `/Launcher.dat` read (0x2490); `/country.bin` from USA CFA title `0004009B00013302`; NS CFA `/ctr_backup_black_list` (0x10 first, then rest); NGWord CFA `/version.dat` (0x4) + cfg `0x000A0000`; NAND extdata `0xf0000001/2/9/0xb/0xc/0xd`; extdata `0xf000000b`: `/ubll.lst` (0x2ee0), `/CFL_DB.dat` (single 0xe4c0 read), `/CFL_OldDB.dat` (open+close), `/gamecoin.dat` (0x14, CreateFile-then-RW, PTM:GetTotalStepCount, write back); `boss:P` init + `srv_Subscribe`, `FS:IsSdmcDetected`/`IsSdmcWritable`, cfg `0x000D0000`, `boss:P` `0x4010082`; `news:s`, `cecd:s`, `frd:a`; `bashotorya.dat`/`bashotorya2.dat` create attempts; SD extdata (badge/SD/theme); `/SaveData.dat` 0x2da0, `/Cache.dat` 0x1688, `/CacheD.dat` 0x36c0 (gamecard icon; AM `0x10070102`, `0x30084`); AM `0x10050084`, `0x10020104`; `/BodyCache.bin` 0x150000, `/ThemeManage.bin` (0x8 read of 0x800 file), `/BgmCache.bin` on demand; `boss:P` `0x04500102` ("thmtop"), `0x04040080` (gamecard programID), `0x000E0000`, `0x00160082`; `AM:GetTitleIDList` SD maxTIDs `0x1c00`, NAND `0x1c00`; `PTM:GetStepHistory`; `ac:u` + `ACU:SetClientVersion`, ACU `0x002F0004`; `AM:GetTitleIDList3` NAND `0x2000`; `AM:ListTitles` (promotional-video title) + its `ExeFS:/icon`; Launcher.dat write 0x2490 + `AM:ReloadDBS` + AM `0x00130040` (input 0x1); cfg `0x000E0000` u8; `act:u` + ACTU `0x00010084`/`0x000600C2`; `nim:u` + NIMU `0x000F0042`/`0x00170042`/`0x00150000`/`0x00050000`; `FS:GetSpecialContentIndex`, MICU init; `ACU:GetWifiStatus`; extdata `0xf000000b` `/idb.dat` (write 0x2008, size 0x6d4000) and `/idbt.dat` (write 0x2008); `news:s` with `APT:PrepareToStartNewestHomeMenu`, `NIMU:GetState`, `NDMU:OverrideDefaultDaemons` (0xF), `NDMU:QueryExclusiveMode`, `CECDS` `0x000E0000`; extdata `0xf000000e` `/versionList.dat`; `boss:P` `0x00200082` ("mmVerDl"); on termination another 0x2490-byte Launcher.dat write.

**Hardware reboot**: startup calls `APT:PrepareToStartNewestHomeMenu` (NS normally returns `0xC8A0CFFC`); if no error, Home Menu triggers `APT:StartNewestHomeMenu` hardware reboot — when configmem SYSCOREVER ≠ FIRM_SYSCOREVER, or APPMEMTYPE doesn't match the model default (e.g. New3DS NATIVE_FIRM with Old3DS titles).

**Crashed apps**: returning from an app that didn't shut down properly, PTM writes to PTM system savedata, then the system terminates and restarts Home Menu.

## Home Menu/Themes

Formats for Home Menu DLC theme content.

### Control content (content-index 0)

RomFS: `MetaDataContentHeader.bin` (theme/language counts), `ContentInfoArchive_<region>_<lang>.bin` (all DLC under the title; US langs: `en`, `es`, `fr`, `pt`), `icons/<decimal_id>.icn` (raw 48x48 tiled RGB565, no header).

MetaDataContentHeader.bin (LE): u32@0x0 version always `0x1`; u32@0x4 enabled themes; u32@0x8 total themes; u32@0xC observed `0x300030`; u32@0x10 magic `0xDEADBEEF`; per-region u16 target region from 0x14 (JPN), 0x18 (US)...; per-region u16 primary language (0x0 JPN, 0x1 US/EU); u32@0x30 ContentInfoArchive language count; then region/lang u16 pairs.

ContentInfoArchive: 0x08 header (u32 version `0x1`, u32 entry count); entries 0xC8: 0x40 title text, 0x80 description, u32 content index, u32 enabled (0x0/0x1). First entry is dummy text, content index 0 (invalid), disabled.

### Theme content

RomFS: `bgm.bcstm` (BGM) + `body_LZ.bin` (LZ11-compressed graphics + optional CWAVs).

Decompressed body_LZ.bin header (offsets 0x0–0xC0): u32 version must be 1; u8@0x5 enables `bgm.bcstm` if non-zero; u32@0xC top-screen draw type <4 (0=none, 1=solid color, 2=solid color + textured squares, 3=texture); u32@0x10 top frame type when draw-type 3 (0=texture1 regular scroll, 1=texture0 no scroll, 3=texture1 slow); u32@0x14 top solid-color offset (5 or 7 bytes: RGB bg, gradient 0–255, square opacity); u32@0x18/0x1C top texture offsets (texture5 required, texture6 optional for draw-type 2); u32@0x20 bottom draw type <4 (2 invalid); u32@0x24 bottom frame type (0=texture4 regular, 1=texture2 none, 2=texture3 flipbook 0>1>2>0, 3=texture4 slow, 4=texture3 flipbook 0>1>2>1>0); u32@0x28 bottom texture offset; then optional blocks gated by "must be <2, 1=enabled" u32 flags: cursor colors (0xC block: border, main, unknown, expanded glow), 3D folder model colors, texture7/8 offsets, cart/folder icon colors (0xD), texture9/10, arrow-button colors (0xD), arrow colors (0x9: edge/unpressed/pressed), open-button block (0x20: bg pressed/unpressed/border + text shadow/unpressed/pressed), close-button block (same layout), zoomed game-icon label block (0xD: bg, unknown×7, text), bottom icon-area colors (solid-color draw type), bottom outer area (0x9), folder background (0xD + RGBA8888 glow), folder back-arrow (0x20), resize/settings buttons (0x15, seven RGB888), camera-overlay colors (0xC: bg + text), demo-remaining message colors (0x6: bg + text). Then u32@0xB8 audio-section enable, u32@0xBC audio size ≤`0x2DC00`, u32@0xC0 audio offset. Filesize aligned to 0x10, ≥0xC4; first data block normally at 0xD0.

### Frame types / textures

FrameType 2: animated on pointer move, three 320x240 sections, order 0>1>2. FrameType 4: same, order 0>1>2>1.

| ID | Format | Display | Data | Use |
|---|---|---|---|---|
| 0 | Tiled RGB565 | 412x240 | 512x256 | Top screen, no scroll |
| 1 | Tiled RGB565 | 1008x240 | 1024x256 | Top screen, scrolling |
| 2 | Tiled RGB565 | 320x240 | 512x256 | Bottom, no scroll |
| 3 | Tiled RGB565 | 960x240 | 1024x256 | Bottom, flipbook (3×320x240) |
| 4 | Tiled RGB565 | 1008x240 | 1024x256 | Bottom, scrolling |
| 5 | Tiled A8 | 64x64 | 64x64 | Top draw-type 2 moving pattern (rotated 90°) |
| 6 | Tiled A8 | 64x64 | 64x64 | Top draw-type 2 still pattern (rotated 90°) |
| 7 | Tiled BGR888 | 74x64 | 128x64 | Folders |
| 8 | Tiled BGR888 | 82x64 | 128x64 | Open folders |
| 9 | Tiled BGR888 | 36x72 | 64x128 | 48x48 icon borders |
| 10 | Tiled BGR888 | 25x50 | 32x64 | 24x24 icon borders |

### Audio data section

Each `.cwav` has an 8-byte header before the `cwav` magic: bytes 1-2 = distance to next entry (= cwav filesize), bytes 3-4 zero, byte 5 = volume (0-100), last 3 zero. Entry structure: Y=`0x10` extra block (CWAV 6) + u32 CWAV size + u32 unknown + X=`0x2C` extra block (CWAV 4) + CWAV data. CWAV usage: 0 cursor movement, 1 app launch, 2 certain buttons, 3 cancel buttons, 4 cursor at screen edge, 5 screen-worth icon move, 6 folder buttons.

Built-in themes: `Home Menu RomFS:/theme/<Color>_LZ.bin`, same format as DLC `body_LZ.bin`.

## Menu Home

French-language variant of the Home Menu page. Describes Home Menu as the 3DS hub (launches games/channels, organizes contacts/settings), launched first, keeps working during 3DS games but not in DS/Dsi mode or with Settings open. Its version table lists per-region Home Menu title versions: `1.0.0-0` = 432 (JPN/USA/EUR, Feb 26 2011), `1.1.0-1` = 1472 (added "Vidéo 3D" title), `2.0.0-2` = 2516 (eShop, web browser, System Transfer, DsiWare management, automatic updates), `2.1.0-1` (cartridge update compiled from 2.0.0-2: stub browser, no eShop), `2.1.0-3` = 3553 (Ridge Racer fix), `2.1.0-4`, `2.2.0-4` (Friend List layout, Mario 3D Land JPN cartridge), `3.0.0-5` = 5647 (3D video recording, Mii Plaza, title transfer, QR URL scanning, NZone 3D streaming), `3.0.0-6` = 5647 (Home Menu itself not updated).

## Notifications

Applet for viewing SpotPass/StreetPass notifications. LED: green = new StreetPass, blue = new SpotPass. HOME Menu icon shows a green dot (unread StreetPass) or blue dot (unread SpotPass). Main screen: unread count on upper screen; lower screen lists notification titles/icons with unread markers.

Specification limits:

- Title: max 31 characters per line; font can shrink up to 20%; overflow characters not shown.
- Body: up to 3000 UTF-16LE characters including NULL terminator; LF only for newlines.
- Attachments (optional): URL max 1024 UTF-8 characters (body = 3000 UTF-16 chars minus URL); image 400×240 pixels, JPEG or MPO, 50KB max.

## Activity Log

Stock app showing step-counter and gaming statistics. Opening screen: total steps and total titles used. Two sections:

- **Daily Records** — graph view: per-hour steps and play time (groupable into larger units, underlying data hourly), plus most popular title for the period; list view: per-title play times.
- **Software Library** — tracks used applications, upper limit 112 apps; shows total usage time, launch count, first/last launch, mean usage time; charts submode sorts by any statistic.

## ErrDisp

System process displaying error screens ("an error has occurred, the system needs shutdown"), register dumps for exceptions, and fatal-error info (black-screen errors on retail; dev info on development units). Register dump/fatal info can be written to `nandrw/sys/native.log`; on retail, ErrDisp is only notified of user-land exceptions on dev/debug units, so retail native.log holds fatal errors only. Since `5.0.0-11`, no native.log writes except error-type value 5 with passing errorinfo checks (normally unused). Bottom screen shows the error screen even on dev units; top screen shows dev error info only when ENVINFO bit0 is clear (dev 3DS). ErrDisp "returns" to Home Menu via `NSS:RebootSystem`, triggering a hardware system reboot.

Error port `err:f` commands:

| Command | Description |
|---|---|
| 0x00010800 | Throw |
| 0x00020042 | SetUserString |

## Friend List

System applet to register and view friends. Mutual friends show: offline/online status, game being played, personal status message. Requires an existing Personal Mii; Parental Controls can restrict adding friends.

Friend cards: first-time setup generates a personal card showing Personal Mii, favorite software, and friend code. Supported apps can add status comments, presence, and join-in. Presence notifies friends of online status, last time online, and current game (status shown via Mii or "Online" text; offline friends show last-online time, text disappears after >10 days online). Join-in notifies friends they can play with the user and lets them join gameplay.

## Health and Safety Information

Built-in stock app pre-installed on all 3DSs, warning about health risks (e.g. seizures). Two sections: "Important Info" (discourages CFW installation) and "Health and Safety" (device/3D health risks). Any homebrew app (like FBI) can be injected via GodMode9 as long as it is not bigger than the original H&S app.

## Camera Applet

Launched by the Home Menu with the L and R buttons; accesses both outer and inner cameras. Doubles as a QR code scanner that opens the web browser with the QR code's link. The SD card can be safely removed and reinserted while it is open.

## Extrapad Applet

Library applet used for calibrating the Circle Pad Pro. Requires no APT input and writes no output to the APT:SendParameter buffer; unknown whether it uses shared memory.