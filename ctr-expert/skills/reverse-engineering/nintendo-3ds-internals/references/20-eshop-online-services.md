# 3DS eShop, Nintendo Zone, Amiibo and Online Apps

## EShop

- The Nintendo 3DS eShop was added in the June 2011 update for JP/EUR/USA; it delivers Virtual Console games, 3D Classics, DSiware, screenshots and 3D trailers.
- On load it calls `NIMS:CheckSysupdateAvailableSOAP`; if a system update's title installs need finalizing, eShop shows the "system update is available" message.
- It uses `AMNet:FinishInstallToMedia` to finalize SD title installs (if the whole title downloads while eShop runs) and to finalize system-title installs from system updates.

### eShop QR Codes

- QR strings are plain text/URL, starting `ESHOP://` followed by a decimal eShop content link ID, then optional dot-delimited special data. Valid strings must begin `ESHOP://5` with the first ID all decimal.
- Examples (QR string → Title ID):

| QR Code | Region | Title | Title ID |
|---|---|---|---|
| `ESHOP://50010000000201.PEAALL000000` | EUR | nintendogs + cats: Golden Retriever & New Friends | `0004000000030C00` |
| `ESHOP://50010000007463.J00101Z00061` | JPN | Pushmo | `0004000000068D00` |
| `ESHOP://50010000007870.PEAALL000000` | EUR | Crush 3D | `0004000000040400` |
| `ESHOP://50010000008009.PEAALL000000` | EUR | Resident Evil Revelations | `000400000005EE00` |
| `ESHOP://50010000008561` | USA | Swapnote | `0004000000051700` |
| `ESHOP://50010000008647.J00101Z00096` | JPN | Metal Gear Solid Snake Eater 3D | `000400000007A000` |
| `ESHOP://50010000008782.PEAALL000000` | EUR | Metal Gear Solid Snake Eater 3D | `0004000000082400` |
| `ESHOP://50010000009084.J00101Z00121` | JPN | Hatsune Miku And Future Stars: Project Mirai | `0004000000048000` |
| `ESHOP://50010000009261` | USA | Dillon's Rolling Western | `000400000007C400` |
| `ESHOP://50010000009575.PEAALL000000` | EUR | Kid Icarus: Of Myths And Monsters (Virtual Console) | `0004000000069500` |
| `ESHOP://50010000009846` | USA | Ketzal's Corridors | `0004000000083800` |
| `ESHOP://50010000010434` | USA | New Super Mario Bros. 2 Trailer | — |
| `ESHOP://50010000014732.J00101Z00407` | JPN | Chain Blaster | `00040000000DCC00` |

- (Full source list also includes JPN entries `0004000000078100` Rhythm Kaitou R, `0004000000053B00` Biohazard Revelations, `0004000000051600` Itsu no Ma ni Koukan Nikki, `0004000000078200` Theatrythm Final Fantasy, `000400000006DA00` Rhythm Thief, `0004000000077E00` Denpa Ningen no RPG, `0004000000059B00` The Rolling Western, `0004000000092E00`/`0004000000092F00` Kingdom Hearts 3D / Dragon Quest Monsters Nintendo Direct videos.)
- JP "Photos with Super Mario" QR uses a longer string: `ESHOP://50010000013120.J00108Z00001.CD588EAE95A3A68D15C647DA2AC0945FD88F70AB8A31149E51C4B05FB927B0B8`.
- JP QR codes fetchable via `http://www.nintendo.co.jp/3ds/eshop/qrCode.html?<serial>` (e.g. `?JCAJ` for Pushmo); Google Chart API can render them.

### NS eShop application parameters

- A `0x1C`-byte structure in the `0x300`-byte buffer of `APT:StartApplication` app params:

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x4` | Unknown, usually `0x3` |
| `0x4` | `0x4` | Unknown, usually `0x0` |
| `0x8` | `0x8` | u64 binary eShop content ID (QR first string, binary form) |
| `0x10` | `0x10` | Last QR-code string (if any), no NUL-termination |

### ExtData

- eShop ExtData FS: `root/icon`, `root/boss/TIGER100.tmp`, `root/user`. `icon` duplicates ExeFS image `00000002` (`0x36C0` bytes, FW `2.0.0-2`); `TIGER100.tmp` is image `00000003` (`0xCE47` bytes, varies).
- Music pulled from static region-specific BOSS URLs: `https://a248.e.akamai.net/f/248/103046/10m/npdl.c.app.nintendowifi.net/p01/nsa/CtfKXACbUPl8s7lk/BGM1/<region>_BGM1` (`BGM2` exists, unused). XML header + raw AAC stream (ADTS-rebuildable with FFmpeg). Home Menu Theme Shop BGM uses nearly the same format.

