---
name: azahar-mcp
description: Test 3DS homebrew via Azahar emulator MCP.
version: 1.0
author: ctr-expert
license: MIT
metadata:
  hermes:
    tags: [testing, emulator, 3ds, mcp, azahar]
    related_skills: [devkitpro-3ds, game-decompilation, nintendo-3ds-internals]
---

# Azahar MCP — 3DS Emulator Testing

## When to Use

Use when testing 3DS homebrew apps via Azahar emulator through MCP.

## Setup

Container `azahar-mcp` serves MCP over HTTP with Azahar 2127+ (reference compose default: `http://localhost:3000/mcp`).

- **Compose/Dockerfile**: `github.com/axiopaladin/azahar-mcp-docker` — packages `mcp-azahar` (upstream: `github.com/michvllni/mcp-azahar`) with an mcp-proxy HTTP bridge. Build and run instructions live in that repo.
- **Working dir**: `/work` inside the container (a host `projects/` directory is bind-mounted there)
- **Files**: Place apps in that host `projects/` directory (adjust the host path to your setup)
- **Paths**: Use relative paths like `port/port.3dsx` (NOT absolute host paths)

## Core Workflow

1. **Launch app** (stage the matching ELF beside it — symbol reads use it):
   ```
   azahar_launch: {app: "port/port.3dsx", elf: "port/port.elf"}
   ```
   Copy both the `.3dsx` and the `.elf` from the build into the projects subdirectory on every rebuild. A stale `.elf` sitting next to a fresh `.3dsx` still resolves symbols — at the previous build's addresses — so reads look plausible and are wrong.

2. **Interact**:
   - `azahar_press: {buttons: ["A"], for_ms: 120}` — press (button names are an array)
   - `azahar_hold: {buttons: ["L"]}` — hold until release
   - `azahar_release: {buttons: ["L"]}` — release held
   - `azahar_touch: {x: 160, y: 120}` — touch screen
   - `azahar_circle_pad: {x: 154, y: 0}` — move circle pad

3. **Observe**:
   - `azahar_screenshot: {screen: "both"}` — capture frames
   - `azahar_logs: {tail: 30}` — read emulator log (pass `tail` and/or `contains` to avoid dumping the full startup config log)
   - `azahar_status: {}` — check session status

4. **Inspect memory** (build with `-g` for symbols):
   - `azahar_symbols: {filter: "state"}` — list variables
   - `azahar_read_symbol: {target: "player.health"}` — read by name
   - `azahar_read_memory: {address: "0x00100000", length: 16}` — read by address
     (the two tools have different schemas: `read_memory` accepts only `address` +
     `length`; `target`/`type` belong to `read_symbol` and are rejected there)

   **Prove an internal invariant, not just "it renders"** — a screenshot passes a
   build that never executed the code path in question; a symbol read does not:
   - C++ statics, including template static data members, resolve by their fully
     qualified DWARF name:
     `azahar_read_symbol: {target: "gfl::base::Singleton<gfl::proc::Manager>::instance_"}`
     → `{address, type: "*class Manager", value: 134470768}`.
   - A pointer's `value` is the decimal address of the object; feed it back as hex:
     `azahar_read_memory: {address: "0x<hex>", length: 16}` shows the live fields
     (e.g. first word = current-proc pointer, second = state enum). Non-null slot +
     live fields = the boot path really went through that global.
   - A bare member name does not resolve for namespaced/template symbols — use the
     exact qualified spelling DWARF reports. After a class rename the old spelling
     resolves to nothing, so `azahar_symbols: {filter: "Singleton"}` first when a
     read fails and copy the spelling it lists.

5. **Test automation**:
   - `azahar_wait_for: {target: "player.health", op: "gt", value: 50}` — poll condition
   - `azahar_save_state: {slot: 1}` — save emulator state
   - `azahar_load_state: {slot: 1}` — load state

6. **Scripted sequences** (YAML):
   ```
   azahar_sequence: {file: "port/smoke.yaml"}
   ```

## Key Points

- **One RPC session per host** — Azahar binds UDP 45987 (unauthenticated, not configurable)
- **`session already exists: "default"` on launch** — a previous run is still live (sessions outlive the tool call, and can survive a compaction or a new turn). `azahar_sessions` lists them; `azahar_stop {keep_files: true}` frees the slot, then relaunch. Do not try to attach to the stale one.
- **Sleep ~6–8 s after `azahar_launch` before the first capture** — a citro2d app needs that long to reach its first presented frame; an immediate screenshot can come back black or hold the previous run's frame and read as a rendering regression.
- **Relative paths only** — paths resolve from `/work` inside container (for `azahar_launch: {app: "..."}` and `azahar_screenshot: {output: "..."}`). Passing an absolute host path (`/home/...`) causes `lstat /home/...: no such file or directory` because Azahar runs inside the container where only `/work` is mounted.
- **Build with debug info** — use `-g` flag for `azahar_read_symbol` to work
- **Session persists** — app keeps running until `azahar_stop`; end a run with `azahar_stop: {keep_files: true}` to free UDP 45987 for the next launch while keeping the session's logs and screenshots.
- **Exit buttons** — use `azahar_hold` instead of `azahar_press` when a button exits the app, because `azahar_press` sends a delayed release packet (`for_ms=100`) after the app has already closed the RPC server (`connection refused`).
- **Compare against the previous gate screenshot, not your memory of it.** Gate PNGs accumulate in the projects dir (`<task>/shot_*.png`); load the new capture and the prior gate image with vision and state the difference. "Something renders" passes a regression that still renders — same menu, different selection, stale text.
- **Read console numbers from a scaled bottom capture.** `azahar_screenshot: {screen: "both"}` at default scale renders the bottom console too small and vision misreads digits (e.g. 71 → 14, hex fields swapped). Capture `{screen: "bottom", scale: 2}` when the assertion is a value on screen, and re-capture rather than re-interpreting a suspect read.
- **Re-stage and re-run the gate after the final clean build.** A gate passed on an incremental artifact is not a gate on the shipped one: after `make clean && make`, copy the fresh `.3dsx` + `.elf` in and launch again. Same after a rename/refactor — symbol spellings change with the class names, so re-read the invariant instead of reusing an earlier read.
- **App console/`printf` output goes to the screen, not the log** — text printed via `consoleInit()`/`printf` renders on the 3DS display and will NOT appear in `azahar_logs`. To verify printed values (counts, sizes, magics, decoded strings), capture `azahar_screenshot` and read it with vision; `azahar_logs` is for the emulator's own messages (SVCs, crashes, startup).
- **Normal `.3dsx` log warnings** — `SelfNCCH ... this might be a 3dsx file` and `Failed to find title id for ROM (Error 0)` are expected on every `.3dsx` launch, not a launch failure; verify state with `azahar_status` / `azahar_screenshot`.
- **Early-exit RPC timeout** — if `azahar_launch` times out (`RPC did not answer within 1m0s`), check whether the app exited or crashed *before* entering `aptMainLoop()`. Keep init-failure paths inside `aptMainLoop()` (displaying the error until `START`) so the process stays alive for screenshots and clean exit.

## Example: Smoke Test

```yaml
# port/smoke.yaml
name: smoke
elf: port/port.elf
steps:
  - press: A
  - wait_for: {target: player.frame, op: ge, value: 60}
  - screenshot: {screen: both, output: smoke.png}
```

## Restart Container

```bash
sudo docker restart azahar-mcp
```

Or from Hermes: `docker compose down && docker compose up -d`