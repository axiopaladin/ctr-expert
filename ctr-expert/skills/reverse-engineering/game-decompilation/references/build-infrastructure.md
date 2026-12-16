# Build Infrastructure for Decomp Projects

## C/C++ Shared Header Pitfalls

### Bool Type Conflict

When writing shared headers for C/C++ projects, the `bool` type causes LSP/compiler errors:

```c
// WRONG - conflicts with C++ built-in bool
typedef u8 bool;
#define true 1
#define false 0
```

**Fix:** Guard with `__cplusplus`:

```c
// CORRECT - works for both C and C++
#ifdef __cplusplus
#include <stdbool.h>
#else
typedef u8 bool;
#define true 1
#define false 0
#endif
```

### Other C/C++ Compatibility Issues

- **`restrict` keyword**: C only; use `__restrict` for C++ compatibility
- **`inline` functions**: C99/C++11 have different semantics; avoid in shared headers
- **Designated initializers**: C99 only; avoid in shared headers
- **Variable-length arrays**: C99 only; avoid in shared headers

## Delegation Makefile Patterns

### Top-Level Delegation

```makefile
# Top-level Makefile delegates to sub-projects
.PHONY: all exefs cro romfs

all: exefs cro romfs

exefs:
	@$(MAKE) -C exefs

cro:
	@$(MAKE) -C cro

romfs:
	@$(MAKE) -C romfs
```

### Sub-Project Makefiles

Each sub-project has its own Makefile with:
- Toolchain configuration (DEVKITPRO, DEVKITARM)
- Source discovery
- Build rules
- Clean targets

### CRO Module Makefile Pattern

```makefile
# Build all CRO modules from .ghidra sources
CRO_MODULES := $(shell ls -d $(CRO_BASE)/Dll* 2>/dev/null | xargs -n1 basename)

build-%:
	@MODULE=$$*; \
	SRC_DIR=$(CRO_BASE)/$$MODULE/src; \
	BUILD_DIR=$(BUILD_BASE)/$$MODULE; \
	OUT_FILE=$(BUILD_DIR)/$$MODULE.cro; \
	mkdir -p $$BUILD_DIR; \
	# Compile C/C++/asm files
	# Link with CRO linker script
	$(LD) $(LDFLAGS) -o $$OUT_FILE $$OBJS
```

## Namespace → Directory Layout

Namespaced code lives at the path its namespace spells, in the layout the public decompilations use (ctrdecomp/NintendoWare4Ctr): an umbrella `include/<ns>/<module>.h` that only includes, plus one class per header `include/<ns>/<module>/<prefix>_<Class>.h` with `#pragma once`. The class-header prefix is family-specific:

| Class | Header | Impl |
|---|---|---|
| `nw::gfx::OnScreenBuffer` | `include/nw/gfx/gfx_OnScreenBuffer.h` | `src/nw/gfx/gfx_OnScreenBuffer.cpp` |
| `nw::font::TextWriterBase` | `include/nw/font/font_TextWriterBase.h` | `src/nw/font/font_TextWriterBase.cpp` |
| `gfl::base::Singleton<T>` | `include/gfl/base/gfl_Singleton.h` | header-only template |
| `gfl::fs::ArcFile` | `include/gfl/fs/gfl_ArcFile.h` | `src/gfl/fs/gfl_ArcFile.cpp` |

