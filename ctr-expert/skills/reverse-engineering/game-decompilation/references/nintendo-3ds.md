# Nintendo 3DS (CTR) decomp notes

## Container / code layout

- CIA → NCCH (ctrtool) → exefs + exheader; the `.code` section becomes an ELF via ctr-elf.
- exefs holds the main executable (ARM11 MPCore ELF) plus 100–200 `Dll*.cro` modules loaded at runtime.
- romfs may carry an IVFC integrity wrapper (magic `IVFC\0`); repack must re-wrap correctly.
- A decrypted romfs dump can still contain per-file encrypted data; plaintext CROs may have to be pulled from the packed romfs image instead. Check magic (`CRO0` = plaintext) per file rather than assuming.
- Authoritative container/executable-format structure (NCCH/CXI/CFA/CCI/CIA/NCSD, ExeFS, RomFS, 3DSX, extended headers) is in the `nintendo-3ds-internals` skill (local 3dbrew dump): `skill_view("nintendo-3ds-internals", "references/08-formats-ctr-containers.md")`.

## 2D UI & Layout Textures (BCLIM & DARC)

- **BCLIM (Binary CTR Layout Image) footer layout:** BCLIMs (e.g. standalone in GARC or inside DARC layouts) place a 40-byte (`0x28`) header/footer at the very end of the file:
  - `-0x28`: `'CLIM'` (`0x4D494C43`)
  - `-0x24`: BOM `0xFEFF`, header size `0x14`
  - `-0x14`: Section magic `'imag'` (`0x67616D69`)
  - `-0x0C`: `u16 width`, `u16 height` (active dimensions, e.g. 40×40)
  - `-0x08`: `u32 format` (BCLIM format code: `8 = GPU_RGBA4`, `9 = GPU_RGBA8`)
  - `-0x04`: `u32 pixel_data_length`
- **Native GPU Tiling:** Pixel data in BCLIM files (from offset 0 to `file_size - 0x28`) is **already tiled** in hardware-native 8×8 Morton order for the PICA200 GPU, padded to power-of-two dimensions (e.g., 40×40 occupies a 64×64 buffer). Upload directly with `C3D_TexUpload()` into a `C3D_Tex` allocated with power-of-two dimensions, and wrap with `Tex3DS_SubTexture` using active dimensions for `C2D_DrawImageAt()`.

## Gen-6 Pokémon Text Archives (MsgData)

- **Location:** In ORAS/XY RomFS, language-specific text archives reside in GARC `a/0/7/X` (`a/0/7/2` ja-kana, `a/0/7/3` en, `a/0/7/4` fr, `a/0/7/5` it, `a/0/7/6` de, `a/0/7/7` es, `a/0/7/8` ko).
- **Subfile Structure:**
  - Header: `u16 num_sections` (usually 1), `u16 num_lines`, `u32 total_size`, `u32 initial_key` (0), `u32 section_data_offset` (`0x10`).
  - Section line table: at `section_data_offset + 4 + i * 8`, each entry has `u32 rel_offset`, `u16 length` (UTF-16 code units), `u16 flags`. Absolute line offset is `rel_offset + section_data_offset`.
- **Decryption Cipher:**
  - Per line `i`: initial line key is `key = (0x7C89 + i * 0x2983) & 0xFFFF`.
  - For each `u16` in the line payload: `code_unit = raw_u16 ^ key; key = ((key << 3) | (key >> 13)) & 0xFFFF;` (rotate left 16-bit by 3).
  - Terminate on `code_unit == 0x0000`, decode UTF-16 to UTF-8. Variable codes begin with `0x0010`.

## GARC (CRAG) & 3DS LZ10/LZ11 gotchas

