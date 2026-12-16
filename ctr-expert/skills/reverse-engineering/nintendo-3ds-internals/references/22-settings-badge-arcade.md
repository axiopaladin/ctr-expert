# 3DS System Settings and Nintendo Badge Arcade

## Nintendo Badge Arcade/PrizeCollection

PrizeCollection is a SARC archive whose root `pc` folder holds `PrizeCollection.xml` plus `ci` and `rt` subfolders (`At`, `CI`, `Ca`, `Cr`, `FO`, `Pr`). All files are Yaz0-compressed.

| Subfolder | File type |
|---|---|
| ci | Crane Instance (`cib`) |
| At | Attachment (`atb`) |
| CI | Crane Icon (`icb`) |
| Ca | Category (`cab`) |
| Cr | Crane (`crb`) |
| FO | Fixed Object (`fob`) |
| Pr | Prize (`prb`) |

`PrizeCollection.xml` indexes all game data: `<Categories>`, `<Cranes>`, `<CraneIcons>`, `<Attachments>`, `<FixedObjects>`, `<CraneInstances>` elements, each with a `count` attribute and `name`-attributed children.

### Crane Instance (`cib`)

Defines a machine set and its components. Header: magic `CIBS` at `0x0`, version `0x3` at `0x4`, file length `0x8`, then start/end address pairs for header data (`0xC`/`0x10`), display names (`0x14`/`0x18`), component names (`0x1C`/`0x20`), and crane instance properties (`0x24`/`0x28`).

| Offset | Size | Description |
|---|---|---|
| `0x2C` | `0x4` | Crane instance ID |
| `0x30` | `0x30` | Crane Instance name |
| `0x60` | `0x30` | Crane name |
| `0x90` | `0x30` | Crane Icon name |
| `0xC0` | `0x4` | Crane availability |
| `0xC4` | `0x4` | Unknown (usually `0x3`?) |
| `0xC8` | `0xC` | Crane color |
| `0xD4` | `0x4` | Crane type |
| `0xE0`–`0xFC` | `0x4` each | Counts: prizes, attachments, fixed objects, on-machine prizes, on-collection prizes, on-machine attachments, on-machine fixed objects, attachment badges |
| `0x100` | `0x1000` | Display names |
| `0x1100` | `0xB40` | Component names |
| `0x1C40` | `0x2440` | Crane instance properties |

- Crane availability (`0xC0`): `0x0` available on crane game, `0x2` available on tutorial crane (`0x1` unknown).
- Crane color (`0xC8`): three float32 RGB values, range 0–1 (`0xC8` red, `0xCC` green, `0xD0` blue).
- Crane type (`0xD4`): `0x0` Standard, `0x1` Hammer, `0x2` Unused, `0x3` Stick, `0x4` Bomb.
- Component names (`0x1100`): prize name at `0x1100` (`0x30`), attachment name at `0x14C0`, fixed object name at `0x1880`, each `0x30` with optional `0x30` entries; lists are zero-indexed for property lookups.
- Crane instance properties: on-machine prize property at `0x1C40` (`0x60`), on-collection prize at `0x23C0`, on-machine attachment at `0x2F00`, on-machine fixed object at `0x3680`, attachment badge property at `0x3E00` (`0x20`). Components may repeat with different properties.
- Component property block (float32 unless noted): `0x0` component index (u32), `0x4` width scale, `0x8` height scale, `0xC` rotation (clockwise), `0x10` width position (zero = left), `0x14` height position (zero = top), `0x18` unknown (~`0.2`?), `0x1C`–`0x28` unknown, `0x2C` gravity (`0x0` = gravity, `0x1` = none), `0x30` `0x30` unknown. Positions reference the 400x240 3DS screen.
- Attachment badge property: `0xC` attachment index, `0x10` badge index, `0x14`/`0x18` attachment width/height position (float32); unions a badge with an attachment.

### Attachment (`atb`)

Magic `ATBS` at `0x0`, version `0x3`; start/end pairs for header data (`0xC`/`0x10`, starts at name), image (`0x14`/`0x18`), A8 data (`0x1C`/`0x20`), collision (`0x24`/`0x28`). Name at `0x2C` (`0x30`), image width `0x5C`, height `0x60`, padding to `0x80`. At `0x80`: ETC1A4 image (`w * h`), then A8 data (`w * h`), then collision data.

### Crane Icon (`icb`), Category (`cab`), Crane (`crb`), Fixed Object (`fob`)