### URLs / servers

- eShop HTTPS domains: `cp3s-auth.c.shop.nintendowifi.net`, `a248.e.akamai.net`, `ninja.ctr.shop.nintendo.net`, `samurai.ctr.shop.nintendo.net`, `ccif.ctr.shop.nintendo.net`, `eou.c.shop.nintendowifi.net`; NIM uses `nus.c.shop.nintendowifi.net`, `ecs.c.shop.nintendowifi.net`, `cas.c.shop.nintendowifi.net`. ninja+samurai hold the bulk of eShop info. JSON returned only with header `Accept: application/json`.
- Common params: `shop_id` (1=3DS, 2=Wii U, 3=img-eshop imageserver, 4 adds VC/updates; default 2), `lang` (ISO 639-1, e.g. `en` for US), `_type` (apparently unused; servers always return XML).
- samurai paths: `/samurai/ws/region/contents` (filters `genre[]`, `publisher[]`, `price_min`, `price_max`, `video_format=moflex`, `freeword`, `limit`, `offset`, `sort=new|popular|score`, `release_date_before/after`), `/titles`, `/title/<content id>`, `/title/<content id>/aocs` (DLC+prices), `/demo/<content id>`, `/movies`, `/movie/<content id>`, `/news`, `/telops` (requires `shop_id`), `/directories`, `/directory/<id>` and `/directory/~<string>`, `/genres`, `/publishers`, `/platforms`, `/languages`.
- ninja paths: `/ninja/ws/region/title/<content id>/ec_info` (title id, content size, 9.6 crypto seed), `/ninja/ws/titles/id_pair` (title_id↔content id), `/ninja/ws/region/tax_locations` (`postal_code`), `/ninja/ws/service_hosts` (`country`, `shop_id`), `/ninja/ws/country/region`, `/ninja/ws/country/region/replenish_amounts`. Auth via `act:u` sysmodule / OAuth2.
- Trusted RootCAs (RootCertChain): CertID `0x3`, `0x6`, `0x7`, `0x8`, `0x9`, `0xA`.
- Nov 2, 2015 maintenance removed `%s/samurai/ws/%s/title/%llu/other_purchased?...`, breaking pre-v10.0 eShop app-pages. URL churn between 9.7.0-25 and 10.0.0-27 includes `ninja .../titles/online_prices`, `ninja .../coupon/!check`, `ninja .../my/owned_coupons`, `ninja .../my/parental_control/!put`, `ninja .../title/%llu/prepurchase_info`, `samurai .../coupon/%llu/titles`, `ninja .../my/auto_billing/plans`, `ninja .../my/auto_billing/%014llu/!cancel`, `samurai/movie/%s/%s/%014llu/moflex`.

### New3DS / TitleID checks

- `CheckNew3DS` only grays out download buttons for New3DS-only titles on Old3DS (patching retval=0 grays the button).
- Old3DS-account download of a New3DS-only title: ninja `prepurchase_info` returns HTTP 400, JSON error `{"error":{"code":"3156","message":"This product cannot be purchased\nor redeemed for use on this system...."}}`.
- System eShop code contains TitleID checks for "Pokémon Omega Ruby" (UI-related, purpose unknown).

## Nintendo Zone

