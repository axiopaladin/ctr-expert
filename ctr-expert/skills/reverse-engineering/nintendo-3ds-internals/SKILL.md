---
name: nintendo-3ds-internals
description: Use for 3DS hardware, firmware, formats, services.
version: 1.1.0
author: ctr-expert (compiled from 3dbrew dump)
license: MIT
metadata:
  hermes:
    tags: [3ds, 3dbrew, nintendo, reverse-engineering, arm11, firmware, file-formats, ipc]
    related_skills: [game-decompilation, devkitpro-3ds, azahar-mcp]
---

# Nintendo 3DS Internals (from 3dbrew.org)

Technical reference for the Nintendo 3DS/2DS/New 3DS family, mined from the
`wiki-www.3dbrew.org_w-20260127` wikiteam dump (2,532 main-namespace pages). Covers hardware,
boot chain, ARM11 kernel, IPC and service commands, file formats, crypto registers, GPU, audio,
peripherals, networking, system apps, exploits, and development-unit software.

## When to Use

- Reverse-engineering, emulating, or documenting 3DS/2DS/New 3DS hardware, firmware, or system software.
- Decoding or building 3DS file formats (NCCH/CCI/CIA/ExeFS/RomFS/CGFX/CRO0/savegames/extdata).
- Looking up IPC service commands, SVC syscalls, kernel object layouts, MMIO registers, or GPU/DSP details.
- Researching boot chains, crypto key slots, exploit classes, or development-unit software.

## How to use

1. Pick the closest topic file from the **reference map** below and read it.
2. **Services**: look up the prefix in `services/index.md` — it links each prefix to its command
   file (`services/<PREFIX>.md`: exact IPC layouts, Cmd/Param/Xlat words, result codes) and to its
   family overview (`services/overviews/<Family>-Services.md`: what the service does, shared
   structures). One file per wiki service page.
3. **Exact facts** (offsets, bitfields, command IDs, addresses): prefer `services/` files and
   `appendix/` tables; for anything doubtful, grep the verbatim corpus:
   `search_files(pattern, path=<skill_dir>/references/corpus/3dbrew-pages.txt)` — every
   main-namespace page with `===== PAGE: <title> =====` markers; `corpus/index.tsv` lists all
   page titles + revision dates.
4. The numbered topic notes are ordered study guides that compress many pages; the corpus and
   service command files are exact. Some distilled notes derive hex from decimal wiki values —
   verify any value that matters against the corpus.

## Reference map

| Reference | Contents |
|---|---|
| `references/01-hardware.md` | Hardware, boards, pinouts, serials/MAC ranges, calibration files, testpoints |
| `references/02-boot-firm.md` | Bootloader, boot ROM, FIRM/NATIVE_FIRM/SAFE_FIRM, NAND boot, recovery |
| `references/03-memory-layout.md` | Physical memory map, ARM11/ARM9 address spaces, MMIO, regions |
| `references/04-virtual-address-maps.md` | Per-firmware virtual address mappings (NATIVE_FIRM, New 3DS, TWL_FIRM) |
| `references/05-kernel-objects.md` | ARM11 kernel object layouts (KProcess, KThread, KTLS, KTimer, KPort, ...) |
| `references/06-kernel-core.md` | Kernel core, memory management, multithreading, TLS, interrupts |
| `references/07-syscalls-ipc.md` | SVC table, Kernel ABI, error codes, IPC message format, SRV service manager |
| `references/08-formats-ctr-containers.md` | NCCH/CXI/CFA/CCI/CIA/NCSD, ExeFS, RomFS, 3DSX, SARC, DARC, extended headers |
| `references/09-formats-exec-ui.md` | CRO0, SHBIN, CGFX, CLYT/CLAN, CTPK, CBMD, SMDH, banners, system font, Makerom |
| `references/10-titles-tickets-metadata.md` | Title IDs/TMD/tickets/certs, title DB, country codes, principal IDs |
| `references/11-filesystems-savegames.md` | SD/NAND filesystems, Inner FAT, Config Savegame, Extdata, Savegames, DISA/DIFF |
| `references/12-nand-savedata-details.md` | Savegame containers per service, NAND files, SecureInfo, movable.sed |
| `references/13-crypto-registers.md` | AES/SHA/RSA/OTP/PDN hardware registers and key slots |
| `references/14-gpu-shaders-opengl.md` | GPU programming model, shader ISA, fragment lighting, Nintendo OpenGL |
| `references/15-gpu-registers-gsp.md` | GPU external registers/commands, GSP shared memory, LCD, video capture |
| `references/16-audio-dsp-csnd.md` | DSP, CSND, codecs, I2S, MVD, camera/Y2R conversion, audio formats |
| `references/17-io-registers-buses.md` | I2C, IO, GPIO, SPI, CONFIG, NDMA, IRQ, TIMER, HID, PXI, EMMC, cart regs |
| `references/18-hid-dma-gamecard-nfc.md` | HID shared memory, config memory, DMA, NFC adapter, gamecards, IR |
| `references/19-streetpass-network.md` | StreetPass/SpotPass, friend codes, PRUDP, TP Nets, NWM shared memory |
| `references/20-eshop-online-services.md` | eShop, Nintendo Zone, amiibo, Download Play, VC, DSiWare exports, Theme Shop |
| `references/21-home-menu-applets.md` | Home Menu, themes, applets, ErrDisp, activity log, friend list, notifications |
| `references/22-settings-badge-arcade.md` | System Settings, Nintendo Badge Arcade formats |
| `references/23-internet-browser.md` | Internet Browser internals and quirks |
| `references/24-mii-media-apps.md` | Mii/Mii Maker, 3DS Camera/Sound, Flipnote, Swapnote, Miiverse, YouTube |
| `references/25-dev-units-tools.md` | Development units, dev software, CiTRUS, 3DSExplorer, homebrew tools |
| `references/26-exploits-methods.md` | Known exploit methods (Ninjhax, Browserhax, Seedminer, ...) |
| `references/services/index.md` | All 93 service prefixes → command file + family overview |
| `references/services/*.md` | Per-prefix IPC command references (exact layouts, request/response words, result codes) |
| `references/services/overviews/*.md` | 49 per-family service overview pages (exact cleaned text) |
| `references/appendix/gpu-internal-registers.md` | Full GPU internal register/command tables |
| `references/appendix/system-flaws.md` | Full system-flaw table |
| `references/appendix/userland-flaws.md` | Full userland/application flaw table |
| `references/appendix/firmware-versions.md` | All firmware-version update pages (+ `firmware-versions-index.md`) |
| `references/appendix/nandrw-updater-log.md` | Launch-day `Nandrw/sys/updater.log` |
| `references/corpus/3dbrew-pages.txt` | Full cleaned main-namespace corpus (searchable, verbatim) |

