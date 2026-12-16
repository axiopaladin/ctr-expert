# 3DS Mii and Media Apps

## Mii

Mii format originated on Wii (backported to some DS/i games); 3DS expanded facial features and added a "copying" permission, later implemented as-is on Wii U. Default endianness: little-endian unless specified.

### Mii Database (`CFL_DB.dat`, shared extdata archive `f0000000b`)

| Offset | Length | Description |
|---|---|---|
| `0x0` | `0x4` | Header `CFOG` (Mii Maker section) |
| `0x4` | `0x4` | Header `0x00000100` |
| `0x8` | `0x23F0` (`100 * 0x5C`) | Array of owned Miis (file order unrelated to in-app order) |
| `0x23F8` | `0x4` | Header `CFHE` |
| `0x23FC` | `0x2` | Linked list tail index (`0xFFFF` if empty) |
| `0x23FE` | `0x2` | Linked list head index (`0xFFFF` if empty) |
| `0x2400` | `0xA410` (`3000 * 0xE`) | Linked list of objects |
| `0xC810` | `0xE` | Padding? |
| `0xC81E` | `0x2` | Checksum of first `0xC81E` bytes |
| `0xC820` | `0x4` | Header `CFRA` (Invitations section) |
| `0xC824` | `0x4` | Mii count, max `100` |
| `0xC828` | `0x64` | Order index of Mii |
| `0xC88C` | `0x1C20` (`100 * 0x48`) | Game-contributed Miis (Mii Plaza "invitations"); "author" field missing |
| `0xE4AC` | `0x12` | `01 00 [..] 00` |
| `0xE4BE` | `0x2` | Checksum from `0xC820` |
| `0xE4C0` | `0x3D860` (`3000 * 0x54`) | Modified Mii array (CFHE-related); "author" missing; 4-byte timestamp (seconds since 2000) + 8-byte zeros appended |

- QR-encrypted Miis add 4 bytes: two nulls + CRC-16 (same as Wii blocks over first `0x5E` bytes); Mii Maker relies on APT:Unwrap result for integrity instead.
- **CFHE object**: `0xE`-byte linked-list node = 4-byte Mii ID + 6-byte MAC + 2-byte prev + 2-byte next. Invalid node: `ID = 0`, `MAC = 0`, `prev = 0x7FFF`, `next = 0x7FFF`. Highest bit of index fields is special.
- **Checksum**: CRC-16/XMODEM (`crc16_CCITTWii`, start value `0x0000`, poly `0x1021`, final 16 shifts); applied to first `0xC81E` bytes.

### Mii format (0x5C bytes)

| Offset | Length | Description |
|---|---|---|
| `0x0` | `0x1` | Version — always `3` |
| `0x1` | `0x1` | bit 0: allow copying; bit 1: profanity flag; bits 2-3: region lock (`0`=none,`1`=JPN,`2`=USA,`3`=EUR); bits 4-5: charset (`0`=JPN+USA+EUR,`1`=CHN,`2`=KOR,`3`=TWN) |
| `0x2` | `0x1` | Position: bits 0-3 page, bits 4-7 slot |
| `0x3` | `0x1` | Bits 4-6: origin device (`1`=Wii, `2`=DS, `3`=3DS, `4`=Wii U/Switch) |
| `0x4` | `0x8` | System ID (owner; editing restrictions/blue pants) |
| `0xC` | `0x4` | Mii ID (big-endian u32): bits 0-27 = `(bit[0..27] * 2)` seconds since 01/01/2010 00:00:00; bit 29 temp Mii; bit 30 DSi Mii; bit 31 not set if special |
| `0x10` | `0x6` | Creator's full MAC |
| `0x16` | `0x2` | Padding `0000` |
| `0x18` | `0x2` | bit 0 sex; bits 1-4 birth month; bits 5-9 birth day; bits 10-13 favorite color; bit 14 favorite |
| `0x1A` | `0x14` | UTF-16 Mii name (10 chars, `0000`-terminated) |
| `0x2E` | `0x2` | Width & height |
| `0x30` | `0x1` | bit 0 disable sharing; bits 1-4 face shape; bits 5-7 skin color |
| `0x31` | `0x1` | bits 0-3 wrinkles; bits 4-7 makeup |
| `0x32` | `0x1` | Hair style |
| `0x33` | `0x1` | bits 0-2 hair color; bit 3 flip hair |
| `0x34` | `0x4` | Eye: style, color, scale, yscale, rotation, x spacing, y position (bitfields) |
| `0x38` | `0x4` | Eyebrow: same layout as eyes |
| `0x3C` | `0x2` | Nose style/scale/y position |
| `0x3E`-`0x47` | | Mouth, mustache, beard, glasses, mole bitfields |
| `0x48` | `0x14` | UTF-16 Author name (10 chars) |