- Successor to DS Download Stations: retailer-exclusive content, videos, screenshots; demos downloadable from Feb 6, 2012, pulled from eShop servers, region-locked. NZone title is stored on NAND (originally hidden until first beacon detection; later always accessible). 3DS only detects NZone when not already Internet-connected; beacon payload cached until disconnect.
- NZone app uses the HTTP service (not socket/SSL services like the Internet Browser). 3D videos via HTML `<media>` tags with `mediatype="3D"`/`"2D"`, Mobiclip `.moflex`, magic `0xabaa324c` (little-endian).
- Immediately calls `NIMS:CheckSysupdateAvailableSOAP` on AP connect; "Cancel" stops wifi use.
- User-agent `NintendoZoneViewer/3.1`. `dsdl.*` HTTPS servers get DSi-like URL params (console-type/`ver` differ) plus duplicate headers; `zonebnr` server needs extra headers, first `ZoneUserID` = 16 hex digits (8 bytes binary).
- 3DS-only beacon encryption field changes; DSi won't detect 3DS-style beacons, but 3DS can use DS(i) beacons if the NZone title is already enabled (icon won't blink). 3DS NZone is not region-locked.

### Beacon payload format (offsets)

| Offset | Size | Description |
|---|---|---|
| `0x00` | 32 | AP SSID |
| `0x20` | 10 | ApNum, structure `RSSCCTTLLL`: R=region (0 JPN, 1 USA, 2/3 EUR, 4 KOR, 5 CHN), SS=ServiceID, CC=country, TT=state, LLL=locationID (non-JPN always 0) |
| `0x2a` | 2 | u16, always 1 in dumps, unused |
| `0x2c` | 24 | ServiceName (UTF-16 or ASCII) |
| `0x44` | 32 | AP crypto key |
| `0x64` | 1 | Unknown; varies on 3DS, `0x0` on DS(i) |
| `0x65` | 1 | AP crypto key type: 0 Open, 1 WEP-64, 2 WEP-128, 3 WEP-152, 4 WPA-PSK (TKIP), 5 WPA2-PSK (TKIP), 6 WPA-PSK (AES), 7 WPA2-PSK (AES) |
| `0x66` | 1 | bit0 DS(i) NZone, bit1 friend list/online gaming, bit4 3DS NZone Viewer, bit7 blocks eShop |
| `0x67` | 1 | bit0 blocks Internet browser |
| `0x6c` | 2 | Seems always `0x428` |
| `0x6e` | 2 | CRC16 over payload (initval 0) |

### Wi-Fi hotspots

- Loaded by AC system applet from `conf:/hotspot.conf` (`000400DB00010502` CFA archive); CSV, LF newlines, max 100 hotspots (v1024 lists 52). Some fields Base64-encoded with `*` padding instead of `=`.
- Records: `Interval` (decimal, usually `20`), `ServiceName`, `Url`, `Ssid`, `SecurityKey`, `SecurityMode`, `ApNum`, flags `IsVendorIE`, `IsBackground`, `IsBrowser`, `IsShop`, `IsGame`, `IsSetToFW`, `IsZone` (newer versions). `IsBrowser`/`IsShop`/`IsGame` may gate browser/eShop/online multiplayer.
- Sample SSIDs: `wifine` (JPN), `NintendoSpotPass1`/`NintendoSpotPass2` (EUR), `attwifi` (USA AT&T), `SIMON WiFi`, `noasp01`/`noasp02` (NOA events), `Telekom`/`Telekom_ICE` (DE), many Italian `Guglielmo` SSIDs, `KPN` (NL), French `*_by_METEOR` set, `Telefonica` (ES), `GOWEXWiFi` et al. (ES), `PT-WIFI`, `FON_ZON_FREE_INTERNET`, `WiFi Zone - The Cloud`/`Mycloth`-style GB entries, `FREESPOT`/`TSUTAYA` (JPN), `Wayport_Access`, `Boingo Hotspot`, `ibahn`, `BELLWIFI@MCDONALDS`, `free-hotspot.com`, and `Bestbuy` (WPA2-PSK, after v1024).
- Beacon-only hotspots: `noasp03` (USA, GDC event), `BestBuy` (USA), `7SPOT` (JPN 7-11).
- Self-hosting notes: any router can spoof a Zone; encryption breaks 3DS NZone (use MAC filtering instead); regions without NZone (e.g. Australia) redirect elsewhere.

## 3DS Virtual Console

- Types: NES/GB/GBC, SNES, GameGear, GBA VC. All run on emulators except GBA VC (AGB_FIRM).

### NES/GB/GBC VC

