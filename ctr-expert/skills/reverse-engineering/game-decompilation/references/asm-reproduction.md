# Hand-written assembly loop: parity gates and scaffolding (not a project outcome)

Transcribing disassembly to `.S` and reassembling reproduces original bytes without the original compiler. In well-regarded projects this technique appears only as (a) the **parity gate** that proves a split/reassembly pipeline is lossless, (b) **scaffolding** — keeping an interim build byte-reproducible while C matching proceeds (community rule: retail-assembly fallbacks never count as recovered C), and (c) reproducing functions that were **hand-written assembly in the original source**. It is never the deliverable: the output is a mechanical transcription of code the shipped binary already contains, with no readable structure or meanings. Validated byte-exact on a 3DS ARM11 (armcc-built) module: a 60-byte function and a 200-byte function plus 12-byte literal pool, zero mismatches, public tools only (GNU objdump + devkitARM `as`).

## Why it works

- The disassembly *is* the source: disassemble the range, transcribe instruction-for-instruction, assemble, byte-diff. Mechanical — no compiler matching, no docker image.
- Public assemblers encode standard ARM/VFP instructions identically to armcc — verified by byte match. Do not hunt for an armcc-matching assembler for these instruction classes.
- Division of labor: assembly is the faithful reproduction medium; the Ghidra C decomp is the orientation/understanding map. Keep both; never try to make the C compile.
- **Scope note: this loop is byte-preservation, not semantic lift.** The `.S` output is a mechanical transcription of machine code the shipped binary already contains — it proves parity and preserves the artifact, but contributes no readable structure, types, or meanings. When the project's goal is the high-level reconstruction itself (ports, modding, documentation), say so plainly and keep the C decomp as the real semantic artifact; do not present a matched asm tree as if it were one.

## The loop

1. Disassemble the target range (`objdump -d --start-address/--stop-address` on the extracted ELF).
2. Transcribe to `.S`:
   - Preamble matching the fingerprint: `.syntax unified`, `.arm`, `.fpu vfpv2`.
   - One section per function — `.section .text.<name>, "ax", %progbits` with `.global`/`.type %function`/`.size` — keeps the diff harness's section extraction clean.
   - Transcribe literally: PC-relative offsets (`vldr s7, [pc, #172]`) and branch targets (as labels) exactly as disassembled. VFP instructions do not clobber ARM condition flags, so a conditional branch may depend on a `cmp` many instructions above — preserve that distance, do not restructure.
3. Literal pools: read the constant words raw from the original binary at the annotated addresses; emit them as `.word 0x...` inline immediately after the last instruction, preceded by `.align 2`. Never re-derive float values — raw words cannot drift. The pool must sit at the same relative distance the offsets assume (directly after the body, no gap).
4. Assemble: `arm-none-eabi-as -EL <name>.S -o <name>.o`.
5. Verify: parse the `.o` section headers, extract the section bytes, byte-compare against the original range. Compare body and pool as separate windows — a tail beyond the function's nominal size is the pool, expected, not a mismatch.

## Pitfalls

- When generating `.S` from a Python template, substitute constants via `.replace("__C0__", ...)` placeholders, not `%` formatting: `%progbits` collides with the format operator (`%p` is an invalid conversion) and the whole template fails to render.
- Reuse the project's existing probe/diff harness (per-function byte-compare script) before hand-rolling a verifier; validate it on a small known-good function first.
