# Finding C++ class structure in Ghidra exports

Use when deciding whether a decompiled entity "was a class in the original", auditing whether a rebuild's C++ structure is evidence-based, or answering "should we convert this struct to a class". Works on stripped exports (manifest full of `FUN_`/thunk names) — function names are then useless and evidence comes from strings + decompiled-code patterns.

## Evidence hierarchy (strongest first)

1. **RTTI typeinfo name strings.** Itanium-mangled nested names survive in the string table: `N<lam><comp>…E` / `ZN…E`. Grep the strings export: `grep -E "\t(N[0-9]|ZN[0-9])" strings.tsv`; count them (`grep -c`) to gauge how C++-heavy the binary is. Demangle: c++filt passes bare type strings through unchanged (it only rewrites full `_Z…` names) — wrap each string in the typeinfo-name encoding and pipe: `echo "_ZTSN3gfl4heap11GflHeapBaseE" | c++filt` → `typeinfo name for gfl::heap::GflHeapBase`; keep only rows c++filt actually rewrote — that also filters plain identifiers (`NodeId`, product codes) matching the pattern but not mangled. For batch work or without c++filt, try the `itanium_demangler` pypi package. Components are `<length><name>`; templates appear as `I…E`. Presence proves the class existed with RTTI on.
2. **Vtable install (constructor).** Decompiled C whose first statement writes a data label into the first argument — `*param_1 = &DAT_XXXX;` — is installing a vtable pointer. The `DAT_` address is the vtable (in `.data.rel.ro`).
3. **Vtable-dispatch calls (virtual methods).** Pattern `(**(code **)(*param_1 + 0x18))(param_1, ...)`. Grep `\(code \*\*\)` — the cast carries **two** asterisks; searching `code \*\*\*` matches nothing (cost a full scan round once). Per-block counts map class-heavy regions: `grep -cE "\(code \*\*\)" src/*.c | sort -t: -k2 -rn`.
4. **`this`-offset clusters.** Functions taking one pointer and reading/writing fixed offsets (`*(int *)(param_1 + 0x138)`, chained `*(*(param_1 + 0x138) + 0x78)`) are accessor methods. An init/reset zeroing a span of offsets is a constructor/init; the highest offset touched bounds the object's minimum size — compare against the rebuild struct's size to see whether it models a projection.
5. **Assert/debug strings.** Source paths (`…/include/base/gfl_Singleton.h`), `Class::method` format strings (`RootDO::AddDuplicaLocation`, `UdsNode::Participate:…`), and invariant messages (`"!m_instance"`) name classes, methods, and singleton/template instantiations. Grep strings.tsv for `::` and known header basenames.

## Reconstructing a template singleton (shape-match)

When the rebuild needs the original's global-subsystem shape, these five artifacts give you the whole template — no guessing:

- **Header path and assert line come from the assert string.** Grep strings.tsv for the engine's include dir; the string at a low address (e.g. 0x0010bdf4) is the source-path literal, and the second argument of the assert call in the decompiled body is the **line number in that header** (`0x32` = 50). Mirror the original's namespace in the rebuild's own path (`include/gfl/base.hpp` — the namespace drives the path, not the original filename; layout and move mechanics in `build-infrastructure.md`).
- **One publish site per instantiation, shaped `ctor`.** The pattern is `if (DAT_<slot> != 0) assert("!m_instance"); DAT_<slot> = param_1; <field inits>`. Several adjacent functions with that shape (e.g. 0x0010bd98 / 0x0010be38 / 0x0010bf8c) are the same template's constructors for different `T`, each publishing into its **own** global slot (DAT_0062f7e8 / …f7ec / …f7f0). Cite each slot address in the class comment.
- **The accessor is a bare slot read:** `undefined4 FUN_x(void) { return DAT_<slot>; }` — that is `Singleton<T>::instance()`. Its address is your citation for the accessor.
- **Prove the template, don't assume it.** RTTI typeinfo names carry the instantiations (`N3gfl4base9SingletonIN9xy_system5event18SystemEventManagerEEE` → `gfl::base::Singleton<xy_system::event::SystemEventManager>`); decoding them also tells you how many instantiations exist (20+ is typical), which is the scope decision below.
- **Model only what the boot path reaches.** The original exposes 20+ subsystems as singletons; a rebuild instantiates the template only for the ones its current boot chain actually touches, and says so in one comment — porting all 20 is dead code, porting none loses the shape.