- `nw` headers use the library name as prefix (`gfx_`, `font_`, `lyt_`); `gfl` headers use `gfl_` under the module dir (`gfl/base/gfl_Singleton.h` — the path its own assert string attests), not one flat `gfl/base.hpp` per namespace.
- Free functions with no class to name a file after (init/exit pairs, the LZ codecs) belong in the module umbrella; each `src/<ns>/...` TU includes the umbrella, not individual class headers.
- Nest namespaces one brace per component (`namespace nw { namespace gfx {`), and in the SDK-side classes name members `m_` with `Initialize`/`Terminate` for lifecycle.
- A file still at the include root whose class RTTI carries a namespace prefix is a pending move: `N3gfl2fs7ArcFileE` (cite the typeinfo string's address) proves `gfl::fs::ArcFile`, so that header belongs under `gfl/fs/`. Conversely, a header that includes `<3ds.h>`/`<3ds/types.h>` can never be part of a host-test TU — say so instead of calling it host-testable.
- Non-namespaced helpers (global-namespace classes, POD structs, typedefs) stay at the include root — do not manufacture a namespace for them. The same holds for a helper already sitting in a namespaced file: a codec with no RTTI/namespace evidence stays at global scope there (the LZ decompressors in `gfl/fs.cpp`), with one comment saying the namespace is unproven.
- Header guards follow the path: `include/gfl/proc/gfl_Proc.h` → `GFL_PROC_GFL_PROC_H`. Renaming the guard is part of the move.
- A header-only template gets no `.cpp`; an empty TU is a stub, not a translation unit. Say so instead of creating it.

### Recursive source discovery

`$(wildcard src/*.cpp)` silently ignores subdirectories: objects for `src/gfl/*.cpp` never build and the link fails on missing symbols.

```makefile
SOURCES    := $(shell find src -name '*.c')
CXXSOURCES := $(shell find src -name '*.cpp')
```

`$(patsubst src/%.cpp,$(BUILD)/%.o,...)` and the `$(BUILD)/%.o: src/%.cpp` rule both handle nested stems as-is (`%` matches `gfl/proc`), and the recipes already `mkdir -p $(dir $@)`, so objects land in `build/gfl/` with no other Makefile edit.

### Mechanical rename checklist

1. `git mv` tracked files; plain `mv` for a still-untracked file — `git mv` fails with "not under version control" and, in an `&&` chain, silently skips every later move.
2. Rewrite every `#include "old.hpp"` in `include/`, `src/`, **and** `tests/` — host tests include impls directly as `"../src/<path>.cpp"`.
3. Rename the guard at both ends of each header.
4. `make clean` before rebuilding: old flat `build/*.o` files are no longer in `$(OBJECTS)` and are not linked, so the build looks clean while stale objects sit in the tree. After the clean rebuild, read the link line — it must list only the new object paths; a vanished `gfx.o`/`texture.o` there is the proof the deleted TUs are gone.
5. Fix prose mentions of the old path in comments and the progress file; a stale path in a doc comment misleads the next reader.
6. **Renaming the identifier itself: replace the most specific spelling first.** A `replace_all` on `gfl::proc::Proc` → `gfl::proc::BaseProcess` also rewrites the prefixes of `gfl::proc::ProcState` and `gfl::proc::ProcFactory`, producing `BaseProcessState`/`BaseProcessFactory` that fail to compile far from the rename site. Rename whole tokens (longest first), then `grep -rn "BaseProcessState\|BaseProcessFactory"` to prove no compound was mangled; enum/alias names are the usual casualties.
7. **Re-read a file before renaming inside it.** Files change under a long session (the user or a parallel agent edits between your calls): a header can arrive already renamed while its callers are not, and the build then fails on symbols you never touched (`did you mean 'gfl::proc::Manager'`). Treat the on-disk file as truth — `ls -l --time-style=full-iso` shows which side moved — and propagate its names outward rather than reverting to your cached copy. Say in the report that the rename came from outside the session.

**Pitfall — the destination of a move is unread:** after `git mv`, `write_file` refuses the new path ("has not seen its full current content") although the old path was fully read. `read_file` the new path in full — no `offset`/`limit`, since any paginated read still counts as partial — then write.

Acceptance for a pure move is `make clean && make test && make`. Skip the emulator gate only when the user waives it for a behavior-free change — never for code that changes logic (repo rule: "compiles is not done").

**Pitfall — EOF newline:** patching a header's closing `#endif` line can leave the file without a trailing newline (the replacement lands on the previous line at EOF). After guard renames, check `tail -c 60 <file> | od -c` and re-add the newline.

### Consolidating headers for a host-test TU (proof first)

Per-class headers are the default layout, but a host-test TU may need consolidation when the include chain fights it. Header isolation for host tests is governed by what the include chain pulls in, not by how many files a namespace has — prove it before merging rather than reasoning about it: copy the candidate merged header into a scratch `gfl/<ns>.hpp` (keep the `#include "gfl/..."` lines), then

```bash
# each impl must still parse against the merged header
g++ -std=c++23 -Wall -Wextra -Werror -fsyntax-only -I<scratch> <impl>.cpp
# and a small TU that creates/destroys each singleton must link and exit 0
g++ -std=c++23 -Wall -Wextra -Werror -I<scratch> tu.cpp <impls>.cpp -o tu && ./tu
```

`<map>`/`<string>`/`<cstddef>` are fine on host g++ and devkitARM; one `<3ds.h>` anywhere in the chain is fatal to the host gate. That is the only boundary a merge can cross.

Merge mechanics: concatenate both doc blocks and the union of system includes into the namespace header, append the bodies to the existing `.cpp` inside its `namespace <ns> { }` block, delete the sibling header/TU, remove the now-redundant `#include` from every consumer, and repoint the host test at the merged impl (`#include "../src/gfl/<ns>.cpp"`). Two tests including the same merged impl is safe: each `tests/*.cpp` is its own binary and nothing else is linked into it. Accept with `make clean && make test && make`.

## Native Host-Test Gate for 3DS-Free Logic

A clean devkitARM cross-build to `.3dsx` proves compilation, not runtime — it happily links a double-free or undefined behavior into the new path. Split milestone tickets by concern so each has a gate that actually exercises the behavior:

- **Pure-logic / 3DS-free code** (state machines, registries, parsers with no 3DS/citro deps): gate on a **native host self-check** with host `g++`. Keep the unit 3DS-free (opaque `void*` context, no `<3ds.h>`) so it compiles standalone on the host.
- **gfx / render / input code**: gate in Azahar (screenshot + input).
- **Integration**: after a green cross-build, still read the child's diff and run the emulator yourself — a child's "build clean" self-report is not runtime proof.

Minimal `test` target alongside the `.3dsx` build (each `tests/*.cpp` is a self-contained single-TU that `#include`s the impl `.cpp` it exercises — no link lists, no devkitARM, independent of the target build):

```makefile
HOST_CXX      ?= g++
HOST_CXXFLAGS := -std=c++23 -O1 -Wall -Wextra -Werror -Iinclude
TEST_SRCS := $(wildcard tests/*.cpp)
TEST_BINS := $(patsubst tests/%.cpp,$(BUILD)/test/%,$(TEST_SRCS))

test: $(TEST_BINS)
	@for b in $(TEST_BINS); do echo "== $$b =="; ./$$b || exit 1; done
	@echo "ALL HOST TESTS PASSED ($(words $(TEST_BINS)))"

$(BUILD)/test/%: tests/%.cpp | $(BUILD)/test
	$(HOST_CXX) $(HOST_CXXFLAGS) $< -o $@

$(BUILD)/test:
	@mkdir -p $@
```

Keep declarations in the `.hpp` and bodies in the `.cpp` — re-declaring a class/enum in the `.cpp` (or the test TU seeing both copies) causes `multiple definition` errors.

## Linker Script Patterns

### CRO Linker Script

```ld
MEMORY
{
    code (rx) : ORIGIN = 0x00100000, LENGTH = 64K
    rodata (r) : ORIGIN = 0x00110000, LENGTH = 16K
    data (rw) : ORIGIN = 0x00120000, LENGTH = 8K
    bss (rw) : ORIGIN = 0x00130000, LENGTH = 4K
    imports (r) : ORIGIN = 0x00140000, LENGTH = 4K
    exports (r) : ORIGIN = 0x00150000, LENGTH = 4K
}

SECTIONS
{
    .cro_header : { KEEP(*(.cro_header)) } >code
    .text : { __text_start = .; *(.text*) } >code
    .rodata : { __rodata_start = .; *(.rodata*) } >rodata
    .data : { __data_start = .; *(.data*) } >data
    .bss : { __bss_start = .; *(.bss*) } >bss
    .imports : { __imports_start = .; *(.imports*) } >imports
    .exports : { __exports_start = .; *(.exports*) } >exports
    .cro_footer : { KEEP(*(.cro_footer)) } >code
}
```

### ExeFS Linker Script

```ld
MEMORY
{
    code (rx) : ORIGIN = 0x08000000, LENGTH = 16M
    rodata (r) : ORIGIN = 0x10000000, LENGTH = 8M
    data (rw) : ORIGIN = 0x18000000, LENGTH = 4M
    bss (rw) : ORIGIN = 0x1C000000, LENGTH = 4M
}

SECTIONS
{
    .text : { __text_start = .; *(.text*) } >code
    .rodata : { __rodata_start = .; *(.rodata*) } >rodata
    .data : { __data_start = .; *(.data*) } >data
    .bss : { __bss_start = .; *(.bss*) } >bss
}
```

## Toolchain Integration

### devkitPro Environment

```bash
export DEVKITPRO=/opt/devkitpro
export DEVKITARM=$DEVKITPRO/devkitARM
```

### Common Flags for ARM11 MPCore

**For C files:**
```makefile
CFLAGS := -march=armv6k -mtune=mpcore -mfloat-abi=hard -mtp=soft \
          -g -Wall -O2 -ffunction-sections \
          -std=gnu11 -D__3DS__
```

**For C++ files:**
```makefile
CXXFLAGS := -march=armv6k -mtune=mpcore -mfloat-abi=hard -mtp=soft \
            -g -Wall -O2 -ffunction-sections -fno-rtti -fno-exceptions \
            -std=gnu++11 -D__3DS__
```

**Note:** Use `-std=gnu11` for C files and `-std=gnu++11` for C++ files. Using the C++ flag on C files may cause compilation issues.

### 3DS ExeFS Build Flags

For 3DS exefs builds, use the devkitPro 3DS specs:

```makefile
# Linker flags - use 3dsx.specs for proper 3DS linking
LDFLAGS := -specs=3dsx.specs -g $(ARCH) -Wl,-Map,$(notdir $(TARGET)).map \
           -L$(DEVKITPRO)/libctru/lib

# Force devkitARM compiler (use := not ?= to override system cc)
CC := $(DEVKITARM)/bin/arm-none-eabi-gcc

# Architecture flags
ARCH := -march=armv6k -mtune=mpcore -mfloat-abi=hard -mtp=soft
```

**Key points:**
- `-specs=3dsx.specs` is essential for proper 3DS linking (provides VFP settings, startup code, etc.)
- `-mfloat-abi=hard` required for VFP-compatible linking with 3DS libraries
- Use `CC :=` (not `CC ?=`) to force devkitARM compiler over system `cc`
- Add `-L$(DEVKITPRO)/libctru/lib` for library discovery

### Incremental Build Workflow

For decomp projects, build incrementally from minimal executable:

1. **Phase A: Minimal Boot Executable**
   - Create `main.c` with basic 3DS service init (gfxInitDefault, C3D_Init, C2D_Init)
   - Verify it builds and runs on hardware/emulator
   - Proves build infrastructure works

2. **Phase B: Boot Path Identification**
   - Analyze Ghidra manifest to identify boot sequence functions
   - Document key functions and their dependencies

3. **Phase C: CRO Loading Infrastructure**
   - Create CRO loader interface and stub implementations
   - Integrate into boot sequence
   - Test loading stub modules

4. **Phase D: Game Code Integration**
   - Port utility functions from Ghidra sources
   - Port core system functions
   - Port game-specific code incrementally

### Libraries

```makefile
LIBS := -lcitro2d -lcitro3d -lctru -lm
```

## Validation Tools

### ROMFS Validation

```python
# tools/romfs_validate.py
# Validates ROMFS structure and counts assets
```

### CRO Analysis

```python
# tools/cro_analyze.py
# Analyzes CRO modules and their dependencies
```

## Common Pitfalls

1. **LSP false positives**: LSP may not understand cross-language compatibility; verify with actual compiler
2. **Toolchain path issues**: Ensure DEVKITPRO/DEVKITARM are set correctly before running make
3. **Missing source files**: CRO modules may have empty `src/` directories; handle gracefully
4. **Linker script errors**: Verify memory regions don't overlap and sections are properly aligned
5. **Include path ordering**: Common headers should come before platform-specific headers
6. **Build artifacts in git**: Add `*.o`, `*.map`, `*.elf`, `*.cro` to `.gitignore` to avoid committing build artifacts
7. **C standard flags**: Use `-std=gnu11` for C files and `-std=gnu++11` for C++ files — don't mix them
8. **`grep -E "error|warning"` over make output false-positives on the flags.** Every echoed compile line contains `-Werror`, which matches `error`, so a clean build reports a non-zero count. Grep `error:|warning:` (with the colon), or trust the exit status: `make -j8 2>&1 | grep -cE "error:|warning:"` must print `0`.

## Python Code Generation Pitfalls

### f-string Syntax with C Braces

When generating C code using Python f-strings, nested braces can cause syntax errors:

**Wrong:**
```python
line = f'    {{{entry["key1"]}, {entry["key2"]}}}'
# SyntaxError: single '}' is not allowed
```

**Correct:**
```python
# Use string concatenation instead
line = "    {" + str(entry["key1"]) + ", " + str(entry["key2"]) + "}"

# Or use format() for float values
line = "    {" + str(key1) + ", " + format(val1, '.8f') + "f}"
```

**Alternative:**
```python
# Use .format() or % formatting
line = '    {%d, %d, %.8ff}' % (key1, key2, val1)
```

This is especially common when generating C struct initializers from table data extracted from binaries.