- **GARC v4 (`CRAG`) header offsets:** Magic is `0x47415243` (`"CRAG"` LE) and `header_size` (`0x1c`) is at `+0x04`; **`+0x10` is `data_offset` (not `OTAF` offset)** — `OTAF` (`0x4641544f`) starts immediately at `header_size`, followed by `BTAF` (`0x46415442`, 16-byte entries `{bitmask, start, end, size}`) and `BMIF` (`0x46494d42`).
- **LZ10/LZ11 (`0x10`/`0x11`) header & displacement:** The header is **4 bytes** (`[type, size24]`), or **8 bytes** if `size24 == 0` (32-bit size at `+4`); skipping 3 bytes instead of 4 desynchronizes the entire stream. For backreferences, the high 4 bits of the 12-bit displacement come from the **low nibble of the last length byte** (`(last_len_byte & 0xf) << 8 | next_byte`, `+ 1`) — do not read a separate high byte. Extended LZ11 lengths add `0x11` (nibble `0`) or `0x111` (nibble `1`, not `0x1111`).

## Gen-6 Pokémon namespace map (engine vs game)

When naming rebuild classes, use the namespace that owns the behaviour; these are the leaves actually present in the typeinfo (main executable; CRO modules carry none):

- **`nw::gfx`** — engine rendering: `OnScreenBuffer` (TI 0x005cd976, ctor FUN_00174a34), `OffScreenBuffer` (0x005cd9c5), `IRenderTarget` (0x005cd865), `RenderContext` (0x005cd912), `SceneContext` (0x005cd803), plus mesh/animation/particle classes.
- **`gfl::grp` / `gfl::grp::g3d`** — game-side graphics wrapper over H3d: `RenderTarget` (0x005cf8fc), `DirectAddressRenderTarget` (0x005cf915), `OffScreenDepthRenderTarget` (0x005cf93b), `Viewport` (0x005d01a5), and `g3d::{Texture, H3dResTexture, H3dDynamicTexture, Scene, Model, RenderSystem}`.
- **`nw::font`** (0x005cec6b `Font`, `ResFont`, `PairFont`, `RectDrawer`) and **`nw::lyt`** (`Layout`, `TextBox`, `ArcResourceAccessor`) — text/layout; the CLIM image loader (`FUN_00149d44`, magic `0x4d494c43`) sits in this TU.
- **`gfl::fs`** archives, **`gfl::ui`** input devices, **`gfl::str`** text, **`gfl::base`** templates, **`gfl::ro`** module registry.
- There is **no `gfl2::` namespace**: it is a misreading of the `3gfl` + `2fs` length-prefixed components in `N3gfl2fs…`. Verify with `grep -o "N4gfl2" strings.tsv` (zero hits) before writing any `gfl2::…` name into a rebuild.

## CRO format gotchas