- Emulator app + VC ROM in NCCH RomFS. One emulator supports all three platforms; NES releases get a red menu, controller switching, B-instead-of-menu X mapping, optional Download Play support, and unused multi-rom support; GB versions get a green theme and optional 3D border. Early builds (Ambassador NES) lacked savestates.
- Pokémon emulator removes savestates for a Link Cable "implementation" hooking network functions per patch files.
- GBA support exists here but is slow (pre-AGB_FIRM). NES ROMs use the `TNES` header (unlike Wii VC).
- RomFS: `rom:/rom/` (ROM files; filename chosen by directory read), `rom:/shaders/` (`.shbin`, `.csdr`, `.obj`), `rom:/VCM/` (graphics/audio/text), `rom:/agb.bin` (GBA BIOS), `rom:/buildtime.txt`, `rom:/config.ini`, `rom:/<rom_name>.patch`, `rom:/shader.shbin`.
- Savedata: `rsm1.dat` (restore-point), `rsm2.dat` (current savestate), `sav.dat` (real ROM save), `SecureValue` (Anti Savegame Restore random; no emulator implements both savestates and SecureValue). Overwriting `sav.dat` with `0xFF` has no effect.

### SNES VC (New 3DS exclusive)

- RomFS: `ErrorMessage/`, `shader/`, `VCM/`, `caravel.bcsar` (audio), `ctrl_change.arc`, `data.bin`, `ErrorMessage.arc`, `KTR-XXXX.icn` (game SMDH copy), `shader.shbin`, `nnfont_RectDrawerShader.shbin`, `VCM.arc`.
- `data.bin` header (little-endian): `0x00` always `0x00000100`; `0x04` file size; `0x08` `0x30`; `0x0C` `0x50`; `0x10` ROM start (`0x60` official); `0x14` ROM end; `0x18` footer start; `0x20` SDD-1 graphics start; `0x24` product ID `KTR-XXXX`; `0x30` emulation FPS (always `0x3C`); `0x31` ROM size; `0x35` PCM region size; `0x39` footer size; `0x3D` preset ID (per-game, shared with WiiU/SNESC/Switch SNES emulators); `0x3F` always `0x2`; `0x40` sound volume; `0x41` ROM type (`0x15` HiROM / `0x14` LoROM); `0x50` `0x3`; `0x54` `0x1`.
- ROM (audio samples replaced by external PCM pointers, findable via `PCMF`) optionally followed by PCM audio, decompressed SDD-1 graphics, and a PCM index footer. Game presets select expansion chip (DSP1, C4, DSP2) and likely SRAM presence.
- Savedata: `KTR-XXXX.cfg` (preset ID etc.), `KTR-XXXX.vea` (savestate), `KTR-XXXX.ves` (ROM save); filenames from ROM header.

### GBA VC

- Run by AGB_FIRM; RomFS empty. `ExeFS:/.code` = GBA ROM + `0x360`-byte footer. Footer: magic `.CAA`, version `1`, offset to config descriptor array, count `<<4`. Descriptor types: 0 = ROM (offset must be 0, else result `0xC900464F`), 1 = ROM metadata (parser hardcodes `0x324` memcpy).
- AGB metadata: filesize, save type, sleep-mode button combo (HID_PAD masks, flipped bits; Agbbg spoofs it on lid close), Flash/EEPROM config, interframe alpha blending (`01-FF`), `0x300`-byte video LUT.
- Save types: `0x0`–`0x3` EEPROM 8k/64k by <256 Mbit; `0x4`–`0xD` 512k Flash (Atmel `0x3D1F`, SST `0xD4BF`, Panasonic `0x1B32`) or 1Mbit (Macronix `0x09C2`, Sanyo `0x1362`), ±RTC; `0xE` SRAM/FRAM 256k; above `0xE` = no save chip.
- NAND savegame: AGB_FIRM saves to NAND on exit; NATIVE_FIRM picks it up via CFG_BOOTENV on reboot. Format: magic `.SAV`, `0xFF` fields, AES-CMAC of SHA256 hash at `0x10` (keyslot `0x24`, keyY from process9 .rodata), save count, AGB TitleID, SD CID (verified on load), save start `0x200` + size.
- SD copy CMAC (retail): SHA256 of `"CTR-SIGN"` + AGB TitleID (LE) + SHA256 of `"CTR-SAV0"` + SHA256 of (`0x30..0x200` + save), keyslot `0x30` with keyY from movable.sed; devkits use a different process9 .rodata key.

