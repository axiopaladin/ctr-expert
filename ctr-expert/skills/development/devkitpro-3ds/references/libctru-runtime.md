# libctru runtime reference (devkitPro 3DS)

## Includes

- `#include <3ds.h>` is the umbrella: pulls in `3ds/services/fs.h`, `3ds/romfs.h`, gfx/console/hid/apt, `result.h`.
- `#include <citro2d.h>` pulls in `citro3d.h` + `tex3ds.h` + `c2d/*`.
- Those two cover FS + romfs + 3D; no extra service headers needed.
- `SCREEN_WIDTH`/`SCREEN_HEIGHT` are NOT global — examples `#define` them (top screen 400×240).

## FS / romfs surface

- libctru `FSUSER_*` = open/archive/management only. No `FSUSER_ReadFile`/`WriteFile`/`SeekFile`/`CloseFile` anywhere in libctru — file bytes come through newlib `FILE*`, which is the proven path for `.3dsx` romfs reads.
- Constants: `ARCHIVE_ROMFS 0x00000003`, `ARCHIVE_SDMC 0x00000009`, `PATH_EMPTY 1`, `PATH_BINARY 2`, `PATH_ASCII 3`, `PATH_UTF16 4`, `FS_OPEN_READ BIT(0)`.
- `Result FSUSER_OpenFileDirectly(Handle *out, FS_ArchiveID archiveId, FS_Path archivePath, FS_Path filePath, u32 openFlags, u32 attributes);`
- `FS_Path fsMakePath(FS_PathType type, const void *path);` — use `fsMakePath(PATH_EMPTY, "")` for the archive path.
- `.3dsx` embedded romfs: `romfsInit()` / `romfsExit()`, then `fopen("romfs:/<file>", "r")`. The embedded romfs is a newlib device; FS `ARCHIVE_ROMFS` may not resolve to it under a `.3dsx`, so an error code from `FSUSER_OpenFileDirectly(ARCHIVE_ROMFS, ...)` there is expected, not a bug.
- Raw service-level reads (CIA/NCCH route): hand-roll fs:USER CMIF ReadFile/CloseFile commands — libctru provides no wrapper.

## Minimal citro3d/citro2d render proof

Pattern mirrors `/opt/devkitpro/examples/3ds/graphics/gpu/2d_shapes`:

```c
gfxInitDefault();
C3D_Init(C3D_DEFAULT_CMDBUF_SIZE);          // 0x40000
C2D_Init(C2D_DEFAULT_MAX_OBJECTS);          // 4096
C2D_Prepare();
consoleInit(GFX_BOTTOM, NULL);              // text log -> bottom screen
C3D_RenderTarget *top = C2D_CreateScreenTarget(GFX_TOP, GFX_LEFT);
```

Frame loop:

```c
while (aptMainLoop()) {
    hidScanInput();
    if (hidKeysDown() & KEY_START) break;   // hidScanInput() must run first
    C3D_FrameBegin(C3D_FRAME_SYNCDRAW);
    C2D_TargetClear(top, bg);
    C2D_SceneBegin(top);
    C2D_DrawRectangle(x, y, 0, w, h, c0, c1, c2, c3); // C2D_Color32(r,g,b,a)
    C3D_FrameEnd(0);
}
```

Cleanup order matters: `romfsExit(); C2D_Fini(); C3D_Fini(); gfxExit();`

Color packing note: `C2D_Color32` in `c2d/base.h` is `(r | g<<8 | b<<16 | a<<24)`. Passing raw `0xRRGGBBAA` hex literals results in red and blue byte-swapping. Always use `C2D_Color32(r, g, b, a)` or `C2D_Color32b(r, g, b, a)` when specifying color values.

GPU telemetry (one-shot after the first frame, proves GXR ran): `C3D_GetProcessingTime()`, `C3D_GetDrawingTime()`, `C3D_GetCmdBufUsage()`.

citro3d links `GX_ProcessCommandList` + `gspInit` internally — a citro3d gate validates the raw GXR/GSP path without hand-building command lists.

## Build config + verification

- Makefile: `ROMFS := romfs` embeds the `romfs/` dir into the `.3dsx`; `LIBS := -lcitro2d -lcitro3d -lctru -lm` (3D libs before libctru).
- Build: plain `make` (requires the devkitPro toolchain: `$DEVKITPRO`/`$DEVKITARM` set and their `bin/` directories on PATH).
- Verify after adding a library:
  - `nm app.elf | grep -E "FSUSER_OpenFileDirectly|C3D_FrameBegin|GX_ProcessCommandList|gspInit"` — every expected symbol resolved.
  - `grep -c "<payload string>" app.3dsx` — romfs actually embedded.
- Canonical patterns live under `/opt/devkitpro/examples/3ds/` — read the matching example before reconstructing an init/cleanup order from headers.

## C++ and standard support

"Can we use C++ here / which standard" is TWO independent checks — the frontend accepting a `-std=` flag does not mean the bundled `libstdc++` implements that standard's library.

1. Frontend range: `arm-none-eabi-g++ --version`, then try `-std=c++NN`. devkitPro GCC 16 accepts `c++98`..`c++26`.
2. Stdlib level: `grep _GLIBCXX_RELEASE <c++-include-dir>/version.h` — this bounds real feature availability.
3. Prove it links, not just compiles (header-present ≠ works): compile+link a one-liner using one signature feature per standard — C++17 `std::optional`, C++20 `std::span`/`std::format`, C++23 `std::expected` — `arm-none-eabi-g++ -std=c++NN t.cpp -o /dev/null`. On GCC 16, C++17/20/23 compile+link cleanly; C++26 is frontend-accepted but its stdlib is unverified, so treat C++23 as the safe ceiling.