Two divergences to state rather than paper over:

- The decompiled "create" usually takes an **already-allocated pointer** (it is a constructor publishing `this`). A rebuild's `static T* create()` factory wrapping `new T()` is the readable C++ equivalent; note the divergence in one line instead of pretending the signature is original. The allocation sits in the caller and the decompiler drops the argument, so the call site reads `p = FUN_alloc(size); if (p) x = FUN_ctor();` — a zero-arg call to a function whose body writes through `param_1`. Do not read the missing argument as "the ctor allocates" or "nothing is allocated". The same boot code usually caches the result in its own field/global too (`DAT_006310a4 = x`, alongside the singleton slot) — one instance, two globals; the owner's cache is not a second subsystem.
- **Keep the create-twice assert.** It is the load-bearing invariant of the shape; a rebuild that copies `create()`/`instance()` but drops the assert has copied the API and lost the contract. On host tests, exercise the legal sequence (create → instance identity → destroy → re-create) — an assert path aborts by design, so don't try to unit-test it — and instantiate two different `T`s to confirm their slots are independent (a shared slot means the static member ended up in a non-template base).
- Keep the template header free of platform globals (heap objects, libctru types) so pure-logic headers that include it still compile in host tests; allocate with `new` unless the original's heap is itself under test.

Runtime proof (emulator): read the template's static member by its fully qualified DWARF name and dereference it — recipe in the `azahar-mcp` skill.

## Methods vs free functions

- No params (or value-only params), stack locals only, no offset writes through the first arg → free function; do not make it a method on faith.
- Buffer→buffer transforms (two pointer params, no field offsets, no vtable calls) → function, not method.
- A cited "class evidence" address that turns out stateless → the class model is synthetic; label it as such in code comments instead of citing the address as proof.
- Ghidra `params=0` in manifest/decomp headers is unreliable — `this` is often hidden by signature recovery; judge from the function body, not the signature line.

## Recovering a function's original name

Use when asked "what was this called in the original" or "do the strings/RTTI name it". Work outward from the function's address through every name-bearing artifact; if all come back empty, the honest answer is "no name recoverable — cite the address".

