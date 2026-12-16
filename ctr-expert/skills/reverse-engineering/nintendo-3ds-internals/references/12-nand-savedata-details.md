# 3DS NAND Files and Savegame Details

## BOSS Savegame

BOSS (sysmodule savegame, SaveID `0x00010034`) stores application session/task data in flat files with no directories.

### BOSS_A.db — app/session database
- Header: `0x0` size `0x4`, magic `0x12348000`; followed by an array of `0x800`-byte data entries.
- Entry layout: `0x0` `0x10` EntryHeader, `0x10` `0x120` TitleInfo, `0x130` `0x304` Certs, `0x434` `0x4` u32 unknown/unused, `0x438` `0x3C8` padding.

| Struct | Key fields (offset/size) |
|---|---|
| BOSS_A_EntryHeader | `0x0` u64 Program ID; `0x8` bool Valid; `0x9` u8 Version (latest 3); `0xA` `0x6` padding |
| BOSS_A_TitleInfo | `0x0` u64 Program ID; `0x8` u8 Session maker (1=User, 2=Privileged); `0x9` bool Optout; `0xA` bool Arrival; `0x10` `0x20` StorageEntry; `0x30` `0xF0` unknown |
| StorageEntry | `0x0` bool Registered; `0x1` u8 MediaType (0=NAND, 1=SD); `0x2` u16 Entry ID; `0x4` u32 Storage size; `0x8` u64 Extdata ID; `0x10`+ unknown fields |
| BOSS_A_Certs | `0x0` u8 Root CA count (stubbed to 0); `0x4` `0x100` Root CA path; `0x104` `0x100` client cert path; `0x204` `0x100` client cert key path |

### BOSS_SS.db — static task info
- Magic `0x12348000` at `0x0`; array of `0xC00`-byte entries, index-matched to BOSS_SV.db.
- Entry: `0x0` `0x4` EntryHeader (u8 Version, latest 3), `0x4` `0x7D4` TaskActionConfig, `0x7D8` `0xC` TaskOptionConfig, `0x7E4` `0x60` TaskQueryConfig (QueryField[3]), `0x844` `0x3BC` padding.
- TaskActionConfig highlights: `0x0` ActionCode, `0x1` FS Root CA, `0x2` FS Client Cert, `0x3` ApInfoType, `0x5` CfgInfoType, `0x8` Property `0x16`, `0xC` Property `0x8`, `0x10` Property `0x3B`, `0x14` file handle, `0x18` `0x200` action data, `0x218` `0x200` URL, `0x418` `0x360` HeaderFields, `0x790` Root CAs, `0x7AC` `0x40` Property `0x15`.
- TaskOptionConfig: bytes 0x18/0x19/0x1A properties plus u32 Properties `0x1B`, `0x1C`.

### BOSS_SV.db — variable task info
- Magic `0x12348000`; `0xC00`-byte entries index-matched to BOSS_SS.db.
- Entry: `0x0` `0x20` EntryHeader, `0x20` `0x10` TaskPolicyConfig, `0x30` `0x78` TaskStatusInfo, `0xA8` `0x1E0` Unk1, `0x288` `0x5A8` Unk2, `0x830` `0x108` Unk3, `0x938` `0x2C8` padding.
- BOSS_SV_EntryHeader: magic bytes `0x41 0x01 0x01`, u8 Version (latest 3), u64 Program ID at `0x10`, char[8] Task ID at `0x18`.
- TaskPolicyConfig: PriorityLevel, SchedulingPolicy, TaskPermission, u32 TaskTargetDuration, Interval, Count.
- TaskStatusInfo: u64 LastSuccessfulTimestamp, TaskStateCode, TaskServiceStatus, TaskResultCode, u32 CommErrorCode, various Properties (`0x29`, `0x1E`, `0x1F`, `0x22`, `0x25`–`0x2E`, `0x2C`, `0x24`), char[64] LastModifiedHeader.
- Unk1 holds task type at offset `0x3` (0=Normal, 1=Immediate, 2=Background immediate); Unk2 embeds a StorageEntry at `0x228`.
- Page also lists (empty): BOSS_PH_INFO.db, BOSS_PM_INFO.db, BOSS_SP_INFO.db.

## PTM Savegame

PTM (SaveID `0x00010022`) savegame FS:

