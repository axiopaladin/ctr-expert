---
name: devkitpro-3ds
description: "Use when building/porting 3DS homebrew via devkitPro."
version: 1.0.0
license: MIT
metadata:
  hermes:
    tags: [3ds, homebrew, devkitpro, libctru, citro3d, citro2d, toolchain]
    related_skills: [azahar-mcp, game-decompilation, nintendo-3ds-internals]
---

# 3DS Homebrew with devkitPro

Task class: building `.3dsx` homebrew for 3DS with devkitPro (libctru, citro3d/citro2d) — including SDK-validation prototypes ahead of a real game port. Downstream of `game-decompilation` (which scopes decomp/recomp only); this skill covers the homebrew runtime side.

## Always-on rules

1. **Prove service paths on a minimal template before porting game code.** Each validation gate = one minimal `.3dsx` exercising one service path (romfs/FS read, GPU render), built, run, and confirmed before moving to the next.
2. **Emulator pass ≠ hardware pass.** Azahar/citra tolerate undeclared SVCs; Luma3DS on real hardware enforces SystemCallAccess and kills the process. Any gate touching `fs:USER`, `gsp::Gpu`, or raw SVCs must be re-validated on a real console before the port is called viable.
3. **libctru's `FSUSER_*` is open/archive/management only — there is no `FSUSER_ReadFile`/`WriteFile`/`CloseFile`/`SeekFile`.** File bytes come through newlib `FILE*` (`fopen`/`fread`/`fclose`). Don't hunt for a raw FS read wrapper; service-level reads (the CIA/NCCH route) require hand-rolled CMIF commands. Signatures/constants in `references/libctru-runtime.md`.
4. **A `.3dsx`'s embedded romfs is a newlib device (`romfs:/...`), not FS `ARCHIVE_ROMFS`.** `FSUSER_OpenFileDirectly(ARCHIVE_ROMFS, ...)` may return an error under a `.3dsx` — expected and informative, not a link failure. Validate raw FS-archive paths against a real CIA/NCCH build. Observed result: `0xE0E046BE` = RM_FS (module 17) / description 702 "invalid path" / RS_INVALIDARG — the FS service can't resolve a path in a RomFS archive that isn't mounted for a `.3dsx`. Decode any `Result` with libctru `result.h` macros — level `(res>>27)&0x1F`, summary `(res>>21)&0x3F`, module `(res>>10)&0xFF`, description `res&0x3FF` — then look the module+description up in the `nintendo-3ds-internals` skill (kernel error codes in `references/07-syscalls-ipc.md`, per-service result codes via `references/services/index.md` — a local 3dbrew dump, no web search needed; fs-specific descriptions: 101 archive-not-mounted, 120 title-not-found, 230 invalid-open-flags, 702 invalid-path).
5. **Verify linkage explicitly after adding a library.** `nm` the `.elf` for each expected service symbol (`FSUSER_OpenFileDirectly`, `C3D_FrameBegin`, `GX_ProcessCommandList`, `gspInit`, …) and `grep` the `.3dsx` for the embedded romfs payload. A clean link can still hide a missing symbol, and a successful build proves nothing at runtime.
6. **Standing instructions are project-scoped.** A rule stated for one repo (e.g. commit-on-progress in a decomp repo) does not auto-apply to a sibling directory (e.g. a port project held out of version control) — confirm scope before any git operation.
7. **Mirror the bundled examples, not your memory of the headers.** devkitPro ships canonical patterns under `/opt/devkitpro/examples/3ds/` (romfs, graphics/gpu/2d_shapes, …); copy their init/cleanup order rather than reconstructing it.
8. **Poll `hidScanInput()` and swap/VBlank inside every `aptMainLoop()` branch — including error screens.** `hidKeysDown()` returns stale state without `hidScanInput()`, and console text will not render without `gfxFlushBuffers()`, `gfxSwapBuffers()`, and `gspWaitForVBlank()`.
9. **Host LSP type/header errors are false positives in a 3DS project** — the editor's clang has no cross-compile include path, so `3ds/types.h` 'not found' cascades into `u32`/`u8`/`bool` 'unknown type' and 'undeclared' errors on your own types. Don't chase or 'fix' them (adding includes/shims breaks the real build); the devkitPro `make` output is the source of truth.
10. **citro2d packs colors with Red in the low byte (`RGBA8` as `r | g<<8 | b<<16 | a<<24`).** Raw hex literals formatted as `0xRRGGBBAA` passed directly to `C2D_TargetClear` or draw calls render byte-swapped (red and blue swapped, e.g. blue renders as orange/red). Always construct colors using `C2D_Color32(r, g, b, a)` or `C2D_Color32b(r, g, b, a)` (c2d/base.h).

## Workflow: SDK-validation prototype

1. Start from a minimal template (hello-world `.3dsx`) already confirmed to boot on the user's emulator.
2. Add one service path per gate. Romfs embedding: set `ROMFS := ...` **and** verify `--romfs=$(ROMFS)` is actually passed to `3dsxtool` in custom Makefiles (otherwise `romfs:/` compiles and links but is empty at runtime); when a dumped game `romfs/` is >100 MB, stage only the active test files into `build/romfs/` instead of embedding the whole tree. With the 3D stack, `LIBS := -lcitro2d -lcitro3d -lctru -lm`.
3. Build with plain `make` (requires the devkitPro toolchain: `$DEVKITPRO`/`$DEVKITARM` set and their `bin/` directories on PATH).
4. Verify per rule 5: `nm` the `.elf`, `grep` the `.3dsx`.
5. Hand the `.3dsx` to the user to run; report what to look for on each screen and what each result code means — including the cases where an error code is the *expected* outcome.
6. Render proofs: minimal citro3d/citro2d recipe (console on bottom screen, 3D target on top, cleanup order) in `references/libctru-runtime.md`.

## References

- `references/libctru-runtime.md` — libctru service-surface details (FS/romfs signatures + constants), the minimal citro3d/citro2d render-proof recipe, build config (including exefs-specific build flags, VFP linking, and C++/standard support), and verification commands.

## Related Skills

- `game-decompilation` — covers decomp/recomp strategy (`skill_view("game-decompilation", "references/build-infrastructure.md")` for shared headers, Makefiles, linker scripts; `skill_view("game-decompilation", "references/cro-format-building.md")` for CRO format and building).
