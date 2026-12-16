# Toolchain gate calibration (probe-based compiler/build identification)

Recipe for when the compiler family is known but the exact build that reproduces the original bytes is not (or several public builds are candidates). Platform-general; 3DS/armcc specifics live in `nintendo-3ds.md`.

## Probe set

- Pick 3–5 nontrivial functions (20–200 bytes) spanning loops, switches, floating point, bitfields, 64-bit arithmetic, and indirect calls. Tiny return stubs cannot distinguish compiler builds.
- Per probe: hand-write C, compile with each candidate build, byte-diff the resulting object against the original function's bytes.
- Expect link-address artifacts: jump tables and branch offsets in a relocatable object hold section-relative values that only resolve at final link. Mask those byte windows or drop such probes — they can never match in object form.

## Harness rules (each one cost a debugging round-trip)

- Pass compiler flags as positional args to the runner script, never as environment variables: `sudo` applies env_reset and silently strips `VAR=...` prefixes. Symptom: different `-O` levels producing byte-identical output.
- Delete stale `.o` files before each compile — a leftover object from a previous run poisons the diff as a false "match".
- Verify compiler identity with the compiler's own version flag (e.g. `armcc --vsn`), not archive directory names or image tags. Different builds producing byte-identical probe output means codegen-backend stability across those builds, not a plumbing bug.
- Tee full output to a file so mismatches can be diagnosed from the compiled disassembly, not just counts.

## Diagnosing mismatches

- Disassemble the compiled output against the target's instruction listing BEFORE rewriting probe source: identify the exact transformation the compiler performs (zero-trip loop guards, scalarized vector loads, FMA contraction, regalloc). Rewriting source on a hunch burns round-trips and can make mismatch counts worse.
- If output is byte-identical across different builds and flag levels, the build lever is exhausted for that codegen family. Remaining explanations: a build outside the archive, untried flags/presets, or a source form the compiler lowers differently. State which one is being tested next.
- When build+flag sweeps are exhausted and no available compiler reproduces the target bytes, stop grinding on C source shape — pivot to the hand-written-assembly match loop (`asm-reproduction.md`); the original bytes are reproducible without the original compiler.

## Build sweeps

- Check for an existing sweep tool first (e.g. dqmj3's `compiler_sweep.py` for 3DS — see `nintendo-3ds.md`) before hand-rolling one.
- When candidate builds share one pinned archive, docker layer caching makes an N-build sweep cheap: one download + N fast unpacks. Batch it into a single script that prints one matrix row per build (build × probe mismatch counts), flags exact matches, and keeps per-build logs.
- Include known baselines (already-tested builds) in the sweep — their rows double as a harness sanity check.
- Rank candidates by value: different major versions first; builds within a family already shown stable last.