- **Pedometer.dat** — daily step log; each entry is u32 timestamp + u16 total steps.
- **PlayHistory.dat** — play log for every title (incl. Home Menu/applets). Fixed size `0xD5DE8` bytes; max `0x11D28` entries. Header: `0x0` start entry index, `0x4` total entries, `0x8` `0xD5DE0` array of `0xC`-byte entries. First entry = oldest, last = newest.
- Entry: `0x0` TitleID-high, `0x4` TitleID-low, `0x8` log info (bits 1–4) + 28-bit timestamp (bits 5–32), minutes since 2000-01-01 (max ≈ 2510-05-20 12:15).
- Regular entries flag bits (LSB first): bit 1 open/close, bit 2 full app/applet, bit 3 launch-quit/resume-suspend (bit 4 always 0). Examples: `0000` fresh launch, `0101` suspended not closed, `0100` resumed, `0001` fully closed; `0010` applet launch, `0111` applet suspended, `0110` applet resumed, `0011` applet closed.
- Special entries use TitleID `FFFFFFFFFFFFFFFF` (8 × `0xFF`); 4 info bits as one value: `0000` DS(i) BC mode start, `0001` DS(i) BC end, `0111` unknown (before "SAFE_MODE System Updater"), `1000` sleep start, `1001` sleep end, `1010` 3DS services stopped (shutdown / DS Mode launch), `1011` clock change start (original time), `1100` clock change end (new time).
- Patterns: booting Home Menu logs Home Menu launch (`0010`); launching an app logs Home Menu suspended (`0111`) then app launched (`0000`); power-off writes `1010` after any still-running apps' `0001` entries (not always, never for Home Menu); DS(i) launch writes app `0000` + special `1010`, then special `0000`, and `0001` on close; stray/duplicate logs occur (mostly Home Menu) and are safe to ignore; sleep alone does not suspend open apps.

## FRD Savegame

Friends sysmodule (SaveID `0x00010032`). Structure: `config` + one `<Local Account ID>` directory per account (multi-account supported though generally unused), each with `account`, `friendlist`, `mydata`.

- **config**: `0x00` magic `"FPCF"`, `0x04` magic number `0x20101021`, `0x08` `0x8` padding, `0x10` u32 Current Local Account ID.
- **account**: magic `"FPAC"` + `0x20101021`; `0x10` Local Account ID, `0x14` PrincipalID, `0x18` `0x8` LocalFriendCode, `0x20` 16-char UTF-16 NEX password (+NULL), `0x42` 8-char UTF-16 PrincipalID HMAC (+NULL, NASC login), `0x54` NASC env (0=Production, 1=Testing, 2=Development), `0x55` server type letter, `0x56` server type number.
- **mydata**: magic `"FPMD"` + `0x20101021`; `0x10` My NC Principal ID, `0x14` MoveCount, `0x18` change bit flag, `0x1C` `0x3` preferences, `0x20` `0x10` favorite title GameKey, `0x30` 16-char UTF-16 message, `0x52` first byte of LocalFriendCodeSeed, `0x58` `0x8` Profile, `0x60` u64 LocalFriendCodeSeed, `0x68` 12-char UTF-16 MAC digits, `0x82` 15-char UTF-16 serial (no check digit), `0xA2` 10-char UTF-16 display name, `0xBB` `0x60` Mii data.
- Change bit flags: `1` Game Key, `2` game mode description, `4` join availability, `8` matchmake system type, `16` join game ID, `32` join game mode, `64` owner PID, `128` join group ID, `256` application argument.
- **friendlist**: magic `"FPFL"` + `0x20101021`; `0x10` array of up to 100 × `0x100`-byte friend entries: FriendKey `0x10`, NC Principal ID `0x10`, relationship, profile, GameKey `0x20`, message `0x30`, NEX timestamps (comment `0x58`, Mii `0x60`, seen online `0x68`, added `0xE8`), Mii `0x70` (`0x60`), display name `0xD0`, profanity flag `0xE6`, Mii charset `0xE7`; `0xF0`/`0xF8` duplicate the `0x58`/`0x60` timestamps.

## SD Savedata Backups