- `icb`: magic `ICBS`, version `0x3`; name at `0x1C` (`0x30`); padding to `0x100`; `0x2000`-byte 64x64 RGB565 image at `0x100`.
- `cab`: magic `CABS`; Category ID at `0x24`, name at `0x2C` (`0x30`), number of badges `0x5C`, number of sets `0x60`; display names at `0x68` (`0x1000`); 64x64 RGB565 category image at `0x2080` (`0x2000`).
- `crb`: magic `CRBS`; crane name at `0x1C`; background image at `0x80`, `0x10000` bytes, 512x256 ETC1 with custom layout: pink (400x240) = background image, red (14x256) = crane overlay, purple/dark red unused.
- `fob`: magic `FOBS`; name at `0x24`, width `0x54`, height `0x58`; ETC1A4 image (`w * h`) at `0x80`, followed by collision data.

### Prize (`prb`)

Magic `PRBS`, version `0x3`; file length "stuck at `0x45XX`, but correct value works". Key fields:

| Offset | Size | Description |
|---|---|---|
| `0x3C` | `0x4` | Badge ID |
| `0x44` | `0x30` | Badge file name |
| `0x74` | `0x30` | Badge category |
| `0xA4` | `0x8` | Title ID it opens (`0xFFFFFFFF` if none) |
| `0xB8`/`0xBC` | `0x4` | Horizontal/vertical tile count |
| `0xD0`/`0xD4` | `0x4` | Full image width/height scale (float32) |
| `0xE0` | `0x1000` | Badge display names |

Image data from `0x1100`: `0x2000` 64x64 RGB565 full-badge image (used in Home Menu if 1x1 tiles) + `0x800` A4; `0x800` 32x32 RGB565 image (Home Menu badge selector) + `0x200` A4; if not 1x1, x*y additional 64x64 and 32x32 RGB565 tile images follow; finally a 128x128 ETC1A4 image (used in game) + A8 data. RGB565 images are followed by their own A4 data; ETC1A4 by A8.

### Language names & collision

- Display names: 16 languages, each a little-endian UTF-16 string in a `0x100`-byte slot, null-padded. Order: Japanese, English, French, German, Italian, Spanish, Chinese (simple), Korean, Dutch, Portuguese, Russian, Chinese (traditional), then 4 unknown.
- Collision data: `0x0` polygon count, `0x4` polygon data (`0x44` each, repeated). Polygon: `0x0` vertex count, then X/Y float32 coordinates in `0x4`/`0x4` steps allocated per `0x40`-byte section; vertices must keep a 2-pixel circular restricted area; remainder null bytes.

## System Settings

Manages settings, System Transfer, and Data Management. All CTR/TWL applications launched by System Settings use `APT:PrepareToDoApplicationJump`/`APT:DoApplicationJump` (e.g. DS INTERNET, System Transfer). Exiting reboots the system instead of returning to the Home Menu.

### Accessible services (last seen v8202)

`fs:USER`, `gsp:Gpu`, `ndm:u`, `APT:A`, `ac:i`, `act:a`, `am:sys`, `boss:P`, `cam:s`, `cecd:s`, `cfg:nor`, `dsp::DSP`, `frd:a`, `gsp::Lcd`, `http:C`, `mic:u`, `news:s`, `nim:u`, `ns:s`, `nwm::EXT`, `nwm::INF`, `nwm::SOC`, `ptm:gets`, `ptm:sysm`, `soc:P`, `soc:U`, `ssl:C`, `y2r:u`, `qtm:s`, `cfg:i`, `hid:SPVR`.

### Data Management

- 3DS: `title.db` is read by the core receiving AM commands, yielding installed title lists, sizes, and `.cmd` file names. Titles passing `.cmd` authentication show ICN data read from the executable NCCH (CXI) plus archived size; failing titles show a placeholder icon (light grey with `?`), name `????????`, and size zero. Deleting removes data from `title.db` and `import.db` and deletes the content directory.
- A NAND-installed title passing authentication but with a fake-signed ticket triggers `svcBreak` on entering Data Management → 3DS | DSiWare (barring patched RSA sig checks), which can lock users out of menus and exploits like Bannerbomb3.
- DSiWare: see DSiWare Exports.

### System Format

Mostly done via `FS:InitializeCtrFileSystem`, which updates the high u64 of the keyY stored in `movable.sed`. SD data (`sdmc/Nintendo 3DS//`) and `nand/data/` become unusable (old keyY) and are deleted. On first entry with a linked NNID, the console asks to connect to the Internet to check whether data can be formatted (may fail if banned); proceeding invalidates the NNID cookie until next sign-in.

### System Updater

Identical to regular System Settings but only system update is accessible. On retail units, launching is required for eShop-type updates on older firmware; selecting "Cancel" shuts down the system. NS launches `SAFE_MODE_FIRM` for this title when UPDATEFLAG is set during boot.

### Parental Controls Master Key algorithms