## Amiibo

- NFC figures used differently per game; work with New3DS and Old3DS via IR peripheral. Tag: NTAG215 (NXP Semiconductor), 4-byte pages, 135 pages (`540` bytes), 126 data pages (`504` bytes).

### Page layout

| NFC page | Bytes | Writable | Description |
|---|---|---|---|
| `0x0`–`0x2` | `0xC` | No | Serial number, internal u8, lock bytes `0F E0` |
| `0x3` | `0x4` | No | Capability Container, must be `F1 10 FF EE` |
| `0x4` | `0x4` | Yes | Last 3 bytes feed the `0x1DF`-byte HMAC; u16 at byte 1 seeds the `0x40`-byte crypto init buffer |
| `0x5`–`0xC` | `0x20` | Yes | System encrypts `0x1A0` bytes with data from here |
| `0xD`–`0x14` | `0x20` | No | SHA256-(HMAC?) hash; first `0x18` bytes = section3 of encrypted buffer |
| `0x15`–`0x1F` | `0x2C` | No | Plaintext data |
| `0x20`–`0x27` | `0x20` | Yes | SHA256-HMAC over `0x1DF` bytes (3 bytes from page `0x4` tail + `0x1DC` bytes plaintext) |
| `0x28`–`0x6C` | `0x114` | Yes | Section1 of encrypted buffer |
| `0x6D`–`0x81` | `0x54` | Yes | Section2 of encrypted buffer |
| `0x82` | `0x4` | No | Dynamic lock bytes `01 00 0F` |
| `0x83` | `0x4` | No | CFG0 `00 00 00 04` |
| `0x84` | `0x4` | No | CFG1 `5F 00 00 00` |

### Data structures

- Page `0x15` data: `0x0` `0x8`-byte Amiibo Identification Block; `0x8` `0x4` unknown; `0xC` `0x20` probably SHA256-(HMAC?) hash.
- Identification Block: `0x0` u16 Game & Character ID (first 10 bits Game ID, last 6 Character ID); `0x2` variant; `0x3` figure type; `0x4` model number; `0x6` series; `0x7` format version (always `0x02`).
- Encrypted buffer: `0x0`←pages `0x5` (`0x20`), `0x20`←pages `0x28` (`0x114`), `0x134`←pages `0x6D` (`0x54`), `0x188`←pages `0xD` (`0x18`, unencrypted hash part).
- Plaintext: `0x0` `0xB0` settings; `0xB0` `0xD8` AppData (user-application specific, big-endian, initially uninitialized); `0x188` `0x18` unused in decrypted form.
- Settings: `0x0` flags (bit4=setup via amiibo Settings, bit5=AppData initialized); `0x1` country code ID; `0x2` u16 BE counter (stops at `0xFFFF`); `0x4`/`0x6` u16 BE dates (setup / last write); `0x8` BE CRC32 (initval `~0`) over `8`-byte `Cfg:GenHashConsoleUnique` output; `0xC` `0x14` UTF-16BE nickname; `0x20` `0x60` owner Mii; `0x80` `0x8` BE programID/titleID of initializing app (write-only, for 3DS↔Wii U cross-platform); `0x88` u16 BE write counter (max `0xFFFF`); `0x8A` u32 BE AppID; `0x90` `0x20` probably SHA256-HMAC.
- Date u16: bits 0–4 day, 5–8 month, 9–15 year relative to 2000.

### Read/write procedure (console)

- Read: `GET_VERSION` → `READ` startpage `0x03` → `PWD_AUTH` (key from UID) → `FAST_READ` `0x00`–`0x3B`, `0x3C`–`0x77`, `0x78`–`0x86` (all pages, including config pages).
- Write: same auth, then `WRITE` pages `0x04`–`0x0C` (page `0x4` first byte zero), `WRITE` pages `0x20`–`0x81`, re-read via the three FAST_READs, then `WRITE` page `0x04` with first byte `0xA5`, then `FAST_READ` page `0x04` only.

### Games storing AppData

