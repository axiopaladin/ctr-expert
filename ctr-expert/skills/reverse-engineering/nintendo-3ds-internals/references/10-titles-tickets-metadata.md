# 3DS Titles, Tickets and Metadata

## Titles

- Title-based organization like Wii/DSi. 'Title ID', 'Partition ID' and 'Media ID' are interchangeable. Region info is not stored in Title IDs, but regions appear sequential (JPN, USA, EUR, KOR, CHN; 3DS adds TWN).
- **TitleID structure**: `0xCCCCABCDLLLLLLRR`
  - `CCCC` = console platform: `5`=WiiU, `4`=3DS, `3`=DSi, `1`=Wii.
  - `ABCD` = content category of the title (Demo, DLPChild, etc.).
  - `LLLLLL` = unique ID for CTR titles; TWL converted titles use `SSLLLL` (`SS` = old DSi title identification made redundant by `ABCD`; `LLLL` = TWL unique ID).
  - `RR` = Title ID Variation.
- **Content category** (u16 collection bitmask): Normal `0x0`, DlpChild `0x1`, Demo `0x2`, Contents `0x3`, AddOnContents `0x4`, Patch `0x6`, CannotExecution `0x8`, System `0x10`, RequireBatchUpdate `0x20`, NotRequireUserApproval `0x40`, NotRequireRightForMount `0x80`, CanSkipConvertJumpId `0x100`, TWL `0x8000`. TWL masks are carried over from original TWL bitmasks (ignoring `0x8000`), so TWL system titles have bitmask `0x8001`. System titles (TWL and CTR) are eligible for System Update. Bitmask `0x4000` appears reserved (renders TWL and System bit masks useless).
- **Unique ID ranges** by title type (known for developer titles; retail *appears* to follow; enforcement on retail units unknown):

| Title type | Unique ID range |
|---|---|
| System | `0x0` - `0x2FF` |
| Application | `0x300` - `0xF7FFF` |
| Evaluation | `0xF8000` - `0xFEFFF` (?) |
| Prototype | `0xFF000` - `0xFF3FF` |
| Developer | `0xFF400` - `0xFF7FF` (?) |

  Prototype-range titles appear on the home menu after install without the gift fanfare.
- ProgramID/titleID low bitmask `0xF0000000` (uniqueID bitmask `0xF00000`) relates to which hardware the title may run on; 3DS code tends to clear it; normally zero. Value `0x2` = New 3DS only (programID-low `0x20000000` / uniqueID `0x200000`).
- **RR variation** enumerates titles from the same category + unique ID:
  - CTR system titles: two copies of most modules/applets/archives for NATIVE_FIRM vs SAFE_MODE_FIRM; `02` = System Title (core version `0x2`), `03` = SAFE_MODE System Title (core version `0x3`). On retail, SAFE_MODE ARM11 CXI titles can't be launched (system core version ≠ CXI exheader core version).
  - Only most non-Normal Applications are known to use variation.
  - Dev Menu installs CTR Applications with variation `0x02` to the CTR NAND.
  - Ignored for TWL titles; the value is carried over from the original TWL title ID and used for region lock.
