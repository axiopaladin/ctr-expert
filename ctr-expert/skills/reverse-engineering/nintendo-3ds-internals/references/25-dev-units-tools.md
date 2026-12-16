# 3DS Development Units and Homebrew Tools

## 3DS Development Unit Software

Functions unique to 3DS Development Units ("panda" units).

### System Updaters

- Two kinds for dev units: **CTR System Updater (CSU)** for original 3DS, **SNAKE System Updater** for New 3DS.
- Used to update the unit's firmware/SDK Version; the CSU romfs contains everything installed to NAND: all system titles plus Devmenu and Config.

### Dev Home Menu extras

- Debug info (top screen left, toggled with `X+Y`): banner region (all regions/languages, change with `B+X`), build date, homemenu rev, system mode, screen capture (possibly ctr debugger only), CPU/GPU processing bars (first red bar = max level 100%).
- Themes load from `SD:/theme/(theme name)/(theme files)`; retail themes and random dev themes don't work.
- Icon database/cache deletable by holding `X+Y` while booting the homemenu.

### Dev unit NAND applications (title IDs)

| App | Title ID | Purpose |
|---|---|---|
| Dev Menu | `00040000-0ff40002` | Load/uninstall apps, install CIA, HIO, ExtData |
| Config | `00040000-0ff40102` | Text-mode advanced configuration menu |
| Downloadplay Client | `00040000-0ff40402` | Text-mode Download Play for testing child apps |
| Network Settings | `00040000-0ff40702` | Directly edit 3 network setting slots |
| SaveDataFiler | `00040000-0ff40a02` | Export/import saves and extdata via SD |
| CTR MenuSelector | `00040010-0ff40b02` | Switch active menu TID (Home vs Test Menu); superseded by SDK 1.1.0 |
| CecBoxTool | `00040000-0ff41602` | StreetPass backup/restore, delete boxes, check inbox/outbox counts, reset MAC filter |
| CecLotCheckTool | `00040000-0f800902` | Manage CECs (StreetPass) for twelve registered applications |
| BossLotCheckTool | `00040000-0ff40e00` | Manage BOSS (SpotPass) tasks/data; shows friend code |
| Stereo Camera Calibrator | `00040000-0ff40600` | Adjust outer camera configuration (auto chart or manual) |
| SdCardDebugUtility | `00040000-07fffa00` | Fill SD space, sample 2D/3D pictures, voice memos, picker applets, dummy SpotPass tasks |
| FragDisk | `00040000-0ff41800` | SD application; creates small files, deletes one of two to fragment free space |
| Friend Add Tool | `00040000-0fe04000` | Delete all friends or fill Friend List with dummy FCs from `friend_code.txt` (1-100 codes, one per line) |
| Friend Testing Partner | `00040000-0fe00c00` | Test/monitor outgoing Friend Card with dummy settings |
| Game Coin Setter | `00040000-0ff40d00` | Set Play Coin count (target 0-300); `L+R+X` precludes today's walking increment |
| PedometerHistoryChanger | `00040000-0ff30300` | Preview/export pedometer data; `PedometerExport.csv` format: `year,month,day,hour,steps`; imports from `PedometerImport.csv` |
| IR Communication Checker | `00040000-0f804900` | Counts data seen by the infrared port; cannot be closed except by power cycle |
| EcDevTool | `00040000-0ff41b00` | eShop debugging: add balance, delete title right, delete eShop account, change country, change tax address (US/CA zipcode only) |
| FangateFwUpdater | `00040000-0ff41f00` | Update/destroy external NFC reader firmware (enables downgrade); CTR dev devices only, not SNAKE |
| NoftWriter | `00040000-0f807f00` | Flash Amiibo images from SD to non-locked tags; optionally lock after |
| NfpSdmcTool | `00040000-0ff42100` | Read, write, modify NFP tag data |
| NfpManager | `00040000-0ff41e00` | Multipurpose Amiibo tool: enable/disable adapter/Amiibo connections, delete/replace owner/save data, delete NAND backups of scanned Amiibos |
| NfpUtility | `00040000-0ff42000` | Simplified bulk Amiibo checker: summary of identity/owner over NFC |
| UdsLocalIdChecker | `00040000-0ff3ff00` | Scanner for local console-to-console networks |
| 3D Movie Player | `00040000-00036A00` | Gamecard/SD app to play moflex files from SD root (seek bar, FF/pause/REW, auto-dimming UI) |