| FW range | Version | Inquiry length | Notes |
|---|---|---|---|
| 1.0.0-X – 6.3.0-X | v0 | 8 | Wii/DSi-inherited CRC-32 (`0xEDB88320`, XOR-out `0xAAAA`, `0x14C1` added); 3DS uses polynomial `0xEDBA6320` and addition constant `0x1657`. Input: ASCII `"%02u%02u%04u"` (month, day, low 4 inquiry digits); low 5 decimal digits of output u32 = master key. Key is date-valid only. |
| 7.0.0-X – 7.1.0-X | v1 | 10 | HMAC-SHA-256; key in mset `.rodata`, per-region. Digits still MAC-derived; format `"%02u%02u%010u"`; little-endian word read from hash start; low 5 decimal digits = master key. |
| 7.2.0-X – current | v2 | 10 | Key in separate `masterkey.bin` in CVer RomFS; first inquiry digit = region, next two = key version (values ≥ 10; < 10 parsed as v1). Key AES-128-CTR encrypted with a normal mset `.rodata` key; initial counter in `masterkey.bin`. JPN region ID `0` abandoned for `9` (same AES key, reason unknown). |

### ExtData

Root: `icon`, `boss`, `user` (with `Backup.dat`, `MsetExt.dat`).

| File | Details | Size | FW |
|---|---|---|---|
| icon | Stubbed, always image `00000002` | `0x4` bytes | n/a |
| MsetExt.dat | DSiWare Exports Management, max 300 exports; record: offset `0` size `4` game code (LE), `0x4` size `4` reserved; unused entries `0xff` | `0x960` bytes | 2.0.0-2 |
| Backup.dat | SD Savedata Backups, 30 slots; entry: `0x000` `8` reserved, `0x8` `0x800` (0x80*16) 16 UTF-16 title strings, `0x808` `8` Title ID, `0x810` `8` unknown, `0x818` `8` total save data size, `0x820` `0x10` reserved | `0xf5a0` bytes | 6.0.0-11 |

### Launch parameters

`*` = returns to settings menu instead of rebooting.

| Value | Action | | Value | Action |
|---|---|---|---|---|
| `0x01` | Initial setup (system not formatted, music plays earlier) | | `0x75` | StreetPass Management |
| `0x10` | Internet Settings → Connection Settings | | `0x76` | Internet Settings* |
| `0x11` | Internet Settings → Other Information | | `0x77` | Other Settings, second-to-last page* |
| `0x6e` | Internet Settings → Connection Settings | | `0x78` | Touch Screen calibration |
| `0x6f` | Parental Controls | | `0x79` | Circle Pad calibration |
| `0x70` | Parental Controls birthday entry | | `0x7a`/`0x7b` | System Update |
| `0x71` | Data Management | | `0x7c` | Format System Memory* |
| `0x72` | 3DS Software Management | | | |
| `0x73` | 3DS Extra Data Management | | | |
| `0x74` | DSiWare Management | | | |

## Nintendo Badge Arcade

A claw-machine-style game for obtaining badges for the 3DS Home Menu.

### SpotPass usage

Four URLs fetch game data, with `<gameVersion>` = `v130`/`v131`, two-character language codes from config, and `<regionID>`: JPN `j0ITmVqVgfUxe0O9`, USA `OvbmGLZ9senvgV3K`, EUR `J6la9Kj8iqTvAPOq` (all under `https://npdl.cdn.nintendowifi.net/p01/nsa/<regionID>/`):

- `FGONLYT/playinfo_<gameVersion>.dat`
- `data/data_<gameVersion>.dat` — SARC of all game data (machines, Miiverse posts) for a one-week period; updated every Friday at 1:40 AM GMT
- `data/allbadge_<gameVersion>.dat` — SARC of all game badges and machines
- `news/<language>/news_<gameVersion>.dat`

### RomFS

Root folders: `message`, `primitive_renderer`, `region_common`, `region_XXX` (XXX = EUR, JPN, USA; region-specific files like the first badge machine).

- `message`: `boss_EUR`, `boss_JPN`, `boss_USA`, `rom`, each with `XXxx` (region + language) subfolders; dialogues in SARC files. `boss` folders hold default online dialogues (overridable by SpotPass); `rom` holds gameplay and error dialogues. Dialogue uses Format Tags.
- `region_common` (non-region assets): `banner` (per-region game banner, ICN file?), `camera` (animations, Yaz0-compressed BCH), `cfl` (unknown, Mii-related?, Yaz0 BCH), `effect` (`effect_CTR.ptcl`, `elink.elk`), `layout` (UI: `anim`, `blyt`, `timg`), `model` (Yaz0 BCH), `scene` (unknown, scene-related?, Yaz0 BCH), `shader` (Yaz0 BCH), `sound` (`center.bcsar`, `center.bkas`, `dspaudio.cdc`, `stream/` with `<name>.aac` and `<name>.bcstm`).

### ExtData