- **Versions**: `v##` = `0xHHHH` = binary `0bBBBBBBBB...`: 6 bits Major (matches NCCH remaster-version), 6 bits Minor, 4 bits Micro ('Build' in some contexts). Example: v2069 (from `000400DB00017302`) = `0b000010 000001 0101` → v2.1.5. The CVer build stored in the title's RomFS has always been zero (at time of writing) regardless of the TMD build — account for this when predicting firmware version.
- **Locations**: NAND title data `nand/title`; SD `sdmc/Nintendo 3DS///title`; save data `nand/data//sysdata` (collapsed path segments = ID0/ID1 dirs). ID0 = first `0x10` bytes of a SHA256 hash; ID1 is generated from the SD card CID. SD title data is encrypted with console-unique keyslots; NAND title data is cleartext. Base CTR for files under `/title` is likely based on the `/title` path (similar to extdata), unique per titleID + filename, and never changes after file creation.
- **Update flow**: a newer install writes the new `.app`, `.tmd`, `.cmd` (and `.ctx` for NAND titles) to `/title`; old files are not yet deleted. On finalize, info from import.db is moved to title.db, then old `/title` files are deleted.
- **Layout** (NAND and SD non-DLC): `<Title ID High>/<Title ID Low>/00000000.ctx`, `content/<ContentID>.app`, `content/<ContentID>.tmd`, `cmd/<ContentID>.cmd`, `data/00000001.sav`. DLC example root: `0004008C`.
- **`.tmd`**: Content ID is a u32, initially `00000000`, +`0x1` per title update. Decrypted TMD on Nintendo's CDN: `http://nus.cdn.c.shop.nintendowifi.net/ccs/download/TitleIDhere/tmd.OptionallyTitleVersionHere`. The CDN TMD has a certificate chain appended at the end; removing it yields the 1:1 decrypted TMD. After install the `.tmd` is redundant (data imported into title.db and `.cmd`) but kept as reference.
- **`.app`**: NCCH files; Content ID taken from the TMD; several NCCHs possible (e.g. `.CCI`: executable CXI plus non-executable CFA like the electronic manual and DLP Child containers). The Content Index of the `XXXXXXXX.app` in the TMD determines function (not for DLC): `0000` = Main Executable (.CXI; CFA for System Data Archives), `0001` = Home Menu Manual (.CFA), `0002` = DLP Child Container (.CFA). CDN NCCHs exist but are encrypted; decrypting them requires the title's ticket and the common key specified by an index in the ticket. Deleting/renaming the manual `.app` breaks the manual; deleting/renaming the executable `.app` prevents the application from loading and the 3D Banner does not show (banner is loaded from the executable NCCH each home-menu load, not cached like icon and name).
- **`.cmd`**: Content ID initially `00000001`, +`0x1` each time `.app` files are added/removed. Contains data taken from the TMD. title.db holds the `.cmd` Content ID but no hash of the `.cmd` — part of installed-title DRM. AES-CMACs (including the last `0x10` bytes of the header) are used only for SD titles, NAND download-play titles, and non-system DSiWare titles; for others they are all-zero:

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x4` | .cmd ContentID (filename; start of header) |
| `0x4` | `0x4` | Number of AES-CMACs and Content IDs in first list (X) |
| `0x8` | `0x4` | Number of Content IDs in second list (Y) |
| `0xC` | `0x4` | Unknown, usually (always?) 1 |
| `0x10` | `0x10` | AES-CMAC over first `0x10` |
| `0x20` | `0x4 * X` | Installed Content IDs in Content Index order; missing contents replaced with `0xFFFFFFFF` |
| `0x20 + 0x4 * X` | `0x4 * Y` | Installed Content IDs in ID-name order |
| `0x20 + 0x4 * (X + Y)` | `0x10 * X` | AES-CMACs for each content in the first list |

  The number of AES-CMACs depends on the highest installed Content Index (5 contents, only 1 and 3 installed → 3 MACs, 2nd unused). SD contents: MAC over the NCCH header without the signature (`0x100`-`0x1FF`) plus Content Index and Content ID (both u32), SHA256'd, then AES-CMAC with the SD/NAND AES-CMAC key. TWLNAND contents (even SRL): same process with the keyslot for NAND dbs.
- `00000001.sav` = the title's savegame; renaming causes the home menu to hang while launching; modifying causes the usual save corruption errors.
- `00000000.ctx` = temporarily stored on SD while an eShop title downloads, deleted after; contains an `AP0000000000000000` cert used to sign the data following the cert, signed by the CTCert; the unknown signed data is likely an ECDSA public key. NAND CTR/TWL titles also have `.ctx` under `/title`, but in the completely different CTXT format. NAND/SD `.ctx` files only exist for titles whose installation is not yet finalized (e.g. an unfinalized system update).
- **DLC titles**: all DLC content for a title installs under the same Title ID (DLC add-ons are usually separate purchases), so any combination can be installed; DLC can receive 'updates' (more content and/or bug fixes); individual DLC content is managed only from within the application. DLC NCCH contents are split into directories per Content Index starting at `00000000`, one directory per 256 contents, all created upon install (some may be empty). The `.tmd` is not modified by the 3DS and covers all DLC content (installed or not); the `.cmd` lists all installed DLC NCCH content and its Content ID changes every install/removal.
- **Other-model system titles**: finalizing an already downloaded Old3DS system-title install onto a New3DS NAND image with New3DS NATIVE_FIRM deletes the New3DS version (TID-low bitmask `0x20000000`). Where this is implemented is unknown (might be NIM, AM, or AMXPXI).

## Title Database

- DBs relating to install/usage/management of installed titles; located at `nand/dbs` and `sdmc/Nintendo 3DS///dbs`. ID0 = first `0x10` bytes of a SHA256 hash. SD-card title installation was introduced in 2.0.0-2; SD dbs files follow the general SD filesystem encryption. These are DIFF containers without external IVFC level 4 (all data duplicated in the container); only the inner content is described here. SD files are created (via AM) only if missing at eShop startup / network init (before the "system update required" dialog). The NAND/SD `/dbs` images are loaded by the ARM9 while NATIVE_FIRM boots.