- **CFLStoreData** (used in games/system modules like FRD, ACT): `0x0` `0x5C` base Mii; `0x5C` `0x2` zero padding; `0x5E` `0x2` CRC16 over previous `0x5E`.
- **Categories (pants colors)**: Special (gold) overrides others, must not have sharing on; Imported (blue) = different System ID, plus always-foreign Mii ID ranges; Regular (black/red) editable only on creator console; Personal (red) = first in file, always favorited.
- **NTR Debugger values** (add `0x08815000` to NTR address): Face style `0x894` (`00-0B`), face color `0x898` (`00-05`), wrinkles `0x89C` (`00-0B`), makeup `0x8A0`, hair style `0x8A4` (`00-84`), hair color `0x8A8` (`00-07`), hair flipped `0x8AC`, eye style `0x8B0` (`00-3C`), eye color `0x8B4` (`00-05`), eye size `0x8B8` (`07-00`), eye thickness `0x8BC` (`06-00`), eye rotation `0x8C0` (`00-07`), spacing `0x8C4` (`00-0C`), height `0x8C8` (`00-12`); eyebrow style `0x8CC` (`00-18`) … eyebrow height `0x8E4` (`03-12`, min `0x03`); nose style `0x8E8` (`00-11`), nose size `0x8EC` (`08-00`), nose height `0x8F0` (`00-12`); mouth style `0x8F4` (`00-23`), color `0x8F8` (`00-04`), size `0x8FC`, thickness `0x900` (`06-00`), height `0x904`; mustache style `0x908` (`00-05`), beard `0x90C` (`00-05`), color `0x910` (`00-07`), mustache size `0x914`, height `0x918` (`00-10`); glasses style `0x91C` (`00-08`), color `0x920` (`00-05`), size `0x924` (`07-00`), height `0x928` (`00-14`); mole enable `0x92C`, size `0x930`, horiz `0x934` (`00-10`), vert `0x938` (`00-1E`); Mii height `0x93C` (`00-7F`), weight `0x940` (`00-7F`); name `0x944-0x959` UTF-16, creator name `0x95A-96F`; gender `0x970` (`0`=male,`1`=female); birth month `0x974` (`01-0C`), day `0x978` (`01-1F`); shirt color `0x97C` (`00-0B`); favorite `0x980`; allow copy `0x981`; allow sharing `0x983` (`0`=true,`1`=false).
- `0x08815998`: same 4 bytes as encrypted Mii (type + seconds since 2010/2); `0x0881599C`: 6-byte MAC; `0x088159A8`: 8 bytes as decrypted Mii `0x04`-`0x0B` (NAND-specific).
- Editor↔hex mapping: JSON tables map face (12 values), hairs (11 pages × 12), eyebrows (2×12), eyes (5×12), nose (2 sets), mouth (3×12) from part/page/position to hex value; style hex values do not correlate with displayed order.

## Nintendo Video

Service for USA/JPN/EUR 3DS owners; downloads videos via SpotPass. Discontinued March 31, 2014. Eurosport (EUR-only, similar) discontinued December 31, 2012.