- Introduced in firmware `6.0.0-11`; back up SDMC-installed title savedata to up to 30 slots via Home Menu or System Settings.
- Location: `sdmc:/Nintendo 3DS///backups`, structure `backups/XXX/<Application TitleID>/` where XXX is a 3-digit hex slot (`000`–`01d`); the title dir verbatim-backups the title's `data` directory.
- One savedata per slot; slots recorded in `Backup.dat` (slots recreated from files if `Backup.dat` is damaged).
- Restrictions: some saves back up only when the title is deleted and restore only once; GBA titles cannot be backed up at all (reason unknown). Triggered by a flag in the title's icon, or by the title SaveID being in `ctr_backup_black_list` in the NS CFA (a Unique-ID blacklist).
- Blacklisted examples — regular 3DS: Pokemon Mystery Dungeon (`000950`/`000ba8`/`000ba9`), Pokemon X/Y (`00055d`/`00055e`), Cubic Ninja (`000343`/`000465`/`0004b3`), Monster Hunter 3G (`000481`/`000ae4`/`000b1d`), Monster Hunter 4 (`0004b5`, added `6.3.0-12`), Animal Crossing: New Leaf (`000862`/`000863`/`000864`), Fantasy Life, Dillon's Rolling Western, Zen Pinball 3D, and others.
- Blacklisted VC titles: F-Zero Maximum Velocity (`000748`–`00074a`), Mario Kart Super Circuit, Wario Land 4, Yoshi's Island, Metroid Fusion, WarioWare Inc, Kirby & The Amazing Mirror, Mario vs Donkey Kong, Fire Emblem: The Sacred Stones, Zelda: The Minish Cap (sequential per-region IDs).
- An "Unsorted" list adds ~35 more UniqueIDs (e.g. `0008c3`/`0008c4` Tomodachi Life US/EU, `0007fc` Zen Pinball 3D US, `000a27` Monster Hunter 3G Data Shuusei Program JP).

## CECD Savegame

CECD (SaveID `0x00010026`) mailbox/CEC system save (`CecDataPathType`). Tree: root `eventlog.dat` plus `CEC/` (type 10) containing `MacFilter___`, `MBoxList____` (1), and `<8-digit ID>` dirs (11) each with `MBoxInfo____` (2), `MBoxData.<3-digit>` files (100+n), `InBox___` (12, `BoxInfo_____` type 3, `_<12-char ID>` type 6) and `OutBox__` (13, `BoxInfo_____` 4, `OBIndex_____` 5, `_<12-char ID>` 7).

- **MBoxList____**: `0x00` magic `0x6868`, `0x04` version (always 1), `0x08` box count, `0x0C` 16×24 box names (16-char, null-padded).
- **MBoxInfo____**: `0x00` magic `0x6363`, `0x04` Title ID, `0x08` Private ID (arbitrary app-chosen; `0x00000000`, `0x00000001`, `0xFFFFFFFF`, `0xAABBCCDD` observed), `0x10` `0x20` HMAC key, `0x34` last-access timestamp, `0x40` notification dot, `0x44` last-received timestamp.
- **MBoxData**: `.001` icon; `.010` null-terminated UTF-16 game title; `.050` 8-byte title ID.
- **BoxInfo_____**: `0x20` header + array of `0x70`-byte message-header copies. Header: `0x00` magic `0x6262`, `0x04` file size, `0x08` max box size, `0x0C` current box size, `0x10` max message count, `0x14` current count/array size, `0x18` max batch size, `0x1C` max message size.
- **_<12-char ID>** message files: base-64 message-ID name; `0x70` header + extra headers + body + `0x20` HMAC(?). Header: `0x00` magic `0x6060`, `0x04` message size, `0x08` header size, `0x0C` body size, `0x10` Title ID, `0x14` Title ID 2?, `0x18` Batch ID, `0x20` `0x8` Message ID, `0x2C` Message ID 2 (reply-to), `0x34` flags, `0x35` send method, `0x36` is unopen, `0x37` is new, `0x38` sender ID, `0x48`/`0x54`/`0x60` sent/received/created timestamps (`0xC` each), `0x6C` send count, `0x6D` forward count, `0x6E` user data.
- Extra headers: `0x00` type, `0x04` data size, `0x08` data; types: `1` ?, `2` icon, `3` game name, `4` info text, `5` region?.

## System SaveData