## Big picture (verify specifics in references)

- **CPUs**: ARM11 MPCore application processor (Old 3DS: 2 cores at ~268 MHz; New 3DS: up to
  4 cores at up to 804 MHz with optional 2 MB L2 cache) plus an ARM9 (ARM946) for
  security/IO firmware (`Process9` in NATIVE_FIRM), and an ARM7/other MCU-class hardware
  for legacy/DS support.
- **Privilege model**: userland ARM11 processes talk to system services over **IPC** (handle-
  based `SRV` service manager + command buffers). Kernel is ARM11 `Kernel11`; ARM9-side
  `Process9` implements filesystem/crypto/NAND access and the secure boot chain.
- **Boot chain**: ARM9/ARM11 boot ROMs -> ARM9 bootloader -> NAND FIRM (`NATIVE_FIRM`) ->
  ARM11 kernel + Process9 + sysmodules -> Home Menu/applets. Firmware variants include
  `NATIVE_FIRM`, `SAFE_MODE_FIRM`, `TWL_FIRM`, `AGB_FIRM`.
- **Storage formats**: titles are CCI/CIA containers wrapping NCCH (CXI executable / CFA
  archive) with ExeFS + RomFS; installed content uses TMD/Ticket/certificates; saves use
  DISA/DIFF containers, extdata, and NAND filesystems.
- **Hardware blocks**: AES/SHA/RSA crypto engine, GPU with command lists and internal
  registers, DSP/CSND audio, I2C/SPI/GPIO/NDMA/PDMA, HID, camera, NFC, IR, SD/eMMC/gamecard
  interfaces, and a large MMIO register space documented under `0x10000000`-region pages.
- **Service families**: `fs`/`fspxi`, `am`/`ampxi`/`amnet`, `apt`/`ns`, `act`, `boss`,
  `nfc`, `nwm`, `nim`, `soc`/`ssl`/`httpc`, `gspgpu`/`gsplcd`, `csnd`/`dsp`/`mvd`, `hid`,
  `cfg`, `ptm`, `ir`, `mic`, `y2r`, plus many small PXI/daemon services. See
  `references/services/index.md` for every prefix and command count.
- **Exploits/history**: system and userland flaw tables in `references/appendix/`; exploit
  methods summarized in `references/26-exploits-methods.md`.

## Source dump notes

- Identifier `wiki-www.3dbrew.org_w-20260127` (archive.org), wikiteam3 v4.4.8, MediaWiki 1.43.1.
  Raw `history.xml` extracted to latest revision per `(namespace, title)`; all pages are
  revisions as of 2026-01-27 (timestamps in `corpus/index.tsv`).
- Wikitext converted offline: tables -> Markdown, links/HTML unwrapped, IPC request/response
  templates expanded to compact command layouts (Cmd/Param/Xlat and words preserved).
  No image/media content included.

## Pitfalls

- 3dbrew uses `n`/`n+offset` word indexing for IPC layouts; word 0 is the header whose
  `Cmd`/`Param`/`Xlat` fields are shown by the expanded templates. Header word = cmd id |
  (param words << 6) | (xlat words << 12) in standard 3DS IPC encoding (verify against
  `references/07-syscalls-ipc.md` and `references/services/` before relying on it).
- Old 3DS vs New 3DS differences (memory map, extra RAM/L2, CPU count/clock, NFC) are called
  out in tables; do not assume Old 3DS layout on New 3DS.
- Some wiki pages are region/language translations or news/title lists; they remain in the
  corpus but are intentionally not in the topic notes.