| Game | 3DS | Wii U | AppID |
|---|---|---|---|
| Super Smash Bros | Yes | Yes | `0x10110E00` |
| Mario Party 10 | No | Yes | ? |
| Animal Crossing: Happy Home Designer | Yes | No | `0x0014F000` |
| Chibi-Robo!: Zip Lash | Yes | No | `0x00152600` |
| Mario & Luigi: Paper Jam | Yes | No | `0x00132600` |
| The Legend of Zelda: Twilight Princess HD | No | Yes | `0x1019C800` |

- Fuzzing notes: no AppData crashes for Smash, Chibi-Robo (only first `0x10` bytes used), Paper Jam (process name `MILLION` + bitmasks); Happy Home Designer v2.0 manual RE found no initial-handling vuln; Twilight Princess HD quick-start errors only.

## DSiWare Exports

- Location `sdmc:/Nintendo 3DS///Nintendo DSiWare`, filenames `<TitleID-Low>.bin` (DSi format); sizes include `0x20`-byte block metadata. Console-unique keyslots from movable.sed; sections AES-CBC encrypted.
- Section order (as DSi): TMD, SRL from content0, content1–7 (format v2), `public.sav`, `banner.sav` if present; export types 7–11 add a 12th `private.sav` section.
- Export types: `0-6` same as `14`; `7-11` v2 with 12 sections; `12` v2 with 4; `13` v1 with 4; `14` v2 with 11. Unused field ⇒ v1/4 sections. System Settings exports with type `1`.
- Block metadata: `0x0` `0x10` AES MAC over SHA-256 hash; `0x10` `0x10` RNG-generated IV. Footer: SHA-256 hashes of banner/header/content sections, then `0x3C` ECDSA signature (APCert), `0x180` APCert (`APXXXXXXXXXXXXXXXX`), `0x180` CTCert, `0x4` padding; `X = 0x40 + totalcontentsections*0x20`. Curve: `sect233r1`.
- v1 layout: banner `0x4020`, header `0xC0` at `0x4020`, footer at `0x40E0`, then content. v2: banner `0x4020`, header `0x110` at `0x4020`, footer at `0x4130`, then content.
- Header magic `0x54444633` ("3FDT"); groupID/title version/titleID byte-swapped from TWL TMD; SHA-256 of encrypted movable.sed; encrypted zero-block AES-CBC block (zero IV); u32 payload sizes for 4 (v1, `0x48`) or 11 (v2, `0x48` `0x2C`) content sections; TWL TMD reserved data.

## EShop Demos

- Max 254 demos per unique ID; each indexed by Title ID variation, legal demo index range `0x1`–`0xFF`. Max play count in the ticket; current play count in AM-module System_SaveData. Distinct from "special demo versions" (unlimited launches, treated as regular applications).
- Known demos (TitleID Low | region | description | versions): `00030B01` JPN / `00030C01` EUR / `00030D01` USA Nintendogs & Cats: Golden Retriever Demo (v0); `00037101` USA + `00040401` EUR CRUSH3D Demo; `00038A01` EUR DOA Dimensions Demo; `00048101` JPN Monster Hunter Tri G Demo (v0/v16/v32); `00054801` USA + `00054901` EUR Mario & Sonic London 2012 Demo; `0005A201` USA + `0005A401` EUR LEGO Batman 2 Demo; `0005A501` EUR RAYMAN ORIGINS Demo; `0005ED01` EUR Cooking Mama 4 Demo; `0005EE01` EUR + `00060201` USA Resident Evil Revelations Demo; `00060F01` EUR + `00068201` USA Pyramids Demo; `00067601` USA + `0006DA01` EUR Rhythm Thief Demo; `00074001` EUR + `00075101` USA Heroes of Ruin Demo; `00081E01` USA + `00082401` EUR Metal Gear Solid Snake Eater 3D Demo; `00086101` EUR Farming Simulator 2012 3D Demo; `00086601` USA + `000A5401` EUR Mutant Mudds Demo; `00088901` USA The Amazing Spider-Man; `0008D301` USA + `00095501` EUR Kingdom Hearts 3D Dream Drop Distance Demo; `00091601` EUR THEATRHYTHM Final Fantasy Demo; `0009D201` USA Order Up! Demo; `000D5A01` USA Mario & Luigi: Dream Team Demo (v32).
- Region/description unknown (version): `00032001` v16, `00032101` v80, `00036F01` v16, `00039B01` v0, `00043701` v0, `00047E01` v0, `00048001` v0, `0004EE01` v0, `00053B01` v0, `00056601` v16, `00056A01` v32, `00057601` v16, `0005DE01` v16, `0005E301` v16, `0005E901` v16, `00064701` v0, `00065701` v32, `00065A01` v0, `00071F01` v32, `00072A01` v32, `00074701` v0, `00077E01` v16, `00078101` v0, `00078201` v0, `0007A001` v0, `00080101` v16, `0008C601` v0, `00090B01` v0, `00090D01` v0, `00090F01` v0, `00092B01` v0, `00095101` v0, `00095B01` v0, `000A4D01` v0, `000AC801` v0, `000ADE01` v0.