1. **`manifest/function_names.csv`** (`function,entry,mangled_name,demangled_name,string_addr,kind`) is the only table that gives recovered names. It is a **many-to-many evidence table** — one row per (function, cited class typeinfo), sorted by entry then name. A function can cite several classes: a ctor/factory that instantiates multiple classes' vtables, or a manager that writes subobject vptrs. A row exists only when the function references a typeinfo/string it can be chained from (`kind=chain`); the demangled name can be a *base class* or a class the function merely constructs. A function absent from this table installs no vtable and touches no typeinfo — it was a free function and its name is unrecoverable.
2. **`manifest/string_refs.csv` / `string_refs_by_string.tsv`** list function→string references. Codecs, allocators and math helpers reference no strings at all, so their absence is expected, not an export bug.
3. **`functions.csv`** carries callers/callees. Use it to name the *neighbourhood*: follow the callers into `function_names.csv`. A decoder called from `nn::fs::FileInputStream` and from the `gfl_DefaultShader.bcsdr` loader is a shared utility, not a method of either.
4. **`cro/<Module>/imports.csv`** columns are `patch_loc,type,addend,kind,source,target_vaddr,target_name,thunk_fn`. `source=|static|` with an auto-generated `target_name=FUN_x` is an **anonymous** import — it proves another module uses the function, never its name. Only rows whose `target_name` is not `FUN_…`/`thunk_FUN_…` are real symbol names; count them before concluding "no named imports exist" for the whole image.
5. **Filter to own-class evidence before renaming** (CSVs alone cannot: the chain records that a vtable address was written, not into what). Read the ELF and require one of two tests per (function, class) row; both reject factories whose stores go into freshly allocated objects:
   - **vtable slot:** function entry is one of the class vtable's function slots → destructor / virtual method of that class. Decode the vtable address from the `via` path as the node immediately followed by `node-4` (the typeinfo slot); `via` shapes differ. `ldr rX,[pc,#imm]` targets are computed from `insn_addr+8` and literal pools sit **after** the function's `end`, so decode instructions from the ELF body, not the manifest.
   - **`this`-vptr store:** the function stores the class vtable address at offset 0 of the incoming `r0` (`this`), tracking `mov` aliases and clobbering r0–r3 on `bl`/`bx`. Require offset 0: a destructor also writes secondary subobject vtables at `[this + 8]` etc. (e.g. a dtor writes `ArcFile` at `[r0]` and `RomFile` at `[r0+8]`; only `ArcFile` is its class). Among several offset-0 writes in an inlined derived ctor, the **last** write is the most-derived class (base ctors are inlined first).
   - **Bound the vtable read**: adjacent vtables sit back-to-back (`ArcFile` at `0x5dd508`, `RomFile` address point at `0x5dd518`); stop scanning slots at the next vtable's `(offset-to-top, typeinfo)` pair (`w == 0` or negative small and next word points into rodata) or a 32+-slot window will attribute another class's methods.
   - Drops: functions with inlined base ctors still show base-class evidence via `vt` or early writes — drop them or take the last offset-0 store; don't guess.
6. Names in the rebuild that no source above produced are the rebuild's own (`safe_lz_decompress` / `unsafe_lz_decompress`). Say so in the report and keep the address as the citation; do not invent a namespace, class, or plausible SDK name to make a comment look authoritative.

## Auditing the rebuild's namespace and class names

Rebuild headers drift into claims the binary never made; audit every namespace/class name against typeinfo instead of trusting the comment.

- **Parse mangled components by their length prefix.** `N3gfl2fs7ArcFileE` is `gfl::fs::ArcFile`: components are `3gfl` + `2fs` + `7ArcFile`. A namespace named `gfl2` would mangle as `N4gfl2…`; `grep -o "N4gfl2" strings.tsv` returning nothing proves a `gfl2::…` claim (e.g. `gfl2::gfx`, `gfl2::heap`) came from misreading `3gfl` + `2fs`. The real heap classes are `nw::ut::HeapBase`/`FrameHeap`, `nn::fnd::IAllocator`, `nw::os::IAllocator`.
- **Map the rebuild's names onto the leaf namespaces that actually exist:** `grep -oE "N[0-9][A-Za-z0-9_]*E" strings.tsv | sort -u`, then resolve each candidate through RTTI + vtable/ctor before keeping it in a header. Gen-6 Pokémon graphics namespaces: `nw::gfx` (engine drawables/contexts), `gfl::grp`/`gfl::grp::g3d` (game wrapper), `nw::font`/`nw::lyt` (text/layout).
- **When the evidenced class exists, split the wrapper instead of keeping one blob.** A rebuild "2D gfx" doing target + draw state maps onto `nw::gfx::OnScreenBuffer` (drawable) and `nw::gfx::RenderContext` (submission); a BCLIM loader maps onto the game-side `gfl::grp::g3d::Texture`; a text drawer onto `nw::font::Font` (+ `nw::font::RectDrawer`). Keep the original class names and cite TI + ctor for each; state in the header that method names are the rebuild's own when the vtable was not resolved.
- **Correct stale citations in place** — delete prose naming a function as something it is not (a locked stream read cited as "the parse method", region/heap init cited as framebuffer setup) rather than appending a correction below it.