NAND savedata: `nand:/data/<SaveID-High>/sysdata/<SaveID-Low>`-style paths; SaveID-High normally `00000000`. fs:USER access is governed by exheader `accessinfo` and `systemsavedataid` (8 bytes = two SaveID-Low words, normally only the first used; all-zero when no access; a specific accessinfo bit grants access to all system savedata).

- SaveIDs: system modules `0x00010000 | uniqueID`; other system processes/applications `0x00020000 | uniqueID`.
- System module savedata: `0x0001000F` FS (SEEDDB/TITLETAG), `0x00010011` FS Anti Savegame Restore, `0x00010015` AM, `0x00010017` Config, `0x00010022` PTM, `0x00010026` CECD, `0x0001002C` NIM, `0x00010032` Friends, `0x00010034` BOSS, `0x00010035` News, `0x00010038` Act, `0x00010040` NFC.
- App/applet savedata (JPN/USA/EUR): error applet `0x000200C5` (same all regions); Home Menu `0x00020082`/`0x0002008F`/`0x00020098`; Instruction Manual `0x00020086`/`0x00020092`/`0x0002009B`; Game Notes `0x00020087`/`0x00020093`/`0x0002009C`; Old/New3DS Browser `0x00020088`/`0x00020094`/`0x0002009D`; Friend List `0x0002008D`/`0x00020096`/`0x0002009F`; New3DS Browser extra `0x000200BB` (only `t.bin`, size `0xadf80`, full browser history: URL, UTF-16 title, icon gfx); olv/Miiverse `0x000200BC`/`0x000200BD`/`0x000200BE`; mint `0x000200C6`; System Settings `0x00020200`/`0x00020210`/`0x00020220`; Activity Log `0x00020202`–`0x00020222`; Camera `0x00020204`; Sound `0x00020205`; Mii Maker `0x00020207`; StreetPass Mii Plaza `0x00020208`; eShop `0x00020209`; System Transfer `0x0002020A`; Nintendo Zone `0x0002020B`; Face Raiders `0x0002020D`; AR Games `0x0002020E`; act/NNID `0x000202BF`/`0x000202C0`/`0x000202C1`; microSD Management `0x00020231`/`0x00020241`/`0x00020251`.

## Nand/private/movable.sed

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x4` | Magic `"SEED"` |
| `0x4` | `0x4` | If u8[1] nonzero, an extra `0x20`-byte AES-MAC block exists at file end; if zero, u8[0], u8[2], u8[3] must be zero |
| `0x8` | `0x110` | Copied from Nandrw/sys/LocalFriendCodeSeed_B (or _A); last 8 bytes (LocalFriendCodeSeed) become first 8 bytes of AES keyY |
| `0x118` | `0x8` | Higher 8 bytes of keyY |
| `0x120` | `0x20` | Written on System Format; factory movable.sed is only `0x120` bytes; last `0x10` bytes = AES-MAC over SHA256 of first `0x130` bytes (same keyslot as NAND dbs), verified before RSA |

- keyY is the console-unique part of the 3 keyslots for everything under `sdmc/Nintendo 3DS//` and `nand/data/` (SD: encryption + AES MACs; NAND: AES MACs only). Transferred during System Transfer; the high u64 is updated on the source console during System Transfer and System Format.
- Always exists on retail/dev units (factory-written). Read failure executes `svcBreak` on code-path return `0xC8804464`; system then falls back to an in-memory keyY (last 8 bytes loaded from the u64 following it). On dev units, file-read failure (any error code) or RSA verification failure executes `svcBreak` (brick); RSA failure on retail also bricks.
- ID0 for `sdmc/Nintendo 3DS//` and `nand/data/` = first `0x10` bytes of SHA256(keyY), via `snprintf(outdirname, maxlen, "%08x%08x%08x%08x", hashword[0..3])` — i.e. first half of SHA-256 of bytes `0x110`–`0x11F` with the four u32s byte-flipped.
- Observed twice on unmodified Old 3DS Europe retail units (FW `1.0.0-0E`, serials starting `CEM10`, SoC mfg 2010, never formatted) with the `0x120+` part left uninitialized yet working; cause unknown.

## Save Data Transfer Tool