- Region subdomains/file names: EUR Nintendo Video `pubeu-p` → `ESP_MD`; EUR Eurosport `pubes-p` → `EWP_MD`; USA `pubus-p` → `ESE_MD`; Japan `pubjp-p` → `ESJ_MD`.
- Language codes: Japanese `0`, English `1`, French `2`, German `3`, Italian `4`, Spanish `5`, Netherlands `8`, Portuguese `9`, Russian `10`.
- Plain unencrypted HTTP to `COUNTRYSUBDOMAIN.est.c.app.nintendowifi.net`. Connectivity check: `GET /1/COUNTRYCODE/LANGUAGECODE/CHECK`; `403` = region mismatch, `404` = OK. Four hardcoded videos: `GET /1/COUNTRYCODE/LANGUAGECODE/FILENAME1..4`. Japan also needs `/1/1/0/ESJ_CNF`.
- **SD storage**: decrypted SpotPass payload + extra header in ExtData; header is big-endian (payload little-endian): `0x0` `0x4` unknown (`0x18`), `0x18` `0x8` Nintendo Video TitleID, `0x28` `0x4` file size, `0x30` `0x4` release date (YYYYmmddhh), `0x34` SpotPass payload. Region-lock handled by BOSS module via programID.
- **Content format**: SpotPass container; JPEG thumbnail + advertising metadata at end of file. Little-endian header: `0x0` start address of header (`0x0`), `0x4` end address, `0x8` start of metadata/video, `0xC` end, `0x10` thumbnail length, `0x14` unknown, `0x18` interactive links header, then metadata.
- **Metadata**: `0x0` `0x4` length (`0x248`), `0x4` `0x20` Video ID (Mvideo ID), `0x24` `0x8` release date, `0x2C` `0x8` expire date, `0x34` `0x78` UTF-16 title, `0xB4` `0x4` video length, `0xB8` `0x190` UTF-16 description, `0x248` `0x20 * links` interactive link IDs; then Mobiclip `.moflex` data (magic `0xABAA324C` little-endian), thumbnail, interactive links data.
- **Custom timestamp**: year `0x0` (2 bytes), month `0x2`, day `0x3`, hours `0x4`, minutes `0x5`, seconds `0x6`, padding `0x7`.
- **Interactive links header**: `0x0` count, `0x4` link data address, `0x8` additional data address. **Link data**: `0x0` `0x4` length (`0x16C`), `0x4` `0x30` Ivideo ID, `0x3C` `0x100` URL (eShop: `tiger://<TitleID>`), `0x13C` `0x4` RGBA button color, `0x140` `0x28` UTF-16 button text, `0x168` `0x4` thumbnail length, then JPEG.
- Server spoofing: DNS (bind9) pointing `pubeu-p.est.c.app.nintendowifi.net` to own IP, nginx serving `ESP_MD1`, `ESP_MD2` in `/var/www/1/110/1/`; keep `conntest.nintendowifi.net` IP. Videos are region-locked.

## Nintendo 3DS Camera

Photos since launch; videos up to 10 minutes since 4.0.0-7. Top screen resolution `400x240`.