## Struct→class conversion in a rebuild (decision framework)

Check the project's stated goal (PLAN.md or equivalent) before advising:

- **Byte-exact target:** vtables, header inlining, and compiler-generated ctors/dtors change codegen — every addition needs objdiff scrutiny; prefer keeping 1:1 free functions.
- **Functional-equivalence target (common case):** conversion is safe, and often *more* faithful to the original source language, when (a) each method maps 1:1 to a real original function at a cited address, (b) no virtuals/inheritance/RAII are invented without vtable/RTTI evidence, (c) definitions stay out-of-line, (d) no behavior changes ride along. Invented structure and function-boundary drift erode the map; the language itself does not — shipped C++ engines routinely decompile to struct-plus-function clusters.
- **Mixed-language rebuild:** headers included from both C and C++ TUs stay C-compatible (`extern "C"` guards; `bool` guard per main rule 8); headers containing `class` are C++-only, so every TU including them must become `.cpp`. Class members default to private — free-function accessors stop compiling; move the functions into the class or adjust access.

## Resolving a vtable to its class and methods

Code-only exports show `&DAT_…` as a vtable pointer but not what it points at. When the dump keeps the data sections (`ro.bin`, `rw.bin`, `exefs.elf` next to the extracted exefs), resolve it instead of guessing:

- **Address → file offset:** `ro.bin` maps at a fixed base (0x57a000 in this family), so `offset = VA - base`; the other segments have their own base. Out-of-range means you are reading the wrong segment.
- **Class name:** `*(u32 *)(vtable - 4)` is the typeinfo pointer, and `*(u32 *)(typeinfo + 4)` points at the mangled name. Read both through the base mapping and demangle — one lookup settles which class a `&DAT_` belongs to (`N3gfl2fs7ArcFileE` → `gfl::fs::ArcFile`).
- **Methods:** every word from the vtable address onward is a function address. Slots already recovered appear in `functions.csv`; slots that are missing are unanalyzed code — disassemble them straight from the ELF rather than concluding they do not exist:

  ```
  $DEVKITARM/bin/arm-none-eabi-objdump -d --start-address=0x4c71c8 --stop-address=0x4c7200 contents/exefs.elf
  ```

- **Slot numbering follows the call shape.** `(**(code **)(*p + 0xc))(p)` is slot `+0xc`; the decomp's `+0x24`/`+0x28` calls place those methods directly. Map the slots first, then read the bodies to learn the layout the class actually parses.
- The accessor's own body is the layout evidence: a `ldrh [buffer+0xb4]` count or a 0xc entry stride overrides any prose claim about the format.

## Pitfalls

- Stripped symbols → manifest function names are meaningless; go straight to strings.tsv + code patterns.
- Code-only exports lack data sections: vtable pointers (`&DAT_…`) are visible but their contents are not. If the dump's `ro.bin`/ELF are not at hand, say so instead of guessing; with them, resolve the slots as described above.
- RTTI proves existence, not layout: field offsets still need per-field Ghidra citations; a small rebuild struct modeling a large original object is a projection — label it.
- Originals may be C++ even when the decomp reads as C (armcc/Clang emit C-shaped code); check RTTI density before answering "is C++ a deviation from the original".
- Spot-check one module before batch-analyzing a whole module set: shared libraries may be built without RTTI — measured on one shipped game, 145/145 CRO modules had zero mangled strings while the main executable carried thousands of typeinfo names. Grep the module's strings manifest for `N[0-9]`/`_Z` first; if absent, the module is a dead end for type evidence and all class evidence lives in the main executable.

## Report format

Tier verdicts — confirmed / plausible / not-a-class / synthetic — one entry per entity the rebuild models, each with cited evidence addresses (string offsets, function entries, vtable `DAT_` labels).