| Filename | CTR-9DB0 ID | SD card | CTR-NAND | Description |
|---|---|---|---|---|
| ticket.db | `0x0` | No | Yes | Installed tickets (NAND and SD) |
| certs.db | `0x1` | No | Yes | Certificate chain used to verify TMDs and other certificates |
| title.db | `0x2` | Yes | Yes | Entries for all installed titles (TWL & CTR); each DB covers titles on its medium |
| import.db | `0x3` | Yes | Yes | Entries for titles/versions not yet installed, ready for transfer to title.db (Automatic Update uses this) |
| tmp_t.db | `0x4` | No | Yes | Temporary title DB; one entry for the currently installed Download Play Child |
| tmp_i.db | `0x5` | No | Yes | Like import.db, used with tmp_t.db to install Download Play Children |

- Inner content: pre-header of size `0x80` identifying the Database Type, then a BDRI container (a FAT variant: one "root" directory, multiple "files", each file = one title info entry). BDRI offsets are usually relative to the BDRI header start (`0x80` in the file).
- Pre-header: `0x00` len 8 = Database Type magic; `0x08` len `0x78` = reserved. ticket.db uses a different pre-header: `0x00` len 4 magic; `0x04` len 4 unknown (always `0x00000001`?); `0x08` len 4 unknown; `0x0C` len 4 unknown (0x30 smaller than previous one).
- Magic: CTR-NAND ticket.db `TICK`, import.db `NANDIDB`, title.db `NANDTDB`, tmp_i.db `TEMPIDB`, tmp_t.db `TEMPIDB`; SD card import.db and title.db `TEMPTDB`.
- **Title info entry** (from the NCCH file(s) and TMD): `0x0` 8 Title Size; `0x8` 4 Title Type (usually `0x40`); `0xC` 4 Title Version; `0x10` 4 Flags_0; `0x14` 4 TMD Content ID; `0x18` 4 CMD Content ID; `0x1C` 4 Flags_1; `0x20` 4 ExtdataID low (zero if the title doesn't use Extdata); `0x24` 4 Reserved; `0x28` 8 Flags_2; `0x30` `0x10` Product Code; `0x40` `0x10` Reserved; `0x50` 4 Unknown; `0x54` `0x2C` Reserved.
- Flags_0 bit 0 = Electronic Manual (bits 1-3 unknown). Flags_1 bit 0 = SD Save Data. Flags_2: bits 0 and 5 = DSiWare Related (Home Menu visibility / export flag?); bit 4 found with DSiWare titles and titles with an 'Application' Title ID; others unknown.
- ticket.db title info: header `0x0` 4 = ticket count X (a Title ID can have more than one ticket), then `0x4`: X* (ticket size + 4) entries; each entry `0x0` 4 = ticket data size X (often `0x350`, some DLC tickets larger), `0x4` = X bytes of ticket data.
- Notes: the DB has no hash of the `.cmd`, so multiple valid application-data sets for a given `.cmd` Content ID can be interchanged manually. Renaming a `.cmd` to the Content ID title.db expects errors out, because the per-console encryption CTR changes with the file path and the `.cmd` MAC is probably generated with the `.cmd` Content ID in mind. Removing ticket.db from a New 3DS with signature checks disabled does not make the system unbootable, but all icons except Slot-1 disappear from Home (applets still work); recovery via hardmod or arm9loaderhax plus a known-good backup (or the whole partition/disk); Gamecard exploits were not tested, Browserhax did not work.

## Ticket

- Stores an encrypted titlekey (128-bit AES-CBC). 3DS uses the v1 format (Wii/DSi used v0). All data is Big Endian. File layout: `0x000` Y bytes Signature Data; Y `0x210` bytes Ticket Data (Y = size of the signature section, depends on signature type).
- Signature Data: `0x0` `0x4` Signature Type; `0x4` X Signature; `0x4 + X` padding aligning the section to `0x40` bytes. The signature hash is calculated over the Ticket Data.
- Ticket Data fields: `0x0` `0x40` Issuer; `0x40` `0x3C` ECC PublicKey; `0x7C` `0x1` Version (always 1 for 3DS); `0x7D` `0x1` CaCrlVersion; `0x7E` `0x1` SignerCrlVersion; `0x7F` `0x10` TitleKey (normal-key encrypted using one of the common keyYs); `0x8F` `0x1` Reserved; `0x90` `0x8` TicketID; `0x98` `0x4` ConsoleID; `0x9C` `0x8` TitleID; `0xA4` `0x2` Reserved; `0xA6` `0x2` Ticket title version; `0xA8` `0x8` Reserved; `0xB0` `0x1` License Type; `0xB1` `0x1` index to the common keyY (usually `0x1` for retail system titles); `0xB2` `0x2A` Reserved; `0xDC` `0x4` eShop Account ID?; `0xE0` `0x1` Reserved; `0xE1` `0x1` Audit; `0xE2` `0x42` Reserved; `0x124` `0x40` Limits; `0x164` X Content Index.
- Ticket title version generally matches the title version in the Title Metadata, but need not match the TMD version to be valid.
- Titlekey decryption: AES engine with the ticket common-key keyslot; the keyY is selected via the index at ticket offset `0xB1` into a plaintext array of 6 keys ("common keyYs") stored in the data section of Process9. AES-CBC with IV = big-endian titleID. On retail, index0 is a retail keyY; on dev units index0 is the dev common-key (a normal-key). On retail the hardware key-scrambler is used for these keyYs.
- The titlekey decrypts CDN content with 128-bit AES-CBC, IV = the content index as big-endian u16 padded with trailing zeroes.
- Demos: first u32 in Limits = `0x4`; second u32 = max playcount. The Content Index section has its own size defined within itself (minimum seemingly 20 bytes); the second u32 (big endian) defines the full value of X.
- Tickets from CDN/SOAP have a certificate chain appended: Ticket certificate RSA-2048 (retail `XS0000000c`, debug `XS00000009`) verifies the ticket signature; CA certificate RSA-4096 (retail `CA00000003`, debug `CA00000004`) verifies the ticket certificate. The CA cert is issued by 'Root', whose public key is stored in NATIVE_FIRM.
- CommonETicket (cetk): tickets for titles not on the eShop (e.g. system titles); not unique — the same ticket is common to each 3DS that installed the title (unlike eShop tickets, generated before initial download and unique per console). Fetched over HTTP from the default update server using the title's TMD URL with "cetk" instead of "tmd"; the NIM module retrieves system tickets via SOAP `GetSystemCommonETicket` rather than direct HTTPS; cetks are also accessible via HTTP (the 3DS never accesses them that way).

## Title metadata

- TMD format storing information about a title (installed title, DLC, etc.) and all its installed contents, including which contents they consist of and their SHA256 hashes. Big Endian unless noted. trap15 has code to parse the 3DS TMD format.
- Structure: `0x0` Y Signature Data; Y `0xC4` Header; `0xC4 + Y` `0x24*64` Content Info Records; `0x9C4 + Y` `0x30*ContentCount` Content Chunk Records. Signature Data: `0x0` `0x4` Signature Type; `0x4` X Signature; `0x4 + X` padding to `0x40`; hash calculated over the TMD header.
- Header: `0x0` `0x40` Signature Issuer; `0x40` `0x1` Version; `0x41` `0x1` ca_crl_version; `0x42` `0x1` signer_crl_version; `0x43` `0x1` Reserved; `0x44` `0x8` System Version; `0x4C` `0x8` Title ID; `0x54` `0x4` Title Type; `0x58` `0x2` Group ID; `0x5A` `0x4` Save Data Size in Little Endian (bytes; also SRL Public Save Data Size); `0x5E` `0x4` SRL Private Save Data Size (LE); `0x62` `0x4` Reserved; `0x66` `0x1` SRL Flag; `0x67` `0x31` Reserved; `0x98` `0x4` Access Rights; `0x9C` `0x2` Title Version; `0x9E` `0x02` Content Count; `0xA0` `0x2` Boot Content; `0xA2` `0x2` Padding; `0xA4` `0x20` SHA-256 hash of the Content Info Records.
- Content Info Records: 64 exist, usually only the first is used. `0x00` 2 Content index offset; `0x02` 2 Content command count [k]; `0x04` `0x20` SHA-256 hash of the next k content records not yet hashed.
- Content Chunk Records (one per content, count from the Header): `0x00` 4 Content id; `0x04` 2 Content index; `0x06` 2 Content type; `0x08` 8 Content size; `0x10` `0x20` SHA-256 hash.
- Content Index (does not apply to DLC): `0000` Main Content (.CXI for 3DS executable / .CFA for 3DS Data Archives / .SRL for TWL content); `0001` Home Menu Manual (.CFA); `0002` DLP Child Container (.CFA).
- Content type flags: `1` Encrypted; `2` Disc; `4` CFM (abbreviation for?); `0x4000` Optional; `0x8000` Shared.
- CDN-obtained TMDs have two certificates appended: TMD certificate RSA-2048 (retail `CP0000000b`, debug `CP0000000a`) verifies the TMD signature; CA certificate RSA-4096 (retail `CA00000003`, debug `CA00000004`) verifies the TMD certificate. CA issued by 'Root' (public key in NATIVE_FIRM).
- Signature type enum: `RSA_2048_SHA256 = 0x00010004`, `RSA_4096_SHA256 = 0x00010003`, `RSA_2048_SHA1 = 0x00010001`, `RSA_4096_SHA1 = 0x00010000`. (The example struct was removed from the page because it is wrong.)

## Country Code List

| Index | Code | Country |
|---|---|---|
| 1 | JP | Japan |
| 8 | AI | Anguilla |
| 9 | AG | Antigua and Barbuda |
| 10 | AR | Argentina |
| 11 | AW | Aruba |
| 12 | BS | Bahamas |
| 13 | BB | Barbados |
| 14 | BZ | Belize |
| 15 | BO | Bolivia |
| 16 | BR | Brazil |
| 17 | VG | British Virgin Islands |
| 18 | CA | Canada |
| 19 | KY | Cayman Islands |
| 20 | CL | Chile |
| 21 | CO | Colombia |
| 22 | CR | Costa Rica |
| 23 | DM | Dominica |
| 24 | DO | Dominican Republic |
| 25 | EC | Ecuador |
| 26 | SV | El Salvador |
| 27 | GF | French Guiana |
| 28 | GD | Grenada |
| 29 | GP | Guadeloupe |
| 30 | GT | Guatemala |
| 31 | GY | Guyana |
| 32 | HT | Haiti |
| 33 | HN | Honduras |
| 34 | JM | Jamaica |
| 35 | MQ | Martinique |
| 36 | MX | Mexico |
| 37 | MS | Montserrat |
| 38 | AN | Netherlands Antilles |
| 39 | NI | Nicaragua |
| 40 | PA | Panama |
| 41 | PY | Paraguay |
| 42 | PE | Peru |
| 43 | KN | Saint Kitts and Nevis |
| 44 | LC | Saint Lucia |
| 45 | VC | Saint Vincent and the Grenadines |
| 46 | SR | Suriname |
| 47 | TT | Trinidad and Tobago |
| 48 | TC | Turks and Caicos Islands |
| 49 | US | United States |
| 50 | UY | Uruguay |
| 51 | VI | US Virgin Islands |
| 52 | VE | Venezuela |
| 64 | AL | Albania |
| 65 | AU | Australia |
| 66 | AT | Austria |
| 67 | BE | Belgium |
| 68 | BA | Bosnia and Herzegovina |
| 69 | BW | Botswana |
| 70 | BG | Bulgaria |
| 71 | HR | Croatia |
| 72 | CY | Cyprus |
| 73 | CZ | Czech Republic |
| 74 | DK | Denmark |
| 75 | EE | Estonia |
| 76 | FI | Finland |
| 77 | FR | France |
| 78 | DE | Germany |
| 79 | GR | Greece |
| 80 | HU | Hungary |
| 81 | IS | Iceland |
| 82 | IE | Ireland |
| 83 | IT | Italy |
| 84 | LV | Latvia |
| 85 | LS | Lesotho |
| 86 | LI | Liechtenstein |
| 87 | LT | Lithuania |
| 88 | LU | Luxembourg |
| 89 | MK | Macedonia |
| 90 | MT | Malta |
| 91 | ME | Montenegro |
| 92 | MZ | Mozambique |
| 93 | NA | Namibia |
| 94 | NL | Netherlands |
| 95 | NZ | New Zealand |
| 96 | NO | Norway |
| 97 | PL | Poland |
| 98 | PT | Portugal |
| 99 | RO | Romania |
| 100 | RU | Russia |
| 101 | RS | Serbia |
| 102 | SK | Slovakia |
| 103 | SI | Slovenia |
| 104 | ZA | South Africa |
| 105 | ES | Spain |
| 106 | SZ | Swaziland |
| 107 | SE | Sweden |
| 108 | CH | Switzerland |
| 109 | TR | Turkey |
| 110 | GB | United Kingdom |
| 111 | ZM | Zambia |
| 112 | ZW | Zimbabwe |
| 113 | AZ | Azerbaijan |
| 114 | MR | Mauritania |
| 115 | ML | Mali |
| 116 | NE | Niger |
| 117 | TD | Chad |
| 118 | SD | Sudan |
| 119 | ER | Eritrea |
| 120 | DJ | Djibouti |
| 121 | SO | Somalia |
| 122 | AD | Andorra |
| 123 | GI | Gibraltar |
| 124 | GG | Guernsey |
| 125 | IM | Isle of Man |
| 126 | JE | Jersey |
| 127 | MC | Monaco |
| 128 | TW | Taiwan |
| 136 | KR | South Korea |
| 144 | HK | Hong Kong |
| 145 | MO | Macau |
| 152 | ID | Indonesia |
| 153 | SG | Singapore |
| 154 | TH | Thailand |
| 155 | PH | Philippines |
| 156 | MY | Malaysia |
| 160 | CN | China |
| 168 | AE | United Arab Emirates |
| 169 | IN | India |
| 170 | EG | Egypt |
| 171 | OM | Oman |
| 172 | QA | Qatar |
| 173 | KW | Kuwait |
| 174 | SA | Saudi Arabia |
| 175 | SY | Syria |
| 176 | BH | Bahrain |
| 177 | JO | Jordan |
| 184 | SM | San Marino |
| 185 | VA | Vatican City |
| 186 | BM | Bermuda |

## SPMTP

- Handshake packet header: `0x0` `0x2` magic `0x6363`; `0x2` `0x2` padding; `0x4` `0x4` Type; `0x8` `0x4` zero; `0xC` `0x4` content size.
- Packet types: `0x41` (CLIENT) / `0x42` (MASTER) Identity (original MAC address, transferable ID, etc.); `0x43` accepted peer's identity; `0x11` (CLIENT) / `0x12` (MASTER) Module Filter; `0x21` (CLIENT) / `0x22` (MASTER) Friend Code; `0x23` (CLIENT) / `0x24` (MASTER) Friend "flag" (whether peer is in your friend list); `0x31` (CLIENT) / `0x32` (MASTER) Message Box Metadata List; `0x33` (CLIENT) / `0x34` (MASTER) Message Box Metadata List parsed by peer; `0x81` TMP Box Metadata List.
- Identity packet (`0x41/0x42`): `0x0` `0x8` Transferable ID; `0x8` `0x8` zero; `0x10` `0x4` Session ID (randomly generated per session); `0x14` `0x6` original MAC address (half-randomized for continuous scan); `0x1A` `0x2` padding; `0x1C` `0xC` date & time. Identity Accept (`0x43`): `0x0` `0x10` garbage.
- Module Filter (`0x11/0x12`): `0x0` module filter size, then the filter. Friend Code (`0x21/0x22`): `0x0` `0x8` Friend Code. Friend Flag (`0x23/0x24`): `0x0` `0x4` Friend flag.
- Message Box Metadata List packet (`0x31`-`0x34`): `0x0` `0x2` magic `0x6565`; `0x2` `0x2` padding; `0x4` `0x4` length of the list; `0x8` `0x4` count; `0xC` `0x20` unused/reserved; `0x2C` `0x20 * count` entries. Entry: `0x0` `0x4` Title ID; `0x4` `0x1` send mode; `0x5` `0x1` flag; `0x6` `0x2` send state (modified by peer when sent back in `0x33/0x34`); `0x8` `0x4` send size (sum of all message sizes intended for this title); `0xC` `0x4` message count; `0x10` `0x10` unused/reserved.
- TMP Box Metadata List (`0x81`): `0x0` `0x4` count; `0x4` `0x4 * count` entries. TMP entry: `0x0` `0x4` Title ID; `0x4` `0x4` size of the TMP Box to be sent for that title.
- TMP Box packet: `0x0` `0x2` magic `0x6161`; `0x2` `0x2` padding; `0x4` `0x4` size; `0x8` `0x4` Title ID; `0xC` `0x4` Group ID (messages can be grouped by id); `0x10` `0x4` message count; `0x14` `0x0` - `0x18FEC` messages.

## Certificates

- Certificates contain cryptographic information for verifying signatures and are themselves signed. The parent/child relationship makes all certificates effectively signed by 'Root', whose public key is stored in NATIVE_FIRM.
- Format: `0x0` `0x4` Signature Type; `0x4` X Signature with padding (aligns next data to `0x40` bytes); `0x4 + X` `0x40` Issuer; `0x44 + X` `0x4` Key Type; `0x48 + X` `0x40` Name; `0x88 + X` `0x4` expiration as UNIX timestamp (used at least for CTCert); `0x8C + X` * Public Key.
- The signature hash is calculated over the actual certificate data, from the start of "Issuer" to the end of "Public Key", aligned to `0x40` bytes. The signing method is determined by the Signature Type.
- Key Type values: `0x0` RSA_4096; `0x1` RSA_2048; `0x2` Elliptic Curve.
- RSA 4096-bit public key: `0x0` `0x200` Modulus; `0x200` `0x4` Public Exponent; `0x204` `0x34` padding. RSA 2048-bit: `0x0` `0x100` Modulus; `0x100` `0x4` Public Exponent; `0x104` `0x34` padding. ECC: `0x0` `0x3C` Public Key; `0x3C` `0x3C` padding.

## CTCert

- The console-unique CTCert signs CTX files, the DeviceCert used by eShop, and DSiWare exports. The ECDSA signature, its ECDSA private key, and the IssuerID are loaded from memory initialized by bootrom instead of NAND. It is the 3DS equivalent of the DSi TWCert. Signed with ECDSA by Nintendo; CTCerts are verified via a DER stored in NATIVE_FIRM, with separate DERs for retail and dev/debug.
- Structure: `0x00` `0x04` Signature Type, `0x010005`; `0x04` `0x3C` ECDSA signature using Nintendo's private key, big-endian (first `0x1E` bytes "r", second `0x1E` bytes "s"; SHA-256 computed over the certificate starting at byte `0x80`, "Cert Issue ID", to the end); `0x40` `0x40` padding; `0x80` `0x40` Cert Issuer ID — retail `Nintendo CA - G3_NintendoCTR2prod`, dev `Nintendo CA - G3_NintendoCTR2dev`; `0xC0` `0x04` Key Type; `0xC4` `0x40` Key ID `CT<DeviceId>-<ConsoleType>` (DeviceId = hex DeviceId; ConsoleType `00` for retail, any other single-byte hex value for dev); `0x104` `0x04` expiration as UNIX timestamp, big endian; `0x108` `0x3C` console ECDSA public key as a curve point, big-endian (first `0x1E` bytes "x", second `0x1E` bytes "y"); `0x144` `0x3C` padding.
- Boot ROM decrypts the OTP registers and writes the private key and Nintendo's signature of the CTCert to ARM9 ITCM; the public key is computed from the private key. The ECDSA curve used is sect233r1.

## ClCertA

- CFA (title id `0004001b00010002`) whose RomFS contains the encrypted files `ctr-common-1-cert.bin` (default SSL client certificate, DER format) and `ctr-common-1-key.bin` (default SSL client private key, DER format). For retail this is the "CTR Common Prod 1" cert. Final sizes passed to an internal SSL-module function: `0x4C7` for the cert DER, `0x4AA` for the key DER. Each file is encrypted in CBC mode using keyslot `0xD`; the first 16 bytes of each file are the IV for decrypting the rest.
- Servers requiring ClCertA: `https://account.nintendo.net/` (Account/OAuth2); `https://ccif.ctr.shop.nintendo.net/` (CreditCardInfo(?), credit card/transaction related); `https://ecs.c.shop.nintendowifi.net/` (ECommerce SOAP, ticket-related); `https://cas.c.shop.nintendowifi.net/` (Cataloging SOAP); `https://ninja.ctr.shop.nintendo.net/` (eShop-related); `https://nus.c.shop.nintendowifi.net/` (NetUpdate SOAP, used by the nim system module).

## Nintendo Software

- System titles (with codenames): Home Menu (menu); Sample 3D Video (officially available on 1.1.0-1 only); Amiibo Settings (cabinet); Activity Log; AR Games; Download Play; eShop (tiger); Face Raiders; Friend List (friend); Game Notes (cherry); Health & Safety Information; Internet Browser (spider on O3DS, skater on N3DS); MicroSD Management (mcopy); Mii Maker (edit); Miiverse (olv); Nintendo 3DS Camera; Nintendo 3DS Sound; Nintendo Network ID Settings; Nintendo Zone Viewer; Notifications (newslist); Quick Camera (ctrapp); StreetPass Mii Plaza (meet); System Settings (mset); System Transfer (cardboard); System Updater (mset).
- Notable downloadable software: 3D Video; 3DS Virtual Console; Save Data Transfer Tool; Swapnote; Nintendo Video; Eurosport; Louvre Guide; YouTube; titles containing homebrew exploits.
- Not publicly available: 3DS Development Unit Software; Nintendo Service Center Tools; software used in the manufacturing process.
- See also: SpotPass, StreetPass, Title list.

## PSLB

- PSLB files are data-interchange formats like JSON or XML.
- Header: `0x000` 4 char[4] magic `PSLB`; `0x004` 4 uint32 unknown; `0x008` 4 uint32 unknown; `0x00C` 4 uint32 unknown.
- Data: each item starts with 1 byte type: `1` String; `2` int32; `3` float (4 bytes); `4` Byte; `5` Map; `6` List. Strings are a uint32 length followed by the string characters. Map and List are followed by a uint32 entry count. Map keys are always strings; values can be any type in the table.

## Principal ID

- The Principal ID is an identification number acting as a login name for Nintendo's game servers; it is part of the Friend Code.
- Derivation: remove hyphens from the Friend Code, convert the decimal number to hexadecimal, then strip the most significant byte leaving 4 bytes. Example: Friend Code `1234-5678-9012` → `0x1CBE991A14` → strip MSB → `0xBE991A14` = 3197704724 in decimal.
- The removed most significant byte is the checksum validating a friend code (in this example it would be an invalid friend code).
- See also: FRDU:IsValidFriendCode, FRDU:PrincipalIdToFriendCode.

## CTR API

- Spare documented knowledge of the official CTR API; synchronization primitives extend the system calls outlined in Multi-threading.
- Critical Section (light-weight mutex): similar to a mutex but faster, with no priority inheritance, so priority inversion may occur. `CriticalSection::Initialize` creates an object; `CriticalSection::Enter` locks out threads from accessing a critical section; `CriticalSection::Leave` unlocks and allows access.
- Light Semaphore: API unknown. Light Event: API unknown.

## Applications Nintendo

- French-language application list (as given in source): Appareil Photo 3DS; Boîte aux Lettres Nintendo; Download Play; Editeur Mii; eShop; Eurosport; Informations sur la santé et la sécurité; Jeux en réalité augmentée; Journal d'activité; La Guerre des têtes; Liste d'amis; Menu Home; Navigateur Internet; Nintendo Vidéo; Nintendo Zone; Notes de jeu; Notifications; Paramètres Système; Place Mii StreetPass; Notifications; Notfications; Studio son 3DS; Transfert Système; Vidéos 3D.

## Mediatypes

| Type | Description |
|---|---|
| 0 | NAND |
| 1 | SD |
| 2 | Gamecard |

## TMD

Redirect page: `#REDIRECT Title_metadata` — points to the Title metadata section above.

## CommonETicket

Redirect page: `#REDIRECT Ticket` — points to the Ticket section above.

## Title Data Structure

Redirect page: `#REDIRECT Titles` — points to the Titles section above.

## Title

Redirect page: `#REDIRECT Titles` — points to the Titles section above.