- Convert/split to 10-min pieces: `ffmpeg -i video.ext -ss 0 -t 600 -y -r 24 -vsync 1 -vcodec mjpeg -qscale 1 -acodec adpcm_ima_wav -async 1 -ac 2 /DCIM/xxxNINxxx/HNI_%04d.AVI`.
- 2D video: `-vf scale=min(400\,240*a):-1,pad=400:240:abs(ow-iw)/2:abs(oh-ih)/2`. 3D: render `960x240` `-aspect 2:1 -r 20`, crop `480:240:0:0` (left, `libmp3lame -ar 41000 -ab 96k`) and `480:240:480:0` (right, `-an`), then mux `VID_0001.AVI` with `adpcm_ima_wav`. Output goes in `DCIM\xxxNINxx`.
- **Gallery restrictions**: 4:3 image needs ≥`160x120`. Valid 3DS photos: left-eye Exif must have camera make `Nintendo`, model `Nintendo 3DS`, software `00204`. Zoom only if aspect ratio no more horizontally dominant than 4:3. 3D images need ≥`480` px width + valid maker note for 3D Focus slider.
- **Maker Note** (two custom TIFF fields, type UNDEFINED, contents little-endian regardless of Exif endianness):
  - Tag `0x1100`: 80 bytes; first byte `1`; bytes `0x8`-`0x1a` set if sepia filter; can be omitted.
  - Tag `0x1101`: 64 bytes (min 21). `0x0` `0x4` ASCII `3DS1` (required); `0x4` version (`1` or `2`); `0x8` `0x4` u32 photo timestamp (seconds since 2000, photographer's timezone); `0xc` always `0`; `0x10` always `516`; `0x14` `0x1` u8 always `20` (required, nonzero OK); `0x18` `0x4` lower word of `Cfg:GenHashConsoleUnique`; `0x28` `0x4` f32 left translation; `0x30` `0x4` u32 photo filter(s) (`0` = none).
  - Left translation: pixels to move left eye left before scaling; range ±(original-scale gap), clamped (e.g. 640x480 photo → range `+80.0`/`-80.0`, practical max mid-to-low 50s); zero in 2D photos.

## Nintendo 3DS Sound

Music player + audio recorder bundled with retail consoles.

- **Voice Recorder**: up to 10-second recordings. Internal storage page for DSi-mode software; `10` SD pages for 3DS software (e.g. Flipnote Studio 3D).
- File naming: `sdmc:/Nintendo 3DS/private/00020500/voice/01/V13303.m4a` — `01` = page/folder, `13` = file number, `30` = icon color, `3` = icon shape.
- **Music Player**: SD card audio; supports MP3, AAC, m3u playlists. Supported formats: `.mp3`, `.m4a`, `.mp4`, `.3gp`.
- **Playlist format**: `0x00` magic `'O','V','F','A'` ("FAVO" endian-corrected); `0x04` `0x04` value `16`; `0x08` `0x04` file size (`0x26730`); `0x0C` zero padding; `0x10` `0x02` checksum (songs); `0x12` `0x02` icon ID (`0-44`, `-1` = custom); `0x14` `0x02` song count; `0x16` `0x02` max songs (`0x12C`/300); `0x18` `0x04` timestamp (for encryption); `0x1A`/`0x1B` checksums; `0x1C` `0x04` value `6`; `0x20` `0x100` UTF-16 playlist name (available `0x40`); `0x120+(n*0x20C)` (`n<300`) `692` bytes UTF-16 filename per song; `0x2672F` end. A public-domain C sample reader is included on the wiki page.

## Mii Maker

Successor of Wii's Mii Channel; creates/edits/deletes/trades Miis, QR conversion. Transfers via local wireless with 3DS/Wii U Mii Maker; can receive from (not send to) Mii Channel.

- **Wii Mii Channel transfer**: beacons like multi-cart NDS beacons but `beacon_type = 0`, payload size `0x14` = Wii UTF-16 nickname + zero padding; 3DS nick sent via multi-cast NDS protocol; after keep-alives, frames carry whole Mii: 6-byte header + Mii data + `0200` end marker.
- **Mii QR code**: standard `57x57` Level `10` High ECC QR with 'Mii' logo; `0x70` bytes binary; encrypted with AES-CCM; uses NS APT Wrap/Unwrap with `nonceoffset=12`, `noncesize=10`, `inputbuffer-size=0x60` (actual nonce 8 bytes; shift nonce data 12 bytes after decryption); data at `0x8`-`0x5F` encrypted; same 3DS + same Mii → same nonce (xorpad derivable from known plaintext).
- **QR data layout**: `0x0` `0x4` Mii ID (big-endian u32; top 3 bits = Special/Foreign/Normal; `time_offset = (mii_id & 0x0FFFFFFF) * 2` seconds since 2010-01-01); `0x4` `0x4` high 4 octets of MAC; `0x8` `0x4` Mii ID (encrypted data starts); `0xC` `0x8` System ID (`GenHashConsoleUnique(0x0)`); `0x14` `0x2` low 2 MAC octets; `0x16` `0x2` padding; `0x18` `0x2` birthday/sex/shirt bitmap; `0x1A` `0x14` UTF-16 name; `0x2E` `0x2` width & height; `0x30`-`0x33` face/wrinkles/makeup/hair; `0x34` `0x4` unknown; `0x38` `0x1` eyebrow style/color; `0x39` `0x1` eyebrow scale/yscale; `0x3A` `0x2` eyebrow rotation/spacing/y (byte-swapped LE); `0x3C` `0x1` allow copying; `0x40` `0x1` sharing value; `0x48` `0x14` UTF-16 author; `0x5C` `0x2` unknown; `0x5E` `0x2` CRC16 over previous `0x5E`; `0x60` `0x10` AES-CCM MAC.
- Miis saved in `CFL_DB.dat` (see Mii page).
- **editSaveData.bin**: `0x0` `0x4` `TIDE` header (EDIT byteswapped); `0x4` `0x4` zero; `0xC` `0x4` `01000000` constant; `0x100` `0x4` scanned Special Mii QR count; `0x104` per-QR identifiers (8 or 12 bytes each); `0x2904` `0x4` checksum.
- **ExtData**: `root/icon`, `root/boss`, `root/user/ExBanner/COMMON.bin`. `icon` = duplicate from ExeFS, always image `00000002`, `0x36c0` bytes, FW `1.0.0-0`. `COMMON.bin` = Extended Banner for Home Menu, always image `00000003`, `0x20224` bytes, FW `1.0.0-0`.

## YouTube

eShop app is a WebKit web-browser; all data over plaintext HTTP. OSS: `https://github.com/youtube/h5vcc_hh`, `https://github.com/youtube/h5vcc`.

- User-agent: `Mozilla/5.0 (Nintendo 3DS; U; ; Factory Media Production) Version/<version>.<region>`.
- **Versions**: `1.7498` (v16/v0, initial); `1.7498` (v1056/v1040, first update — first retail title using v7.0 NCCH encryption for main CXI); `1.7498` (v2096/v2080, October 15, 2015 — fixes tubehax vuln, requires NATIVE_FIRM `9.6.0-X`, empty RomFS, accessinfo `0x0`, ldr:ro unused at startup, CROs built into main codebin; code sizes: text `0x003A9CF0`→`0x00A81470`, ro `0x000B9360`→`0x0014C848`, data `0x00203F08`→`0x00207788`, bss `0x00095748`→`0x00094F48`; user-agents `Mozilla/5.0 (Nintendo 3DS; U; Factory Media Production; en) Version/1.7498.US` and `Mozilla/5.0 (Nintendo 3DS New3DS; U; Factory Media Production; en) Version/1.7499.US`; "range" html no longer displays → sliderhax unusable; DNS hardcoded to Google `8.8.8.8`).
- Forced updates via FRDU authentication; outdated version returns error code from `FRDU:GetGameAuthenticationData` (passed to error-display applet). Friend HTTPS requests to `https://nasc.nintendowifi.net/ac` can't be blocked usefully.
- **RomFS**: only `/cro/` + `/.crr/static.crr`; CROs: `JavaScriptCore_CTR.cro`, `WebCore_CTR.cro`, `WebkitMediaPlayer_CTR.cro`, `WebKit_CTR.cro`, `static.crs`.
- 3rd-party libs: libcurl, libjpeg, OpenSSL `1.0.0e`, libavcodec.
- Newer WebKit than browser applet: Blob construction, HTML5 video element, localStorage API.
- **embedded.ctr**: pseudo-webserver in the app links to an ExeFS structure listing URLs under `http://embeded.ctr/`.

## Mii Selector

Library applet `appletEd` for Mii selection. Launch via `APT:StartLibraryApplet` with AppID `0x402`; expects pointer to `0x104`-byte buffer; invalid handle value `0` expected.

**Parameter buffer** (input): `0x000` cancel button flag; `0x001` enable Guest Mii selection (6 predefined Guest Miis); `0x002` show on top screen; `0x003` `5*u8` unknown (padding); `0x008` `0x80` UTF-16-LE zero-terminated title (first char `\x0000` = default title); `0x088` `4*u8` padding; `0x08C` show Guest Miis initially; `0x08D` `3*u8` padding; `0x090` `1*u32` initially selected Mii index `i` (cursor on i+1st Mii; with Guest page, `[0,...,5]` → i+1st Guest Mii); `0x094` `6*u8` Guest Mii whitelist; `0x09A` `100*u8` user Mii whitelist (index = system database index); `0x0FE` `1*u16` padding; `0x100` `1*u32` magic `0x13DE28CF` (LE) — applet refuses to show Miis without it.

**Return buffer** (`0x84` bytes written at offset 0): `0x00` `1*u32` return code (`1`=canceled, `0`=selected); `0x04` `1*u32` Guest flag (`1`=Guest); `0x08` `1*u32` selected Guest index (`0xFFFFFFFF` = `-1` for user Mii); `0x0C` `0x5C` selected Mii data (system database format); `0x68` `2*u8` unknown; `0x6A` `1*u16` Mii data checksum; `0x6C` `24` `12*u16` Guest Mii name (UTF16-LE, zeroed otherwise).

## Swapdoodle

Successor to Swapnote; send doodles via SpotPass.

- SpotPass endpoints (HTTPS): `https://npdl.cdn.nintendowifi.net/p01/nsa/<regionID>/RNG_LS1/dstsetting` (LZ11-compressed BPK1); `.../RNG_EC1/x.dlp` (BPK1 with all game lessons, `x = 1, 2 or 3`); `.../RNG_MD1/dstdatList.bin` (BPK1 game metadata); `.../RNG_NTX/<language>/ntx` (game notifications, `x = 1 or 2`).
- Region IDs: USA `0hFlOFo7pNTU2dyE`, EUR `3vveLadT8H6xKkQH`. Also uses Hpp servers for posting doodles/status updates.
- **BPK1** (little-endian; header `0x0` `0x40`, then block headers, then block data; data may be LZ11/LZ10): header = magic `BPK1`, block count, max block name length, structure length, header length, `0x2C` padding. Block header = data offset, size, checksum, `0x8`-byte name (NULL-padded).
- **Block checksum**: custom CRC-32: polynomial `4C11DB7`, initial value `4C11DB7`, output XOR `0`.
- **Stationery blocks**: `STAHED1` (file name + `0x79` padding), `THUMB2` (JPEG thumbnail), `STBARD1` (two: JPEG of 2D part, then 3D part), `STMASK1` (256x256 L4 data of 3D part).

## Flipnote Studio 3D

3DS version of DSi Flipnote Studio; JPN-only at time of writing, ships with launch JPN New_3DS. Local WLAN comms only (3DS↔3DS); all Internet comms HTTPS.

- Settings in savedata; flipnote data stored on SD card (not savedata/extdata).
- SD private data under `/private/Nintendo 3DS/app/JKZJ/000` mirrors DSi app's `/private/...` data: `!!.lst` ("encrypted"), `<name>.kwz` plaintext flipnote (example name `cjcccccwcccccccanltthfjfaaan`).
- File format: LE word at `0x0` is `0x1448464B` (`KFH`); last `0x100` bytes = RSA-2048 signature (DSi used RSA-1024).

## Swapnote

EUR: "Nintendo Letter Box". eShop app sending notes via SpotPass/StreetPass.

- Every note written/received (besides built-in notes) stored in ExtData; two extdata files per note, created on save; graphics data stored via MPOs.
- **ExtData tree**: `root/icon`; `root/boss/wTJ$.LlMB~!!+s2`; `root/user/letter.tmp`, `root/user/fruit.tbl`, `root/user/000/XXX` (`sprintf(filename,"%03x",value)`), `root/user/letterpaper/XXX.apd` (`sprintf(filename,"%03x.apd",value)`).

## Miiverse

System applet launched via Home Menu (process name `olv`).

- Before any network requests, starts the `mint` library-applet for NNID network requests (halts there if sysupdate required).
- Then uses HTTPC for `https://discovery.olv.nintendo.net/v1/endpoint`, which returns domains to use (`portal_host` and `n3ds_host` tags, same values) — the only HTTPC use.
- Then loads the Miiverse-browser (WebKit) for those domains, with applet-side TLS like the main browser.