**Pitfall — the C++ headers are NOT under `$DEVKITARM/include/c++/`.** They live in the multilib tree `$DEVKITARM/arm-none-eabi/include/c++/<ver>/`. Globbing `$DEVKITARM/include/c++/*` returns "No such file" and every header reads as MISSING — a false negative that wastes a check. Find the real tree with `arm-none-eabi-g++ -print-file-name=include/c++` or `find $DEVKITARM -type d -path '*include/c++*'`.

Default project Makefiles are C-only (`src/*.c`, `-std=gnu11`, no `-lstdc++`). Opting into C++ is a Makefile change: add `.cpp` to the sources and make sure the final link uses the `g++` driver (or adds `-lstdc++` explicitly) so the standard library is pulled in.

**Custom-rule Makefiles** (ones that define their own `$(BUILD)/%.o: src/%.c` and `.elf` link rule, overriding `3ds_rules`) need three things, not just the glob: (1) a separate `$(BUILD)/%.o: src/%.cpp` pattern rule compiling with `$(CXX)` at `-std=c++NN`; (2) the objects list including the `.cpp` objects; (3) the final link switched from `$(CC)` to `$(CXX)`. `3ds_rules`' implicit C++ rules only apply when you haven't overridden them — verify by adding a one-line `.cpp` probe, `make`, then deleting it and rebuilding clean.

**Pitfall — mixing C++ into an existing C codebase: guard the C headers.** A project `.h` without `#ifdef __cplusplus extern "C" { … }` will C++-mangle its declarations when a `.cpp` includes them, and the link then fails with undefined references against the C-compiled objects. Add the guards to any project C header consumed from C++ (libctru/citro headers already carry their own).

**Pitfall — trust `make`, not the desktop LSP, for cross-compile diagnostics.** The host clang/IDE language server can't see the devkitARM include path and reports phantom errors on cross files (`'expected' file not found`, `C3D_Tex` unknown type) even when `make` compiles and links cleanly. The `make` output is the source of truth; don't "fix" LSP-only errors in a 3DS build.

## exefs-specific build configuration

For exefs executables (game binaries), the build differs from .3dsx homebrew:

```makefile
# Architecture flags (required for 3DS)
ARCH := -march=armv6k -mtune=mpcore -mfloat-abi=hard -mtp=soft

# Compiler flags for C files (NOT C++)
CFLAGS := $(ARCH) -g -Wall -O2 -ffunction-sections -fno-exceptions \
          -std=gnu11 -D__3DS__ $(INCLUDES)

# Linker flags - use 3dsx.specs for proper 3DS linking
LDFLAGS := -specs=3dsx.specs -g $(ARCH) -Wl,-Map,$(notdir $(TARGET)).map

# Library path for devkitPro libraries
LIBPATHS := -L$(DEVKITPRO)/libctru/lib

# Libraries (3D libs before libctru)
LIBS := -lcitro2d -lcitro3d -lctru -lm
```

**Critical differences from .3dsx builds:**

1. **Use `-specs=3dsx.specs`** — provides correct 3DS linking including VFP settings
2. **Use `-std=gnu11` for C files** — NOT `-std=gnu++11` (that's for C++)
3. **Remove `-fno-rtti`** — only valid for C++, causes warning on C files
4. **Add library path** — `-L$(DEVKITPRO)/libctru/lib` required for citro2d/citro3d/ctru
5. **Use `-mfloat-abi=hard`** — required for VFP support in 3DS libraries

**Build command:**
```makefile
$(CC) $(LDFLAGS) -o $@ $^ $(LIBS)
```

**Common errors and fixes:**
- "target supports VFP register arguments, output does not" → use `-specs=3dsx.specs`
- "cannot find -lcitro2d" → add `-L$(DEVKITPRO)/libctru/lib`
- "cc1: warning: command-line option '-fno-rtti' is valid for C++ but not for C" → remove `-fno-rtti` from CFLAGS
- "undefined reference to 'main'" → ensure main.c is in OBJS list

## ARM Mode vs Thumb Mode for CROs

**Important**: Original 3DS CROs are typically compiled in **ARM mode** (4-byte instructions), not Thumb mode (2-byte instructions). If you're building a CRO that needs to match the original binary, you must use ARM mode.

Check the original CRO's symbol CSV for the Mode column:
- `$t` = Thumb mode
- (empty) = ARM mode

If the original is ARM mode, ensure your compilation flags include `-marm` or remove `-mthumb`.

## CRO Linker Script Pitfalls

When building CRO files with devkitARM, be careful with linker script MEMORY regions:

**Problem**: MEMORY regions with gaps cause the linker to spread sections across memory, resulting in a much larger binary than the original.

**Bad**:
```ld
MEMORY {
  text (rx) : ORIGIN = 0x00100000, LENGTH = 0x00010000
  data (rw) : ORIGIN = 0x00120000, LENGTH = 0x00010000  /* Gap at 0x00110000 */
}
```

**Good**:
```ld
MEMORY {
  text (rx) : ORIGIN = 0x00100000, LENGTH = 0x00010000
  data (rw) : ORIGIN = 0x00110000, LENGTH = 0x00010000  /* Sequential, no gap */
}
```

Or use a single memory region for all sections.