- **Dev Menu tabs**: Program (load apps from NAND/SD/slot-1; `X` uninstalls), Import→SDMC (browse SD to install `.CIA`; `X` deletes CIAs after install), HIO "Host IO" (install CIAs from host PC via hio services/daemon; only on PARTNER-CTR Capture+Debugger with direct USB), ExtData (delete extdata except NAND shared), SExtData (removed early).
- Titles shown by Unique ID and Product code (CTR)/name (TWL); special non-executable titles (applets, CFAs) shown in red.
- Manual CIA update/downgrade: `Start + Y` on the NATIVE_FIRM CIA. Bulk SDK-tool uninstall: `L + R + Left + B + Start` (DevMenu crashes seconds later).
- Dev units cannot receive software from/to retail units (different encryption keys).

### Dev Menu SDK version scope

| SDK Version | Titles Accessible |
|---|---|
| `0.9.2 - 0.13.2` | Applications(NAND), System Applications, TWL Titles |
| `0.14.0 - 1.1.0` | Dev NAND Applications, System Applications, TWL Titles |
| `1.2.0 - 2.0.0` | Dev NAND Applications, DSiWare |
| `2.1.0 - 2.4.0` | Applications(SD), Dev NAND Applications, DSiWare |
| `3.0.0 - 3.1.0` | Applications(SD), Dev NAND Applications, Demos, DSiWare |
| `3.2.0` | + WebBrowser |
| `3.3.0 - ?` | + TwlNandFiler |
| `11.4 (0.24.67)` | + eShop, Miiverse, dummy CFA |

### Config features (selected)

- Menu (Home/Test Menu TID choice), Language (incl. "invalid" option), System Mode: `Prod` 64MB, `Dev1` 96MB (no browser/Miiverse), `Dev2` 80MB, `Dev3` 72MB, `Dev4` 32MB; New-3DS: `snake Prod` 124MB, `snake dev1` 178MB, `snake dev2` 124MB. All CTR Debuggers/Prototypes can change memory allowance.
- Exception handler, Break Stop, Debug Mode enable/disable (always disabled on retail).
- Dlp Force Child Import/Dlp Debug (force re-download over cached Download Play apps).
- FS Latency Emulation: 0ms-2550ms in 10ms increments.
- User Name, NG Name Flag, CountryId (255 = undefined), RegionId (255 = Unidentified), Hid Setting (touch/stick calibration).
- FLICKER TOP/BOTTOM (screen bias voltage), ABL ENABLE (power-save backlight), LUMINANCE LEVEL, BACKLIGHT DIMMING (New-3DS camera-controlled).
- RTC Setting / Raw RTC Setting (hardware RTC; evades `GetUserTimeOffset()` detection).
- Eula Setting: 2-byte "Agree Version" major/minor; `00.00` = not accepted; commonly set to `ff.ff` to bypass foreign-region online issues.
- Sound Mode (mono/stereo/surround), Coppacs Setting (Americas US/Canada only), Olv Access Key (Olive/OLV/Miiverse; 0 on retail), Test Setting, Stereo Camera/Gyro/Accel "Cal for Check" (writes incorrect calibration data).
- Ctr Info Setting: loads `ctrsetting.txt` from SD (sample in SDK `resources/configtool`); can also configure DS Profile and Parental Controls.
- Reset Settings: defaults restored, initial configuration reruns, installed apps/data kept (unlike System Format).

### Other CTR-SDK tools