Files: `addSaveData`, `allbadge.sarc` (PrizeCollection structure; register of badges from `data_<gameVersion>.dat`?), `boss.sarc` (the SpotPass `data_<gameVersion>.dat`), `savedata`.

`boss.sarc` root: `message`, `post`, `sharc`, `talkpic`, `xml`, `Schedule.xml`.

- `message/boss_XXX/XXxx/boss/slotAXX/` (A = letter, XX = numbers): `BossText.msbt`, `Emergency.msbf`, `HallAd.msbf`, `PaidTalk.msbf`, `PostComment.msbf`, `RetnHall.msbf`, `StartUp.msbf`, `ThemeShop.msbf`, `Training.msbf`.
- `post`: per-SARC `Image.jpg`, `Mii.Etc1_a4` (128x128), `post.xml` — a `DistributablePost` element with `Name` (Mii name) referencing the image files.
- `sharc`: PrizeCollection files for the active week, named by start/end dates in yy/mm/dd separated by underscore, e.g. `221215_221222.sarc` (Dec 15–22, 2022).
- `talkpic`: promotional images shown on the hub, each SARC holding a same-named folder of images.
- `xml/talkpic/TalkPic.xml`: `<TalkPicSet>` with `<TalkPic>` attributes `Key`, `Arc`, `Width='512'`, `Height='256'`, `Format` (`Etc1`, `Etc1_a4`, or `Rgb565`), `Type='400x240'` (original resolution?), `Path`.
- `Schedule.xml`: `<FileItems>`/`<FileItem>` entries with `<DateStartText>`/`<DateExpireText>` (`YYYYmmdd`), `<ColorText>` (e.g. `#aaaaff`), `<Comment>`, `<RegexSetName>`, regex `<Expression>`, and Key/Value/Output variable mappings. RegexSetName values:

| RegexSetName | Key | Value |
|---|---|---|
| MessageDir | `Boss/` | `boss/slotAXX/` |
| TalkPicTex | `TalkPicTex/` | `TalkPicTex/` |
| TalkPicXml | `TalkPicXml/` | `TalkPicXml/` |
| PrizeCollection | `sharc/pc00.sarc` | `sharc/YYmmdd_YYmmdd.sarc` |
| Post | `post/PostXX.sarc` | `post/.sarc` |
| BonusStage | BonusStageName | — |
| DefaultStage | DefaultStageNameXXX | — |

BonusStage/DefaultStage define the crane instances available each day of the week; bonus catchers are also available as a practice crane.

## Nintendo Badge Arcade/MSBT

MSBT files drive Badge Bunny's dialog and animations. They load via BOSS from a large downloaded SARC at `/message/boss_REGION/LANG/slotID`. General MSBT reference: Nintendo-File-Formats wiki and mk8.tockdom.com.

### Control tag format

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x2` | Magic, always `0E00` |
| `0x2` | `0x2` | Tag group ID |
| `0x4` | `0x2` | Tag ID |
| `0x6` | `0x2` | Data size |
| `0x8` | data size | Data |

Known tag group: `2` = Badge Bunny (?). Its tag `0x0` = Play Action (data = Action ID).

### Badge Bunny action IDs (incomplete list)

| Action ID | Name | | Action ID | Name |
|---|---|---|---|---|
| `121414CD` | Flames | | `002020CD` | Laugh (Small) |
| `111313CD` | Pounce | | `192121CD` | Laugh (Slapping) |
| `00302ECD` | Shocked | | `002828CD` | Head Shake |
| `003432CD` | Disappointed | | `1D2727CD` | Clap Explain |
| `030505CD` | Shake My Hand | | `020404CD` | Awkward |
| `181F1FCD` | Chop Explain | | `003937CD` | Flushed |
| `001B1BCD` | Shimmer | | `000000CD` | Arms Crossed |
| `001818CD` | Clapping | | `1E2A2ACD` | Right Hand Slap |
| `171D1DCD` | Music Note Burst | | | |

### Recommended colors

RGBA; alpha ignored by the game, always `FF`.

| Color | Value | Note |
|---|---|---|
| Red | `FF0000FF` | General highlighting; game names in the Miiverse Gallery |
| Green | `009B00FF` | Rare; mainly Miiverse Gallery |
| Blue | `0000FFFF` | Character names; themes in the Miiverse Gallery |

Example raw blocks (from the source): a color example encoding "Normal " then tags `0E 00 00 00 03 00 04 00` with RGBA payloads `FF 00 00 FF` ("Red"), `00 9B 00 FF` ("Green"), `00 00 FF FF` ("Blue"); and a font-scale example using tag group `02 00`, tag `02 00` with UTF-16 payloads `tSize 74`, `TSize 54`, `4Size 34`.

## Nintendo Badge Arcade/Format Tags

This page is a redirect: `#REDIRECT Nintendo Badge Arcade/MSBT`. Dialogue format tags are covered on the MSBT page above.