# 3DS Filesystems, Savegames and Extdata

## Inner FAT

FAT-like filesystem used inside Savegames, Extdata and the Title Database (IVFC level 4 inner data of DISA/DIFF containers; no direct relation to the container itself). Components: header, directory hash table, file hash table, file allocation table (FAT), directory entry table, file entry table, data region.

**Layout variants:**
- *Savegame, duplicate data = true*: single DISA, one partition, external IVFC level 4 disabled; header at start; directory/file entry tables and file data all allocated inside the data region; everything duplicated by DISA's DPFS tree.
- *Savegame, duplicate data = false*: DISA with two partitions; partition A (IVFC level 4 disabled) holds header, hash tables, stand-alone FAT and directory entry table, plus file entry table; partition B (IVFC level 4 enabled) is the data region, file data only. Metadata duplicated by partition A DPFS; file data not.
- *Extdata*: special DIFF device file `00000000/00000001` (VSXE) holds header + degenerate FAT (data region only has the two entry tables); normal subfiles live in their own DIFF containers (IVFC level 4 enabled); special file has it disabled.
- *Title database*: DIFF inner data = database-specific pre-header + filesystem header + degenerate directory hash table (1 bucket, "root" only) + file hash table + FAT + data region holding entry tables and title entries/tickets.

**Filesystem header** (offsets relative to header start; block indices relative to data region start):

| Offset | Len | Description |
|---|---|---|
| `0x00` | 4 | Magic: `SAVE` (savegame), `BDRI` (title database), `VSXE` (extdata) |
| `0x04` | 4 | Version: `0x40000` savegame; `0x30000` title DB and extdata |
| `0x08` | 8 | Filesystem Information offset Y (`0x20` savegame/title DB; `0x138` extdata) |
| `0x10` | 8 | Filesystem image size in blocks (incl. pre header for title DB) |
| `0x18` | 4 | Filesystem image block size |
| `0x20` | `0x118` | Extdata-only extra: unknown, 'Action' of most recently mounted extdata image (`0x28`), image ID (`0x30`), mount path (`0x38`, `0x100` bytes) |
| Y+`0x04` | 4 | Data region block size |
| Y+`0x08` | 8 | Directory hash table offset; Y+`0x10` bucket count (`1` for title DB) |
| Y+`0x18` | 8 | File hash table offset; Y+`0x20` bucket count |
| Y+`0x28` | 8 | FAT offset; Y+`0x30` FAT entry count (excluding leading 0th entry) |
| Y+`0x38` | 8 | Data region offset (`0` for savegame duplicate=false, data in partition B); Y+`0x40` block count (= FAT entry count) |
| Y+`0x48` | 8 | duplicate=false: directory entry table offset; else u32 starting block index + u32 block count |
| Y+`0x50` | 4 | Max directory count excluding "root" (`1` for title DB, slot never used) |
| Y+`0x58` | 8 | duplicate=false: file entry table offset; else block index + block count |
| Y+`0x60` | 4 | Max file count |

Savegame counts come from `FS:FormatSaveData`/`FS:CreateSystemSaveData`; extdata counts from `FS:CreateExtSaveData`. Entry tables are only observed continuous, so reading `block_count * block_size` at `data_region + starting_block_index * block_size` is safe. Title DB data region range overflows file end by `0x80` bytes (pre-header size); offset is still relative to the BDRI header (possible 3DS bug).

**Directory entry** (savegame/extdata, `0x28` bytes): `0x00` parent dir index (`0` = root); `0x04` 16-byte ASCII name; `0x14` next sibling; `0x18` first subdirectory; `0x1C` first file index (`0` if empty); `0x20` padding; `0x24` next dir in same hash bucket. Title DB variant: parent, next sibling, first subdir, first file, `0x10` padding, bucket-next at `0x1C`. Dummy entries: `0x00` current total count, `0x04` max count = max directory count + 2, then next-dummy index at `0x24`/`0x1C`; entry 0 is dummy head, entry 1 is always root; dummies remain after deletes.

**File entry**: savegame variant `0x00` parent dir index, `0x04` 16-byte ASCII name, `0x14` next sibling, `0x1C` first block index (`0x80000000` if just created, no data), `0x20` 8-byte file size, `0x2C` next in hash bucket. Extdata variant: `0x1C` always `0x80000000`; `0x20` unique identifier. Title DB variant: `0x04` 8-byte Title ID, `0x14` first block index, `0x18` size, `0x28` next in bucket. File dummy: max count = max file count + 1; next-dummy index at `0x2C`/`0x28`.