- **SaveDataFiler** (`00040000-0ff40a02`): User/ExtData/SD tabs; exports user saves to `sdmc:/filer/UserSaveData/YYYYMMDD(Hour)(Minute)(Second)` with `.dat` and `_.dat` files plus a folder containing `<ExHeader Name>.dat`; `L+R+Start` deletes all Shared Extdata (Home Menu crashes if returned to before reboot); TWL software ignored, GBA-mode shown red/broken.
- **Downloadplay Client**: text-mode testing of 3DS-mode download play child apps (DS Download Play not implemented).
- **Network Settings**: Security Mode `OPEN/WEP 40bit/WEP 104bit/128bit/WPA TKIP/WPA2 TKIP/WPA AES/WPA2 AES`, SSID max 32 chars, plain-text KEY, AutoDNS True/False; "Write Setting & Connect Test To AP" nullifies unlisted settings (e.g. proxy); reboot required to exit.
- **CecLotCheckTool**: `<Y>` BOX Options (Box Info, Message Info OUT-BOX, Dummy Message Settings), `<A>` create dummy BOXes, `<X>` delete BOXes, CEC Filter Reset (8-hour per-source rate limit; driver checks ENVINFO that console is not retail).
- **BossLotCheckTool** task fields: TaskStatus, TaskExecCount, TaskExecInterval (seconds), TaskPriority, URL, AP Info, TaskResultCode, HTTP_StatusCode, DataSize (bytes), Last_Modified, StartTime, OptOut; tasks can be executed manually.
- **Friend Testing Partner** toggles: Master Control RUN/STOP, Login/Logout, Playing Title (cycles dummy apps from firmware `1.0.0-0` incl. Nintendo Zone viewer), Mode Description, Message (`YYYYMMDD HHMMSS`), Mii (cycles 4 dummy Miis), Favorite Title.
- **TWL Development Tools**: DSi/DS-mode dev tools repackaged as CIA for the TWL NAND. **WMtest**: wireless test tool — Scan Test (channels 1-13; detects Wifi APs: MAC/channel/'c'/SSID; DS stations: MAC/channel/TGID/GGID), ScanEx Test (Passive per-channel or DS distribution channels 1,7,13 at once; Active all 13; prints `bssDescCount=`), MeasureChannel Test (ratio %, test time 10ms-1000ms), Noise Mode (channel, Noise Rate 0%-100%, Frequency 10ms-50ms, Seek Mode 1000ms-1500ms; Noise ON/OFF counters). **TWLNandFiler**: browse/export/delete/import TWL NAND save archives, basic hex viewer.
- **NW4C** (NintendoWare for CTR): tools for effects, fonts, models, layouts, sound, text. **H3D Model Viewer**: views `.bcmdl` models via Host IO on CTR-PARTNER (Capture-)Debugger only; on Capture/Test units shows only three colored x/y/z lines; Windows port runs in a proprietary emulator. **Layout Viewer**: views `.bclyt`, loads layouts into RAM with CTR-PARTNER. Also Effect Viewer and Mobiclip suite (encoder offered separately).

## 3DSExplorer

- **Vastly outdated — use `ctrtool` instead.** PC utility by elisherer, version `1.5.3`; needs .NET Framework 4.0 (Wine + Wine Mono for Mac/Linux/FreeBSD).
- Opens: CCI/CSU (NCSD), CXI (NCCH), CFA (NCCH), CIA, ICN (SMDH), BNR (CBMD + BCWAV), BCWAV, CBMD, CGFX (CBMD), DARC/BCMA, SAV (decrypted or encrypted), TMD, MPO (3D images). Converts videos to 2D/3D MJPG AVI for the 3DS (can pull from YouTube). Some formats save with replaced contents.
- ZIP/7Z option: compress 3DS/CCI/CSU into 7Z/ZIP; only the first CXI loads (first file with proper extension, reads first `0x5000` bytes); saving unavailable.
- Changelog highlights: v1.5.2 Trim/Un-Trim/SuperTrim for CCI (3DSGuy); v1.5 QR Tool, Parental Control Unlocker (3DS per neimod, DSi/Wii per marcan); v1.4 BCMA/DARC support, DSDecmp GUI for LZ-10/11/Ovl & Huffman4/8; v1.3 CFA support, NCSD header per 3DBrew specs (ExHeader size/hash always zero), ExHeader extractable; v1.2 `title.db` product/maker codes, title.db updated to release #183 (v1.2.1); v1.1 CXI/CSU/ICN support, QuickCRC32; v1.0 MPO support.

## 3DSExplorer/sw

Swedish-language page for 3DSExplorer v1.4 (older download link). Same functionality: opens CCI/CSU, CXI, CFA, CIA, ICN, BNR, BCWAV, CBMD, CGFX, DARC/BCMA, SAV, TMD, MPO; converts videos to 2D/3D MJPG AVI; ZIP/7Z reading limited to first CXI (`0x5000` bytes). Asks users to link only to the Google Code page and not rehost.