- eShop tool transferring savegames from gamecard → SD-installed eShop version (source must be gamecard, destination SD); gamecard save files are deleted after transfer.
- Downloads a blacklist of non-transferable titles to extdata with SpotPass on each load; payload may contain hashes.
- Implementation uses FSUSER commands (possibly savedata-transfer related); includes `FS:OpenFileDirectly` code with archive `0x567890B2`.
- ExtData FS: `root/icon`, `root/boss/FGONLYT00.tmp`, `root/user`. `icon` duplicated from ExeFS (always image `00000002`), `0x36c0` bytes, downloaded plaintext. `FGONLYT00.tmp` stores fairy_bl.lrc data, `0x21c` bytes, FW `5.0.0-11`.

## MicroSD Management

- New3DS-only system app (launched from System Settings) for microSD data transfer New3DS↔PC over SMB; asks for username, password, workgroup; stored in savedata.
- Works on non-Windows if the PC name is changed — the app hardcodes a PC-name check (DRM, purpose unknown).
- Savedata `/Mcopy.dat`, at least `0x68` bytes: `0x0` u32 unknown (usually 1), `0x4` u32 unknown (usually 1), `0x8` `0x20` wifi AP SSID, `0x28` `0x10` SMB device name, `0x38` `0x10` workgroup, `0x48` `0x10` username, `0x58` `0x10` password.

## Twln/shared2/0000

- 2 MB disk image, raw FAT12 partition, internal voice-memo storage; proprietary format, DSi-backwards-compatible but not with most 3DS voice-memo software. Import/export via Nintendo 3DS Sound.
- Any 3DS-mode app mounting shared extdata `f0000002` can access files in M4A format (no folders), per SD naming conventions.
- Filename example `voice17160418224621005020000.dat`: field 1 = grid position (`00`–`17`), then year, month, day, hour, minute, second, `?`, color (`00` red, `10` orange, `20` yellow, `30` green, `40` blue, `50` purple), icon (`10` regular bubble, `20` "shout" filter-edited, `30` square speed/pitch-edited), creator ID (`000` = Nintendo 3DS Sound, `001` = DSi Sound). DSi Sound reformats the partition if creator-000 files are found.

## DSaveManager

- PC utility by crediar, version `0.2` (download via web.archive.org, crediar.no-ip.com DSMv0.2-cred.rar). Transfers DS/3DS savefiles over WLAN to a PC. FLASH code thanks to Erant.
- v0.2 changelog: improved UI, restore from FAT, better 3DS FLASH savefile size detection.
- Usage: set up WFC via a game; set PC IP in `dsm.ini` (trailing newline); load `DSM.nds` on DS/DS Lite; follow onscreen instructions.
- Caution: restore is not working for some 3DS games — always re-dump and verify restored saves.

## Nandrw/sys/SecureInfo A

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x100` | RSA-2048 signature over the following `0x11` bytes |
| `0x100` | `0x1` | Region |
| `0x101` | `0x1` | Normally zero |
| `0x102` | `0xF` | ASCII serial number without check digit |

- Region values: `0` JPN, `1` USA, `2` EUR, `3` AUS (used for system-update SOAP; unused elsewhere; applet AppIDs same as JPN?), `4` CHN, `5` KOR, `6` TWN.
- NIM uses `"AUS"` for value `3` in SOAP requests, but the server returns no titlelist; on AUS consoles the field is set to EUR instead.
- Dev-system RSA private key is embedded in the dev system updater package so region can be changed.

## Nandrw/sys/LocalFriendCodeSeed B

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x100` | RSA-2048 signature over the following `0x10` bytes |
| `0x100` | `0x8` | Normally zero? Byte `0x101` is `0x01` on devkits |
| `0x108` | `0x8` | LocalFriendCodeSeed |

- Same LocalFriendCodeSeed data that PSPXI:GetLocalFriendCodeSeed retrieves from memory. The whole file is copied to movable.sed, so it becomes the first 8 bytes of keyY there.

## Twln/sys/log/inspect.log

- Text file (Unix line endings) generated during manufacturing by CTRAging (also the preferred viewer).
- Contains the MAC address, serial number, region number, and manufacturing date.

## Anti Savegame Restore

- Page content is a redirect to the Filesystem_services § Anti Savegame Restore documentation (see System SaveData: FS module savedata `0x00010011`).