**Hash tables**: u32 arrays, separate chaining; key = parent index + ASCII name (or title ID). `hash = parent ^ 0x091A2B3C`, then 4 iterations (2 for 8-byte keys) of right-rotate-by-1 and XOR of u32 LE words of the name; bucket = `hash % bucket_count`.

**FAT**: 8-byte entries; array is one larger than header count; entry i ↔ block i−1 (entry 31 ↔ block 30). Entry: `0x00` bits[0:30] Index U / bit[31] Flag U; `0x04` Index V / Flag V. Chains are chains of *nodes* spanning n entries: `FAT[k]` has Index_U/V = first entries of previous/next node (0 if ends), Flag_U set if first node, Flag_V set if multi-entry; `FAT[k+1]` and `FAT[k+n-1]` have Index_U=k, Index_V=k+n−1, Flag_U set, Flag_V clear; middle entries uninitialized. Free blocks form a free-chain whose head is in `FAT[0].Index_V` (other FAT[0] fields zero). For extdata the FAT degenerates to two big nodes, so entry-table offset/size can be computed directly. Tool: https://github.com/wwylele/3ds-save-tool

## DISA and DIFF

Containers for Savegames, Extdata, Title Database; little-endian; padding may be uninitialized.

| Usage | Media | Container | CMAC type | Keyslot |
|---|---|---|---|---|
| Savegames | Gamecard | DISA | CTR-NOR0 | `0x19`/`0x33` |
| Savegames | SD | DISA | CTR-SIGN | `0x30` |
| System SaveData | NAND | DISA | CTR-SYS0 | `0x30` |
| Private Extdata | SD | DIFF | CTR-EXT0 | `0x30` |
| Shared Extdata | NAND | DIFF | CTR-EXT0 | `0x30` |
| Title Database | SD | DIFF | CTR-9DB0 | `0x30` |
| Title Database | NAND | DIFF | CTR-9DB0 | `0x0B` |

No own encryption: gamecard saves use wear leveling + encryption layers; SD files use SD filesystem encryption; NAND files are cleartext after NAND partition decryption.

**File structure**: `0x100`-byte AES CMAC block (first `0x10` bytes CMAC, `0xF0` unused) → `0x100`-byte header → secondary partition table → primary partition table → partition A → partition B (DISA only, optional).

**CMAC data block** (authenticates `0x20`-byte SHA-256 over a block containing a copy/hash of the header, chaining to whole-image authentication):
- CTR-NOR0 (`0x28`): magic, then SHA-256 of following `0x108` bytes.
- CTR-SIGN (`0x30`): magic, Title ID, SHA-256 of following `0x108`.
- CTR-SYS0 (`0x110`): magic, Save ID (high word zero), `0x100` copy of DISA header.
- CTR-EXT0 (`0x11C`): magic, Extdata ID, `0` for Quota.dat else `1`, device-file ID (`0` for Quota.dat), device-directory ID (`0` for Quota.dat), `0x100` copy of DIFF header.
- CTR-9DB0 (`0x10C`): magic, database ID (per `.db` file), `0x100` copy of DIFF header.

**DISA header** (`0x100`): `0x00` magic `DISA`; `0x04` magic `0x40000`; `0x08` partition count (1 or 2); `0x10` secondary partition table offset; `0x18` primary table offset; `0x20` table size; `0x28`/`0x30` partition A descriptor offset/size; `0x38`/`0x40` partition B descriptor offset/size; `0x48`/`0x50` partition A offset/size; `0x58`/`0x60` partition B offset/size; `0x68` active table (0=primary, 1=secondary); `0x69` number of used Save Data Secure Value entries; `0x6C` `0x20` SHA-256 over active partition table; `0x8C` `0x30` four Secure Value entries (u32 slot + u64 value); `0xBC` unused random u64; `0xC4` unused. With one partition, B fields are zero.

**DIFF header**: `0x00` magic `DIFF`; `0x04` magic `0x30000`; `0x08` secondary partition table/descriptor offset; `0x10` primary offset; `0x18` size; `0x20`/`0x28` partition (A) offset/size; `0x30` active descriptor (0/1); `0x34` SHA-256 over active table/descriptor; `0x54` unique identifier (zero for title DB files); `0x5C` `0xA4` unused. All offsets relative to file start except partition descriptor offsets (relative to active partition table).

