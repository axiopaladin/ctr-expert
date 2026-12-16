# Analyzing Decompiled Component Scope

When you need to understand what a component in a shipped game did and compare it to your minimal rebuild stub, use this workflow.

## The Pattern

1. **Find the decompiled functions** in `.ghidra/exefs/src/` or equivalent
2. **Read the original function** to understand its full complexity
3. **Compare struct sizes** and initialization patterns
4. **Map the scope**: original vs stub

## Example: 3DS gfl2::GflRuntime

### Original (retail binary)

- **Size**: ~0x390 bytes (912+ bytes) struct
- **Functions**: 10+ major functions (FUN_0010703c, FUN_0013b0f8, FUN_0011dd2c, etc.)
- **Responsibilities**:
  - Scene lifecycle management (init/update/draw/exit per module)
  - HID input state (buttons, touch, circle pad)
  - Heap management references
  - VBlank sync via SVC calls (0x3a, 0x23, 0x38)
  - Module loading coordination
  - Game object lifecycle (0xd5c byte main game object)

### Rebuild stub

- **Size**: ~24 bytes struct
- **Functions**: 4 minimal functions
- **Responsibilities**:
  - Frame tick counter
  - HID input adapter (libctru wrapper)
  - VBlank sync (libctru gfxSwapBuffers)
  - Minimal heap (bump allocator)

### Key insight

The original is a **full subsystem manager** with scene lifecycle, module coordination, and game object management. The stub is just the **boot skeleton** needed to pass Azahar Gate. The stub grows as later milestones add real game logic.

## When to Use This Pattern

- User asks "what did X do in the original?" for a component you've stubbed
- User wants justification for minimal implementation
- You're explaining why your rebuild differs from retail binary

## Sizing a god-object's dependency fan-out (reverse now vs defer)

Use when the candidate is a *manager that owns many subsystems* (a root/engine class whose ctor allocates + constructs a dozen sub-objects) and you must decide whether to reverse it fully now or rebuild a minimal skeleton and grow it later.

1. **Read the ctor / init** — owned sub-objects show up as `alloc(size)` + `construct(addr, ...)` pairs; the sizes and construct addresses are the dependency list.
2. **Resolve each sub-ctor address to a class** via the manifest: `grep -oE "[0-9a-f]+,<addr>,N[0-9][A-Za-z0-9_:]*E" .ghidra/exefs/manifest/function_names.csv`. Many ctor targets stay unnamed — that itself signals an unreversed subsystem, a reason to defer.
3. **Size each dependent subsystem** by counting attributed functions: `grep -c "N<ns>" .ghidra/exefs/manifest/function_names.csv` (e.g. the 3D scene graph `N2nw3gfx`, online `N6netapp`).
4. **Judge gate-relevance**: does the *current* milestone's Azahar/host gate actually touch that subsystem? A 2D boot/title gate typically does not touch 3D, online, or overworld-field code — those are later milestones.
5. **Decide**: defer subsystems the gate doesn't reach; rebuild the minimal container + registry skeleton (the same seams the real manager uses — it *is* a proc container + state machine with owned children) and hang each subsystem off it as a later milestone reaches it. The skeleton is low-debt and additive, not throwaway.

Navigation for this layout: decompiled `.c` files are bucketed by 0x10000 address range, so `FUN_0041a910` lives in `src/00410000.c`; find a definition with `grep -l "entry=<addr> " .ghidra/exefs/src/*.c`. `function_names.csv` = (addr,size,mangled-name); `string_refs_by_string.tsv` maps a string literal to the function(s) referencing it. The engine + CRO loader thunks live in `exefs`; a module's *real* content (e.g. `DllTitle`'s actual screen logic) lives in `.ghidra/cro/` — "reimplement module X" means going into the CRO, not just the exefs hook.

## Ghidra Reading Tips

- `FUN_0013b0f8` initializes offsets up to +0x388 → struct is at least 0x390 bytes
- SVC calls like `software_interrupt(0x3a)` show direct syscall usage
- Pointer offsets in struct initialization reveal field layout
- Cross-reference `functions.csv` manifest for function sizes and callers