- CRO header offsets are **module-relative**; the loader (e.g. Azahar's `RebaseHeader`) adds the module base. Reading a segment table at raw offsets fails silently on standalone dumps (base 0 hides the bug).
- Import relocations point at 4-byte thunk stubs (`ldr pc,[pc,#-4]`-style) at slot−4; resolve imports by mapping thunk address → target module + symbol.
- Ghidra folds the zero relocation slot into the thunk body, so `DAT_` references never appear in decompiled output — annotate the **function definition** at the thunk address instead of looking for data refs.
- Searching a large packed image for `CRO0` magic yields false positives from random bytes; validate the header (file size, segment count, name plausibility) before treating a hit as a module.
- Full CRO0 field-by-field structure (header, segment/symbol/relocation/export tables) is in the `nintendo-3ds-internals` skill: `skill_view("nintendo-3ds-internals", "references/09-formats-exec-ui.md")` § CRO0. The wiki page is the format spec; the gotchas above are the load-time/relocation behaviour the spec won't tell you.

## System-level lookups (SVC, IPC, error codes, services, memory map)

For these, use the `nintendo-3ds-internals` skill (local 3dbrew dump) rather than web search:

- SVC table, IPC message format, kernel error codes: `skill_view("nintendo-3ds-internals", "references/07-syscalls-ipc.md")`
- Per-service command layouts and result codes: `skill_view("nintendo-3ds-internals", "references/services/index.md")` (93 prefixes; e.g. `fs`/`FS.md` for FSUSER commands)
- Memory maps (where exefs/CRO modules load): `skill_view("nintendo-3ds-internals", "references/03-memory-layout.md")` and `references/04-virtual-address-maps.md`
- Anything else: grep the full corpus `references/corpus/3dbrew-pages.txt` (2,532 pages, `===== PAGE: <title> =====` markers)

The wiki dump covers **system software only**. Game-side formats documented in this file (GARC/CRAG, BCLIM, DARC, MsgData text archives, LZ10/LZ11 as used by the game) are not 3dbrew topics — these notes are the reference for them.

## Gen-6 Pokémon 3DS toolchain (ORAS / X/Y era)

- Retail builds: Nintendo CTR SDK 7.1.1.200, **ARMCC/RVCT family (Arm Compiler 4.x, `armcc`)** — not GCC. Main executable is predominantly ARM mode with small Thumb runtime/startup islands; CRO modules may use different presets.
- Probe preset: `--cpu=MPCore --arm --apcs=/interwork --littleend --split_sections -O3 -Otime --fpmode=fast --data_reorder --signed_chars --multibyte_chars --wchar --wchar16 --dollar`.
- CTR-era armcc builds ARE publicly archived (verified 2026-12-05): `archaic-toolchains/decompme-compilers` release `2026-11-10`, asset `armcc.zip` (sha256 `bda0cea5b13a9c3f08322fa76f9f9dcda59bda290f57f1a06e05cd80044fafdb`, 73 MB) — 4.0 b771/b821/b865/b902, 4.1 b561/b713/b791/b844/b894/b921/b1049/b1440/b1454 (covers every CTR-era candidate), 5.04 b82. Each build = `bin/armcc.exe` (PE32 i386 → needs wine) + standard ARM C/C++ headers only: **no armasm/armlink/armar, no CTR SDK headers**. Enough for per-function matching (the parity gate); a bootable rebuild needs a linker from elsewhere.
- maci0/recompile-toolchains: wine docker recipes for all 14 armcc builds (`armcc/<ver>-<build>-3ds/`), same sha256-pinned zip.
- dqmj3 (YggdrasziI/decomp-tools) proved armcc matching on a 3DS title: 4.1 b921 (224 functions) + 5.04 b82; its SDK libs need b1049/b1440/b1454. Sweep-proven flags: `--cpu=MPCore --arm --apcs=/interwork --split_sections --no_rtti_data -O3 -Otime --fpmode=fast --signed_chars`. `compiler_sweep.py` there identifies the exact build against known functions.
- Accept a compiler build only after several nontrivial 20–200 byte functions match — tiny return stubs cannot distinguish builds.

## Project landscape (verify current status before relying on it)

- ImLunaHey/alpha-sapphire-recomp — AS matching decomp (targets EUR rev 2): clean-room protocol, evidence-gated inventories, objdiff ByteMatch reporting, loadable-CRO milestone (DllContestCommon pilot, 472/472 bytes matched).
- CyrixJD115/PokeXYZ-RDComp — X/Y: parity gate passed (134/134 modules byte-identical from generated splits); native recomp via 3dsrecomp (~95.7% of functions reached, 0 verify mismatches).
- fearkov/3dsrecomp + fearkov/zakuro — static ARM11/Thumb/VFP→C recompiler + HLE emulator; OR/AS, X/Y, SM3DL, Smash, OoT3D, MM3D run natively (~99.8% of executed instructions recompiled). This is the FE track, already working.
- AlgebraManiacABC/3DS-Decomp-Pipeline — 3DS matching-decomp pipeline: binary splitting, compilation, objdiff object comparison, linking, recreation, decomp.dev progress tracking.
- decomp.wtf lists 3DS support as "coming" — 3DS matching-decomp tooling is less mature than GBA/N64/GC/DS.

## Matching-decomp resources (general)

- masterred92/gba-decomp-toolkit README — the clearest published statement of the parity-gate → match-loop methodology, compiler profiles, and the "unobtainable compiler → asm-only/notes-only, no matching" rule; its `accel/` scripts (cluster, skeleton, mutate, permbatch) generalize beyond GBA.
- pret/agbcc + pret/pokeemerald — the model for reconstructing an original compiler and the reference matching decomp (`make compare` verifies the rebuilt ROM against the original SHA-1).
- decomp-permuter — searches semantically-equivalent C permutations for functions that are close but not matching; the standard tool for the last few diff lines.