**Partition descriptor** = DIFI header + IVFC descriptor + DPFS descriptor + partition master hash. Two tables; FS alternately activates one (atomic writes/backup); inactive table may be uninitialized.

**DIFI header** (offsets relative to descriptor, except External IVFC level 4 offset relative to partition): `0x00` `DIFI`; `0x04` `0x10000`; `0x08`/`0x10` IVFC descriptor offset/size; `0x18`/`0x20` DPFS descriptor offset/size; `0x28`/`0x30` partition hash offset/size; `0x38` enable external IVFC level 4 if nonzero; `0x39` DPFS tree level 1 selector; `0x3C` external IVFC level 4 offset (zero if disabled).

**IVFC descriptor** (offsets relative to DPFS level 3 start): `IVFC` + `0x20000`; master hash size; per levels 1–4: offset, size, block size in log2 (each 8/8/4 + padding, `0x10` stride); `0x58` level 4 offset unused if external level 4 enabled; `0x70` descriptor size?, usually `0x78`.

**DPFS descriptor** (offsets relative to partition): `DPFS` + `0x10000`; per levels 1–3: offset, size, block size log2 (level 1 block size unused?); `0x4C` end.

**Partition layouts**: type 0 (external IVFC level 4 disabled): DPFS 1/2/3, IVFC 1–4 inside level 3 (level 4 = content). Type 1 (enabled): DPFS 1/2/3 with IVFC 1–3 inside; IVFC level 4 outside DPFS level 3.

**DPFS tree**: each level is a pair of chunks; total size is 2× the descriptor size. Levels 1–2 are bit arrays (u32, MSB = first bit of each 32-bit word), bit per next-level block selecting active chunk (0=first, 1=second); level 1's active chunk selected by DIFI `0x39` selector. Read example: byte `0x1234567` of level 3 → level 2 bit index `0x1234567/0x1000 = 0x1234`, byte `0x1234/8 = 0x246` → level 1 bit `0x246/0x80 = 4` → `level2_selector = Level1[level1_selector].bits[4]`; `level3_selector = Level2[level2_selector].bits[0x1234]`.

**IVFC tree**: like RomFS IVFC plus one level; levels 1–3 are SHA-256 lists hashing next-level blocks zero-padded to block size; partition master hash = IVFC level 0 (usually a single `0x20` hash; title DB files can have multiple top-level hashes). Only written valid ranges are hashed. Level 4 is the actual content.

**Extraction**: find active table/partitions → reconstruct DPFS active data → unwrap IVFC (verify hashes, poison unhashed data) → level 4 inner content. Chain of trust: AES CMAC → header → active partition table hash → per-descriptor master hash → IVFC chain to level 4.

## Extdata

"Extra data" at `nand/data/<ID>/extdata/<ExtdataID-High>` and `sdmc/Nintendo 3DS/<ID0>/<ID1>/extdata/<ExtdataID-High>`; ExtdataID-High always `00000000` on SD, `00048000` on NAND. All NAND extdata is shared; all SD extdata is normal. Regular apps mount only SD extdata whose extdataID matches the CXI exheader (zero disables extdata); shared extdata with high bitmask `0x48000` bypasses this; system apps with access right can mount arbitrary extdata.

**Device layout** for extdata ID: `.../extdata/<ExtdataID-High>/<ExtdataId-Low>/Quota.dat` (optional; observed only for NAND shared) and `.../<SubDirID>/<SubFileID>` (8-digit hex). All device files are DIFF containers; unwrap first. `SubDirID = SubFileID = 00000000` doesn't exist; `00000000/00000001` is the mandatory VSXE metadata file; other files are subfiles mapping one-to-one to virtual files with raw data in DIFF inner content.

**Quota.dat** inner data, `0x48` bytes: `0x00` magic `QUOT`; `0x04` magic `0x30000`; `0x08` `0x1000` block size; `0x0C` always 126 (device directory capacity); `0x14` max number of blocks; `0x1C` free blocks; `0x28` free blocks + blocks of recently mounted file (0 if recently deleted); `0x30` ID of most recently mounted file (matches Inner FAT header field); `0x40` device file size in bytes (0 if recently deleted); rest 0.

**Device directory capacity**: 126 files max per `<SubDirID>` directory, hard-coded on SD, probably in Quota.dat on NAND; FS fills `00000000` first, then `00000001` etc. Probably 128 minus "." and ".." — a FAT directory table with `0x20`-byte entries in one `0x1000` cluster; motivation unclear.