## Louvre Nintendo 3DS XL Audio Guide

- The Louvre uses heavily modified 3DS XL units as audio/3D-photo guides. The multimedia guide app is sold on the eShop (single-language) and in the museum shop — described as the least-retail-available game card intended for public sale and the only truly region-free game card.
- GBArl sighting (2015-1-30, topic deleted): no working speakers (standby works; earphones included in the €5 rental); Wi-Fi present (WiFi-removal claim incorrect); wifi button fake/glued; minimal OS autoboots a specific "game" card.
- Hardware: CTR Guide Boot Card `LNA-CTR-AAAP-EUR` (acts as a dongle, removable ~10 seconds after load) plus a Panasonic 32 GB SD card with config/logs/software. Card in another 3DS showed `173968` megabits free, no titles (different movable.sed ⇒ different title folders).
- Software connects to `CGBL_WAP000` network (password possibly `0123456789012`) and a local webserver; runs SD software regardless.
- `config.txt`: `CGI_URL=http://10.0.128.123/cgbl/cgi-bin/`, `SETTING_URL=http://10.0.128.123/cgbl/Data/Setting/`, `HTTP_AP_SSID=CGBL_WAP000`, `HTTP_AP_BSSID=4CE676A90828`, `HTTP_AP_KEY=0123456789012`, `OG_DIR_NAME=upload/`, `LOG_DIR_CGI_URL=http://10.0.128.123/cgbl/cgi-bin/logDirSendSuccess.rb`, `CGBL_URL=http://10.0.128.123/cgbl/Data/CGBL.cia`; `CGBL_VER.txt` = `06.40`. GBX sighting (2017-10-13): unit allegedly bricked.

## Theme Shop

- Added in `9.0.0-20`; buys Home Menu themes; file structure based on BOSS. Boot requests top file: `https://npdl.cdn.nintendowifi.net/p01/nsa/dMtiFHzm5OOf0y2O/thmtop/<countrycode>/<language>/top`. After Nintendo closed the Shop with eShop on March 27, 2023, the top file was edited to offer only "New Themes".
- Theme info list: `https://npfl.c.app.nintendowifi.net/p01/filelist/dMtiFHzm5OOf0y2O/thmdtls?c=<countrycode>&l<language>=&a3=`; after 2 unknown lines, TSV rows: 1 theme list ID (used in `https://npdl.cdn.nintendowifi.net/p01/nsa/dMtiFHzm5OOf0y2O/thmdtls/<countryCode>/<language>/<ThemeID>`), 2 price in local currency (empty if free), 3 same as col 1, 4 ?, 5 themes list index count, 6 ?, 7 added timestamp.
- Theme lists at `https://npdl.cdn.nintendowifi.net/p01/nsa/dMtiFHzm5OOf0y2O/thmlist/<CountryCode>/<Language>/<thmListId>`; decrypted BOSS (GodMode9/Decrypt9WIP): `0x0` magic (`boss`), `0x9` file size, `0x2D4` category title (UTF-16), `0x394` developer (UTF-16). Table incomplete; research in progress.

## Amiibo Settings

- Built-in stock app hidden from the Home Menu; reached via Home Menu Quick Settings (House/Wrench icon, top left). Used to edit and reset Amiibo save data and to update the 3DS NFC Reader/Writer (on old 3DS/old 2DS).

## AR Games

- Stock application on retail units; a series of games based on the AR cards bundled with all retail units. Categories: Nintendo Software, Playcoin Software.

## Nintendo Network ID Settings

- Only note recorded: `(act)` appears to use a webkit based browser?