## Crappy Tiny Reader

- "CTR - Crappy Tiny Reader": small Windows app by PsyKo for checking basic header info of NDS/DSi/3DS dumps. Infobox lists version `0.07` but changelog runs through v1.11.0.
- v1.11.0: correct special-character banner preview, dev/tool ROM handling, 19 maker codes modified + 40 added.
- v1.9.0: "Unknown" region replaces "None" on encrypted 3DS ROMs; padding-check/trimming changes.
- v1.8.4: "Remove updates" bug fixed (iCEQB); Card2 games skipped in trim/rip; confirm window before Card2 save deletion.
- v1.8.3: "AP check" shows the new antipiracy flag (`.3ds` games won't work on Sky3DS or Gateway fw < 3.4); "Remove updates" also deletes the New3DS update partition.
- v1.8.1: "New3DS Up." label before Partition #6; improved DSiWare detection.
- v1.8: "Erase card2 save" fills the card2 save area with `FF`; 3DS tools accept `.3dz` files; autostart value and secure-area decryption check for NDS/DSi.
- v0.07: fixed data-size bug for 3DS ROMs > 2Gb; experimental bad-header detection tab.

## 3DS Development Unit GUI

- Dev/Test 3DS has two primary GUIs. Home Menu observations: PAL 3DS Development Unit, firmware `0.15.8` (revision `37901`); Test Menu: testmenu `v0.24.3` (revision `60260`) CIA.
- **Dev Home Menu**: developer can update it at will (any revision if compatible and signed properly). No fixed app list except reserved cartridge slot; system apps must be installed manually; dedicated o3DS/n3DS updaters; system apps deletable only in older Dev Menu revisions (later ones can import but not see them).
- Debug functions: `X+Y` toggles region/language/creation date/revision info and percentage bars (frame-processing, CPU, GPU); hold during start-up to delete icon database & cache; `X+B` (bars visible) cycles banner/title-name regions.
- **Test Menu**: enabled via Config "Other Setting" → Menu → Test Menu, or CTR MenuSelector. No application region-checking. Upper screen: firmware version, CTR-SDK version, System Mode, Debug Mode, SD Card info, EULA version, user name, battery life, screen capture status. Lower screen: Test Menu status/function explanations.
- Can only launch Dev Menu (system settings on newer versions) and slot-1 device. HOME suspends a running app; returning requires the app to handle the HOME press (disabled in e.g. trade-show samples).
- `L` while suspended takes a screenshot to the SD Capture folder: `[YYYYMMDD_HHMM]_[Screen]_[Index].bmp` — Screen `UL` (upper, left eye), `UR` (upper, right eye), `LO` (lower); Index starts `00000`, +1 per screenshot within the same minute. Example: `20121031_0925_UL_00000.BMP`.

## CiTRUS

- PC utility by Xcution, version `0.2` (Project CiTRUS/citrus). Generates proper 3DS **BNR** and **ICN** files from an XBSF format.
- CXI generator not released (under development); retail RSA keys not included — output intended for homebrew loaders that don't check signatures.
- INPUT: 1x XBSF (Xtended Banner Specifications File), 2x CTPK (CTR Texture PacKage), 1x BCWAV, 1x CBMD. OUTPUT: 1x BNR (optional), 1x ICN (optional).
- WIP encrypted proper CXI: signatures, hashes, ExeFS, Extended Header, flags, NCCH header, and encryption valid; only RomFS missing. Developer-app flags differ from retail; generated CXIs would still need an exploit on retail 3DS.
- v0.2 fixes: "Polish"→"Portuguese", region can be set to Taiwan, rating can be set true; GUI: comboboxes for regions/ratings, checkboxes, auto-save before building, progress bar, in-tab help text.

## Setting up Development Environment

- Install **devkitARM**; update with `sudo (dkp-)pacman -Syu`. Windows: graphical installer from GitHub (Internet required; ensure "3DS Development" ticked), then launch MSYS from the devkitPro start-menu entries. WSL usable from Windows 10 Anniversary Update (1607) but standard environments recommended.
- Unix-like: precompiled devkitARM for Linux x86_64 and macOS x86_64 (Linux x86_64 works under WSL); install pacman per devkitPro, then `sudo (dkp-)pacman -S 3ds-dev`; logout/login for environment settings.
- Examples: devkitPro/3ds-examples GitHub repo, installed to `$DEVKITPRO/examples/3ds`. New project: `cp -r $DEVKITPRO/examples/3ds/templates/application ~/projects/my3dsproject`; Makefile uses folder name for the `.3dsx` via `TARGET := $(notdir $(CURDIR))`; build with `make`.
- Run: start Homebrew Launcher, press `Y` for network loader, then `$DEVKITPRO/tools/bin/3dslink my3dsproject.3dsx`; add `-a ipaddress` if needed (console IP shown after pressing Y).
- Troubleshooting "Please set DEVKITARM in your environment.": ensure the `devkit-env` package is installed (`(dkp-)pacman -Sl | grep devkit-env`), re-login; WSL users must close/reopen the Bash shell.

## Homebrew Libraries and Tools

### Libraries

| Name | Description | Author | Open-Source | Maintained |
|---|---|---|---|---|
| libctru | C library for user-mode ARM11 code on 3DS (CTR) | smea et al. | Yes | Yes |
| N2DS .. N3DS Computers | 2DS..3DS development in Pascal | Kenneth Dwayne Lee | No | Yes |
| citro3d | Stateful PICA200 GPU wrapper | fincs | Yes | Yes |
| citro2d | 2D graphics via PICA200 GPU | fincs | Yes | Yes |
| sf2dlib | Simple and Fast 2D (libctru + citro3d) | xerpi | Yes | Deprecated |
| gl3ds | OpenGL implementation using libctru | Cruel et al. | Yes | No |
| Caelina | OpenGL implementation for (N)3DS | machinamentum | Yes | No |
| libkhax | Modifying kernel memory | Myria et al. | Yes | No |
| cpp3ds | OOP C++ game library, SFML port | Cruel et al. | Yes | No |
| SpriteTools | SF2D extension (animations etc.) | BtheDestroyer | Yes | Deprecated |

### PC tools

| Name | Description | Author | Maintained |
|---|---|---|---|
| devkitARM | GCC-based toolchain for ARM homebrew | WinterMute et al. | Yes |
| aemstro | Disassemble/assemble DMP MAESTRO shaders (PICA200) | smea | No |
| picasso | Homebrew PICA200 shader assembler | fincs | Yes |
| nihstro | 3DS shader assembler/disassembler | neobrain | No |
| 3ds-cmake | CMake files for devkitARM/3DS homebrew | Lectem | No |
| makerom | Create NCCH, CCI, CIA files | 3dsguy, maintained by profi200 | Yes |
| bannertool | Create NCCH banners | Steveice10 | No |
| amiitool | Decrypt/encrypt/sign amiibo dumps | socram8888 | No |

### 3DS tools

| Name | Description | Author |
|---|---|---|
| braindump | Dump ExeFS/RomFS from games/apps | neobrain |
| uncart | Dump game cartridges to SD card | neobrain et al. |

## 005tools

- PC utility by McHaggis, version `0.01b`; command line, platform-independent source. Works with devices transferring game saves from CTR-005 (3DS) and NTR-005 (DS/DSi) game cards to a PC.
- Only the **R4i Save Dongle** is supported.
- Notes: official R4i software writes 3DS cards in full then rewrites the first `16kB`; 005tools mimics this (progress bar resets). Writing large cards: progress bar freezes after the first `128` bytes, resumes ~7 seconds later (device unresponsive, likely self-processing).
- Changelog v0.01b: 3DS card writing works, improved save-size detection, Win32 progress bar fix, error detection.
- Known issues: writing NTR-005 cards < 1kB doesn't work (reading does); official software's per-game flags for treating certain games like CTR cards not implemented.

## Phtcache.bin

### File header

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x8` | Always `1UJQ00_1` |
| `0x8` | `0x4` | Number of Pictures + 1 |
| `0xC` | `0x2` | Total stored photo entries (incl. unused), normally `3000` (`500` on NAND) |
| `0xE` | `0x2` | Must be < 2; normally `1` (`0` for NAND) |
| `0x10` | `0x2` | Unknown, normally zero |
| `0x12` | `0x2` | Total used photos (excl. 2D dups) |
| `0x14` | `0x2` | CRC16 over entire file (CRC field zeroed, initialval=0, polynomial=0xA001) |
| `0x16` | `0x2` | Header size, must be >=0x18 (always `0x18`) |
| `0x18` | `0x98 * Number of Pictures` | Pictures Property, indexed by 3DS Camera |

- Minimum filesize: `hdrsizefield + totalstoredentries*0x98`.
- **Pictures Property**: `0x0` `0x04` null-terminated extension (MPO, JPG, AVI); `0x4` `0x8` image filename w/o extension; `0xC` `0x8` directory under DCIM; `0x14` `0x4` time in "DS epoch" (1/1/2000, UNIX+946684800); `0x1C` `0x4` time last viewed?; `0x24`-`0x3C` unknown u32s; `0x40` `0x4` file size; `0x50` `0x18*4` four 0x18-byte blocks.

## 3DS Save DeEncrypter3DS

- PC utility by Blite, version `1.4`; Windows GUI to decrypt/encrypt 3DS game saves.
- v1.4: decryption places `FF` into decrypted file on CRC checksum miscalculations (drops 3DS SaveTool backward compat); bundles COMCTL32.OCX; added icon.
- v1.3: EEPROM save Reset to factory default (e.g. `0xFF`).
- v1.2: major speed upgrade; Save File info in File menu.
- v1.1: conversion of decrypted files to 3DSaveTool-supported format.
- v1.0: works on all tested computers (no MSVCR100.dll critical-section issues); encryption binary-compares with original encrypted file. Planned: CRC info, per-game save info (Resident Evil Mercenaries).

## IDBE

- Nintendo's title icon database: entries contain title icon, region, and name (various languages); similar to SMDH. All game titles on the server (excluding DSiWare?), including demos and updates.
- URLs: `https://idbe-ctr.cdn.nintendo.net/icondata/%02X/%016llX.idbe` and `https://idbe-ctr.cdn.nintendo.net/icondata/%02X/%016llX-%d.idbe` — `%02X` seems always `0x10` (?), `%016llX` is the title ID, `%d` optional title version.
- Encrypted with AES-128 CBC; all icons share one IV and one of 4 possible keys (key index in header). IV/keys hardcoded in the friend list applet; also present on WiiU.
- File: `0x0` `0x1` ? (usually zero); `0x1` `0x1` key index; `0x2` `0x36D0` encrypted data.
- Encrypted data (uncompressed RGB565): `0x0` `0x20` SHA256 hash; `0x20` `0x8` Title ID; `0x28` `0x8` ?; `0x30` `0x4` region lockout (u32 LE); `0x34` `0x1C` ?; `0x50 + i * 0x200` Title struct per language index; `0x2050` `0x480` 24x24 icon; `0x24D0` `0x1200` 48x48 icon.

## Homebrew Format

- Proposed conventions for where homebrew stores data: `/Nintendo 3DS/etc` for settings; `/Music` for music and lyrics.
- Format goals: standard extensions — music: `midi,wav,mp3`; photo: `bmp,jpeg,png,mpo`; data: `elf,xml,csv,ini,conf`; 3D structure: `3ds,stl,x3d`. Standard GUI system: XML.
- Standard libraries: face capture: OpenCV; voice recognition: ?; 3D CG: lib3ds, OpenGL; photo: libjpeg, libpng, zlib.
- 3D model content creation: http://www.blender.org/ .
- Encourages UTF-8 as text font/encoding; developers required to allow multi-language support.

## 3DSaveTool

- PC utility by crediar, version `0.2b`; finds the XOR key used for encryption and uses it to encrypt/decrypt EEPROM savefiles of 3DS games. Extract and follow the tool's usage info.
- v0.2b: fixed a bug in the `0xFF` block detection.
- v0.2: de/encrypting starts at `0x1000`; only `512`-byte blocks of `0xFF` are skipped; fixed a bug that wouldn't de/encrypt the last `0x2000` bytes.

## Homebrew Launcher

- Open-source launcher (by smea) used to launch homebrew games/applications, accessible via a variety of exploits. Source code available on GitHub.

## ARC

- ARC files are compressed files, found in manual files compressed with LZ-10; more compression methods might be available. (Category: File formats.)

## Development PXI

- Redirect page to Development Services PXI.

## 3DSViewer

- Redirect page to 3DSExplorer.