**VSXE path computation** (`device_dir_capacity = 126`; `file_index = entry_index + 1`; index 1 reserved for VSXE metadata itself, real files from 2): `SubDirID = file_index / 126`, `SubFileID = file_index % 126`, path `sprintf("%s/%08x/%08x", extdata_path, SubDirID, SubFileID)`. When mounting, the unique identifier is matched against the subfile's DIFF header ID; mismatch fails mounting.

**Virtual structure** (created at extdata creation): `/icon` (data-management icon; writable only at creation; read via `FS:ReadExtSaveDataIcon`); `/user/` (title's actual files); `/boss/` (SpotPass content; separate mount points, no cross-access, `/icon` unreachable from them). Optional `/user/ExBanner` with `COMMON.bin` plus `<regionlang_code>.bin` (e.g. `JPN_JP`, `USA_EN`), displayed instead of the CXI ExeFS banner.

**SD ExtdataID samples** (JPN / USA / EUR): Home Menu `00000082`/`0000008f`/`00000098`; System Settings `00000200`/`00000210`/`00000220`; Mii Maker `00000207`/`00000217`/`00000227` (ExBanner); Streetpass Mii Plaza `00000208`/`00000218`/`00000228` (~11 MB); eShop `00000209`/`00000219`/`00000229` (AAC store music); Nintendo Zone `0000020b`/`0000021b`/`0000022b`; Face Raiders `0000020d`/`0000021d`/`0000022d`; Home Menu theme `000002cc`/`000002cd`/`000002ce`; Mario Kart 7 `00000306`/`00000308`/`00000307`; Swapnote `00000516`/`00000517`/`00000518`; Pokémon X/Y `0000055d`; Save Data Transfer Tool `00000c73`; Pokémon OR/AS `000011c5`; Home Menu badge `000014d1`; Pokémon Sun/Moon `00001648`; Home Menu saved theme layouts `0000165c`; more listed per-region in source (e.g. Nintendo Video Extra Data USA `000004aa`/EUR `000004ab` with 9 fixed files `00000001`–`00000009`, files `00000003`–`00000008` each 50.7 MB).

**NAND shared extdata**: `0xe0000000` (Home Menu checks existence at boot; if `FS:OpenArchive` succeeds it seems to launch System Transfer); `0xf0000001` (camera JPEG/MPO, phtcache.bin, UploadData.dat); `0xf0000002` (sound app M4A); `0xf0000009` (SpotPass notification content); `0xf000000b` (idb.dat, idbt.dat, gamecoin.dat, ubll.lst, CFL_DB.dat, CFL_OldDB.dat — cleartext Miis, Play/Usage Records, cached ICN); `0xf000000c` (bashotorya.dat, bashotorya2.dat); `0xf000000d` (Home Menu SpotPass content); `0xf000000e` (versionlist.dat, update notification since 7.0.0-13).

**gamecoin.dat** (`0xf000000b`): `0x0` magic `0x4F00`; `0x4` total Play Coins; `0x6` coins obtained on stored date (reset when date changes; at >=10 no more coins until date changes); `0x8` total step count when a coin was obtained; `0xC` that day's step count; `0x10` year (u16), `0x12` month, `0x13` day. Home Menu updates this file; caps total at 300; checks steps on sleep wake. Failure to access file/archive can brick via `svcBreak`. `ubll.lst` = blocked users; empty space is 12-byte sequences of `00 ... 07`. Tool: 3ds-save-tool.

## Config Savegame

Cfg NAND savegame `/config`, accessed via Cfg service. Filesize `0x8000` bytes: `0x0` total entries (u16); `0x2` data entries offset (u16); `0x4` block entries (`0x4558` bytes); `0x455C` entry data.

**Block entry** (`0xC` bytes): `0x0` BlkID; `0x4` offset to data (or inline data if size >4); `0x8` size; `0xA` access flags. Flags: `0x2` user readable (cfg:u), `0x4` system writable (cfg:s/cfg:i), `0x8` system readable; typical values `0xC` or `0xE`.

Selected blocks (BlkID / size / flags): `0x00000000`/`0x2`/`0xC` version?; `0x00010000`/`0x1`/`0xC` RTC compensation; `0x00020000`/`0x134`/`0xC` Codec; `0x00030000`/`0x1`/`0xC` leap year counter (PTM); `0x00030001`/`0x8`/`0xE` user time offset (CECD); `0x00030002`/`0x8`/`0xC` settings time offset; `0x00040000`/`0x10` touch calibration (HID); `0x00040002`/`0x12` gyroscope; `0x00040003`/`0xC` accelerometer; `0x00050001`/`0x2` backlight (u8 ABL_powersave_enable, u8 brightness_level, GSP); `0x00050002`/`0x38` backlight PWM; `0x00050005`/`0x20`/`0xE` stereo display settings (HWCAL block `0x470`); `0x00080000`–`0x00080002`/`0xC00` each WiFi config slots 0–2; `0x00090000`/`0x8`/`0xE` u64 ID for `NWMUDS:InitializeWithVersion` (first word = LocalFriendCodeSeed); `0x00090001`/`0x8` console-unique u64 for `GenHashConsoleUnique`: `((0x3FFFFFFFF) & LocalFriendCodeSeed) | (random16 << 48)`; `0x000A0000`/`0x1C`/`0xE` user name; `0x000A0001`/`0x2` birthday (u8 month, u8 day); `0x000A0002`/`0x1` language; `0x000B0000`/`0x4` CountryInfo; `0x000B0001`/`0x800` country name UTF-16 (`0x80` per language); `0x000B0002`/`0x800` state name; `0x000B0003`/`0x4` s16 lat/lon × `180/32768`; `0x000C0000`/`0xC0` parental controls main; `0x000C0001`/`0x14` COPPACS data; `0x000C0002`/`0x200` e-mail + custom secret question; `0x000D0000`/`0x4` EULA version agreed/latest (u16 each); `0x000F0000`/`0x10` debug config (dev units: NS `svcKernelSetState(6,1,...)`, debug_flags u32 at `0xC`); `0x000F0003`/`0x1` Home Menu button disable; `0x000F0004`/`0x4` first u8 System-Model; `0x000F0005`/`0x4` network-updates-enabled flag; `0x000F0006`/`0x28` NIM "X-Device-Token" string; `0x00100000`/`0x2` TWL EULA ({bool agreed; u8 agreedVersion}); `0x00100001`/`0x94` TWL parental restrictions PIN/secret answer; `0x00110000`/`0x4` setup-required flag (0 = required); `0x00110001`/`0x8` menu TitleID (dev); `0x00120000`/`0x8` volume slider bounds; `0x00130000`/`0x4` `0x100` response = debug mode enabled; `0x00150000`/`0x4` clock sequence (u16) for ACT UUIDs; `0x00150002`/`0x4` NFS environment `%c%d`; `0x00170000`/`0x4` Miiverse (OLV) access key; `0x00180000`/`0x4` QTM IR LED (0 or 1); `0x00180001`/`0x18` QTM calibration; `0x00190000`/`0x1` NFC value check. Developer TID block exists only on dev units.

**Languages**: 0 JP, 1 EN, 2 FR, 3 DE, 4 IT, 5 ES, 6 ZH, 7 KO, 8 NL, 9 PT, 10 RU, 11 TW. **CountryInfo**: byte 2 state/province code, byte 3 country code (DSi/Wii codes, `0xFF` invalid). **User name**: `0x00-0x15` UTF-16 name, `0x16-0x17` NGWord flag, `0x18-0x1B` NGWord version vs `romfs:/version.dat`; 10-char names not NULL-terminated → breaks online (002-0109), buffer overflows.

**WiFi slot** (`0xC00`): network structure used twice: `0x0` set flag, `0x1` use flag, `0x2` first(0)/second(1), `0x4` SSID (`0x20`), `0x24` SSID length, `0x25` AP crypto key type, `0x28` plaintext passphrase (`0x40`), `0x68` PBKDF2 of passphrase+SSID (`0x20`). Actual slot: `0x2` CRC-16 of next `0x410` bytes; `0x4` and `0xAC` two network structures (`0x88` each); `0x340` DHCP flag (default 1); `0x341` auto-DNS flag (default 1); static IP/gateway/mask/primary/secondary DNS at `0x344`–`0x354`; `0x358` always `0x01050000`?; `0x35C` IP to use; `0x360` AP MAC; `0x366` channel; `0x368` proxy flag; `0x369` proxy basic auth; `0x36A` proxy port (default 1); `0x36C` proxy URL (`0x30`); `0x3D0` proxy username (`0x20`); `0x3F0` proxy password (`0x20`); `0x412` MTU (default 1400, 576–1500).

**Parental controls** (`0x000C0000`): `0x00` restriction bitmask (bit 0 global enable, 1 browser, 2 3D display, 3 sharing, 4 online interaction, 5 StreetPass, 6 friend registration, 7 DS Download Play, 8 eShop/EC Applet, 9 distributed videos, 10/11 Miiverse view/post, 31 COPPACS); `0x08` rating system; `0x09` max age (20 = no restriction); `0x0A` secret question type (0–5 predefined, 6 custom); `0x0C` PIN (4 digits, NULL-terminated); `0x14` secret answer UTF-16. `0x00100001` (TWL): PIN at `0xD`, secret answer at `0x11` UTF-16. `0x000C0002`: `0x0000` e-mail registered bool, `0x0001` e-mail plaintext, `0x0102` custom question UTF-16. **Stereo display settings** hard-coded floats: `62.0f`, `289.0f`, `76.80f`, `46.08f`, `10.0f`, `5.0f`, `55.58f`, `21.57f`.

## Savegames

Savegames are DISA containers holding a FAT filesystem; only gamecard saves get extra encryption/wear leveling. SD/NAND saves are plaintext DISA after common SD/NAND decryption.

**Gamecard encryption**: AES-CTR over the DISA container, below wear leveling; the same key Y is used for encryption and DISA CMAC signing.

| FW introduced | Old3DS | Keyslots (enc/cmac) | KeyY method | Repeating CTR |
|---|---|---|---|---|
| initial | Yes | `0x37`/`0x33` | v1 | Yes |
| 2.0.0-2 | Yes | `0x37`/`0x33` | v2 | Yes |
| 2.2.0-4 | Yes | `0x37`/`0x33` | v2 | No |
| 6.0.0-11 | Yes | `0x37`/`0x33` | v3 | No |
| 9.6.0-X | No | `0x1A`/`0x19` | v2? | No |

**Repeating CTR**: keystream period 512 bytes; chunk savegame into 512-byte chunks, discard all-FF chunks, most common chunk = keystream; XOR to decrypt (re-XOR to encrypt).

**KeyY generation** (NCSD partition flags decide):
- v1 (all NATIVE_FIRM-checked flags clear): `0x0` first 8 bytes of plaintext CXI accessdesc signature; `0x8` u32 CardID0 (plaintext cmd `0x90`); `0xC` u32 CardID1 (cmd `0xA0`); Process9 actually reads via encrypted mode with different cmdIDs.
- v2: first `0x10` bytes of SHA-256 over accessdesc signature (8 bytes) + `0x40` bytes from gamecard command (same data GetRomId reads). Enabled via NCSD flag[3] in 2.0.0-2; proper CTR (flag[7]) only from 2.2.0-4; hashed keyY flag likely never used on retail gamecards.
- v3 (6.0.0-11, finalized NCSD images after that release): SHA-256 over accessdesc signature + `0x40` GetRomId ID + `0x8` CXI Program ID + `0x20` ExeFS:/.code hash from decrypted ExeFS header; then AES-CMAC over that hash with keyslot `0x2F` as keyY. The `0x2F` key is initialized during NATIVE_FIRM load via the RSA engine (slot0, bootrom-initialized, overwritten each Process9 RSA verify except NCCH accessdesc); from 7.0.0-13 the same init also initializes a keyslot for new NCCH encryption. Process9 key-init checks a `0x10`-byte block in the `0x01FF8000` region: all-zero → return immediately, else clear it and continue.

**Wear leveling** (CARD1 gamecards only): blockmap at flash offset 0, journal immediately after; initial state from blockmap, then journal applied. V1 for 128KB/512KB chips; V2 for 1MB (uncommon; Pokémon Sun/Moon example). Two unknown 32-bit counters first (increase with writes; likely journal-flush count and/or alloc_cnt wrap count). Blockmap entries: 10 bytes (V1) or 2 bytes (V2), count = `flash_size / 0x1000 - 1`, one entry per `0x1000` sector from physical sector 1. V1 entry: `phys_sec` (bit7 set = initialized with checksums), `alloc_cnt`, `chksums[8]`. V2: `alloc_cnt` first (bit7 = initialized), then `phys_sec` (swapped), no checksums. CRC16 follows blockmap (V1: immediately; V2: at `0x3FE`, zero-padded before); covers all preceding bytes; looks like CRC-16-IBM (modbus), poly `0xA001`, init `0xFFFF`. Journal padded with `0xFF` to `0x1000`; entry = `journal_entry_half entry; journal_entry_half dupe; uint32 uninitialized` (`0xFFFFFFFF` on newer systems); half = `virt_sec`, `prev_virt_sec`, `phys_sec`, `prev_phys_sec`, `phys_realloc_cnt`, `virt_realloc_cnt`, `chksums[8]` (unused in V2). Checksums: each byte = checksum of an encrypted `0x200`-byte block; CRC16 of block, its two bytes XORed to 8 bits.

**Initialization**: all-`0xFFFF` FLASH assumed uninitialized; cartridges initialize default data in place without prompting; `0xFFFFFFFF` blocks = uninitialized (new non-gamecard saves are all `0xFFFFFFFF` until formatted). Observation: fresh SplinterCell3D-Pal save was 128KB of `0xFF` except first `0x10` bytes = letter 'Z'. Fun fact: backups of last partition files and the whole image header appear at "random" locations across saves. Tools: save3ds (FUSE/batch), 3dsfuse (`/output.sav` raw FLASH image; CMAC must be updated separately with `/clean.sav`; old, format-inaccurate), 3DSExplorer (read only, no new encrypted saves), wwylele's 3ds-save-tool (DPFS reconstruction, directory hierarchy).

## Flash Filesystem

NAND flash chips vary in size. Old3DS usable NAND size `0x3AF00000` (943MiB) per NCSD header; New3DS NAND and total partitions `0x4D800000` (1240MiB).

**Physical sizes**: 2DS Toshiba `0x3AF00000` / `0x76000000`; 2DS Samsung `0x3BA00000` / `0x4D800000`; Old3DS Toshiba `0x3AF00000`, Samsung `0x3BA00000`; New3DS Toshiba `0x76000000`, Samsung `0x4D800000` / `0x74800000`. Flash can be read via motherboard pinouts but data is encrypted. Region changing: see linked page; SD redirection: see NAND_Redirection.

**Encryption**: AES-CTR. TWL regions use the TWL NAND keyslot with nonce = SHA-1 of NAND CID byte-reversed; CTR regions use CTR NAND keyslots with nonce = SHA-256 of NAND CID. Keyslot per partition from NCSD partition FS/encryption type. First `0x0B100000` bytes encrypted with TWL keyslot, but before `0x00012E00` only the MBR partition table is TWL-encrypted. New3DS CTRNAND uses a separate keyslot from Old3DS. Re-encrypting another console's NAND image is not sufficient — files in the "nand" partition need modification too.

**NAND structure** (offset / size / FS type / enc type / index / keyslot): `0x0`/`0x200` NCSD header + TWL MBR; `0x00000000`/`0x0B100000`/`0x01`/`0x01`/`0x00`/`0x03` TWL NAND region; New3DS-only `0x00012C00`/`0x200` console-unique encrypted New3DS key-storage; `twln` `0x00012E00`/`0x08FB5200`/`0x03` TWL-NAND FAT16 (DSi); `twlp` `0x09011A00`/`0x020B6600`/`0x03` TWL-NAND PHOTO FAT12 (DSi); `0x0B100000`/`0x00030000`/`0x04`/`0x02`/`0x01`/`0x07` AGB_FIRM GBA savegame (empty unless written; all `0x00`/`0xFF` if AGB_FIRM never launched); `firm0` `0x0B130000`/`0x00400000`/`0x03`/`0x02`/`0x02`/`0x06`; `firm1` `0x0B530000`/`0x00400000`/`0x03`/`0x02`/`0x03`/`0x06` backup; Old3DS `0x0B930000`/`0x2F5D0000`/`0x01`/`0x02`/`0x04`/`0x04` CTR-NAND, with `nand` FAT16 at `0x0B95CA00`/`0x2F3E3600`/`0x04`; New3DS `0x0B930000`/`0x41ED0000`/`0x01`/`0x03`/`0x04`/`0x05` CTR-NAND, `nand` FAT16 at `0x0B95AE00`/`0x41D2D200`/`0x05`.

TWL FAT volume name "TWL", CTR "CTR"; TWL offsets/sizes in the MBR table, CTR info in the NCSD header; CTR-NAND sector 0 has an MBR for the nand FAT16 FS, signature at `+0x1fe`. Unwritten sectors contain only `0x00`/`0xFF`. ARM11 can't access NAND partitions except `twlp`; CTR/TWL descriptors normally disabled for retail CXI; ARM11 sees only `nand:/rw/` (nandrw) and `nand:/ro/` (nandro). Some systems (3DS XL) have a plaintext FAT16 boot record at `0x4000` (not on launch-day systems).

**`0x12C00`** (New3DS keys, sector encrypted with console-unique keyX+keyY generated by the New3DS arm9bin-loader; AES-ECB; plaintext identical across retail (and dev differs from retail)): `0x0` `0x10` normal-key for keyslot `0x11` (generates keyX for other New3DS keyslots via AES-ECB; on 9.6.0-X only for keyslots `0x15`/`0x18`); `0x10` `0x10` 9.6.0-X additional normal-key for keyslot `0x11` → keyslots `0x16`, `0x19`–`0x1F`; `0x20` `0x1E0` unused as of FIRM 9.6.0-X. After arm9bin-loader decrypts, the keyX+keyY keyslot is cleared and the generating memory disabled.

**CTR partition**: `nand/title` structure same as SD except savegames under `nand/data/<ID>/sysdata`; `nand/data` sub-directory name = SHA-256 of movable.sed keyY; data stored cleartext; movable.sed keyY only used for AES MACs of `nand/data/`; `nand/data/<ID>/extdata` = shared extdata, structured like SD extdata. Tree: `__journal.nn_`, `data/<ID>/{extdata,sysdata}`, `dbs`, `fixdata/sysdata`, `private/movable.sed`, `ro`, `rw`, `ticket` (empty; tickets in ticket.db), `title`, `tmp` (usually empty). `ro`: `private`, `shared`, `sys/HWCAL0.dat`, `HWCAL1.dat`. `rw`: `shared`, `sys/{lgy.log (TWL_FIRM errors, ~native.log), LocalFriendCodeSeed_B, native.log (ErrDisp), rand_seed, SecureInfo_A, updater.log}`.

**TWL partition**: mostly like DSi except tickets in CTR FAT FS; `twlp` identical to DSi (`twlp/photo`). `twln/title` like CTR NAND/SD but `.cmd` is cleartext (likely dummy); system-title `/title` data directory absent (DSiWare only); directory names from DSi titleID-High. `twln`: `import`, `shared1`, `shared2/0000`, `sys/{TWLFontTable.dat, log/{inspect.log, product.log}}`, `ticket`, `title`, `tmp`.

## SD Filesystem

SD card stores game data, music, photos, videos. Layout: `sdmc/DCIM`, `sdmc/Nintendo 3DS/<ID0>/<ID1>/{backups, dbs, extdata, title, Nintendo DSiWare}`, `sdmc/Nintendo 3DS/Private`, `sdmc/private/Nintendo 3DS/app`.

- Everything under `sdmc/Nintendo 3DS/<ID0>/<ID1>/` is encrypted with 128-bit AES-CTR, console-unique keyslots initialized from `nand/private/movable.sed`.
- Per-file CTR: SHA-256 of the UTF-16 path relative to `sdmc/Nintendo 3DS/<ID0>/<ID1>/` (path starts with "/", including null null-terminator); `CTRbyte[i] = Hashbyte[i] ^ Hashbyte[16+i]`, i = 0..15. Base CTR fixed per file (never changes across writes), so XORing files can reveal cleartext (e.g. newer file overwriting zeros).
- Files under `nand/data/` use the same keyslot but only for MACs.
- ID0 = first `0x10` bytes of a SHA-256 hash. ID1 = scrambled SD card CID of the card where the directory was created: rotate CID left 8 bits, then move u16s by mapping input→output: 6→0, 7→1, 4→2, 5→3, 2→4, 3→5, 0→6, 1→7.

**Directories**: DCIM — camera photos/videos and browser image downloads; 3D video recording since 3.0.0-5, `.avi` with MJPG frames. backups — SD Title Savedata backups. dbs — encrypted title databases. title — SD-installed title data, console-unique keyslot. Nintendo DSiWare — exported DSiWare. Private — cleartext at `/Nintendo 3DS/Private/<Title ID Low>/`: `00020400` Camera (`phtcache.bin`; rename to 8-digit `.mpo` under `/DCIM` to view), `00020500` Sound (`voice/XX/*.m4a`, XX = 01–10). Other private data: some apps (e.g. Flipnote Studio 3D) create root-level `private/Nintendo 3DS/app/<Game Code>/` (e.g. `JKZP`) with ID-named `.kwz` files and a `!!.lst` file.