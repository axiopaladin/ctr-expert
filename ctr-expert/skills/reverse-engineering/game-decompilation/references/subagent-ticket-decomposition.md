# Subagent Ticket Decomposition for Game Decompilation

When orchestrating multi-milestone game decompilation and recompilation projects, break large vertical slices into small, tightly bounded tickets that small/low-powered subagents can execute autonomously without hallucination or scope creep.

## Core Decomposition Principles

1. **Strict Ticket Boundaries (≤300 LOC):**
   - Each ticket covers exactly one function cluster or class (e.g., a parser, a texture loader, or a 2D scene wrapper).
   - Explicitly declare `Read only:`, `Edit only:`, and `Do not touch:` paths. Never let subagents decide which files to create or touch.
2. **Binary Citation Enforcement:**
   - Every struct field, magic constant, and algorithm offset must cite Ghidra disassembly/manifest addresses (`// exefs 0x0014D144, offset +0x18`).
   - Forbid guessing structures or magic numbers from generic format specs or general knowledge.
3. **Runtime Gate ("Compiles is not done"):**
   - Every ticket must terminate with a verifiable runtime gate:
     - Emulator runtime assertion or log output check.
     - Visual inspection via emulator frame screenshot (e.g., `azahar_screenshot`).
     - Or a standalone host test for pure parsers/decompressors.
4. **Selective RomFS Staging in Build Rules:**
   - Shipped game RomFS dumps are multi-gigabyte (e.g., 1.8GB); bundling full RomFS into `.3dsx` or emulator images fails or times out.
   - When a ticket requires a new asset file (e.g., `romfs/a/0/7/2`), explicitly permit editing `Makefile` **only** to add targeted staging rules (`$(ROMFS)/a/0/7/2: romfs/a/0/7/2`). Prohibit blanket directory copies.

## DAG Planning & Concurrency Rules

- **Workspace Isolation via Git Worktrees:** Parallel subagents sharing the same local repository must not work in the same checkout directory. The orchestrator must create an isolated worktree for each parallel task (`git worktree add /tmp/<task-name> <branch-name>`), symlink gitignored assets/submodules (`romfs`, `.ghidra`), and rebase/merge the branch back to `master` upon completion. When both tickets wire into the shared integration file (e.g. `src/main.cpp`'s boot/render loop), the merge conflict is **expected, not a failure**: resolve by combining both sides' includes, init, draw, and cleanup — never picking one side — then rebuild with 0 warnings and pass one combined Azahar gate (all features on one screenshot) before deleting the worktrees and ticket branches.
- **No Open-Ended Asset Hunting:** Do not assign low-powered subagents exploratory tasks to locate textures or audio across packed RomFS archives. The orchestrator must pre-identify the exact GARC archive, subfile index, container header/footer offsets, and pixel/cipher formats before writing the ticket.
- **Independent Parallel Tracks:** Separate data-layer work (e.g., text archive cipher/decryption, binary format parsing) from presentation-layer work (e.g., 2D/3D renderer setup). These have disjoint file sets and can be dispatched in parallel.
- **Emulator Hardware Serialization:** Only one agent may interact with the emulator (Azahar) at any time. When multiple tasks require emulator gates, serialize their execution or gate intermediate tasks on host tests, reserving emulator gates for pipeline integration.
- **Subagents don't inherit the skill library:** a child cannot rely on skills the orchestrator has loaded, so inline the governing skills' known pitfalls directly into the ticket context — e.g. citro2d packs colors with Red in the low byte (pass components via `C2D_Color32()`, never raw `0xRRGGBBAA` literals), and error-wait loops must poll `hidScanInput()` plus flush/swap/VBlank or the console never renders. Otherwise the child rediscover-documented pitfalls at runtime and burns its budget on them.
- **Integration Ticket as Milestone Close:** Always end a milestone with a dedicated integration ticket that merges the component outputs (e.g., blitting the extracted texture and rendering the decoded string), verifies the visual gate via screenshot, and updates the progress checklist (`PLAN.md`).

## Standard Ticket Template

```markdown
## Ticket: <Short Descriptive Name>
- **Dependencies:** <Prerequisite ticket names or numbers>
- **Read only:** `<list specific Ghidra export files and existing repo headers>`
- **Edit only:** `<exact .hpp, .cpp, or Makefile target>`
- **Do not touch:** `<prohibited files/directories>`
- **Goal:** Reimplement `<specific behavior/class>` citing Ghidra addresses, keeping under 300 LOC.
- **Done when:** `make` passes with 0 warnings AND `<exact emulator log / screenshot / test assertion>` passes.
- **If blocked:** Stop and report the exact blocker (unresolved symbols or missing offsets) rather than stubbing.
```
