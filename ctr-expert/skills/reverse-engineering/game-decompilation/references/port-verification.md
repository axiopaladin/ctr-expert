# Verifying a hand-ported routine against the binary

Use when a rebuild contains a function transcribed from decompiled C (a comment claiming "port of FUN_xxxx"), when auditing whether such code is trustworthy, or when proving a codec/parser correct without a matching build.

## Provenance audit — before trusting or keeping a port

1. **Every port needs its address in the comment.** Grep the decompiled export for the named `FUN_`; the address must exist in `.ghidra/exefs/src/<segment>.c` (segment file name = the address's 64 KB page, e.g. `00130000.c`). No address, no citation, no port.
2. **Compare the body token by token, not by vibe.** Header field offsets (bytes 1..3 vs 0..2), bit widths, which byte supplies which nibble, loop termination (count down the output? stop at end-of-input?). A wrong transcript compiles, looks plausible, and hides three independent bugs in forty lines — exactly how the offset source byte, the extended-length bits, and the header start all went wrong at once.
3. **Delete fabricated code.** A function with no address, no caller, and a comment like "for reference/testing", or one whose format the original never uses, is invented. Leaving it beside real ports invites the next session to trust it. Deleting is the fix; do not annotate it as dubious and keep it.
4. **Do not invent signatures or contracts.** The decompiler drops arguments ("params=0" on a function that writes through `param_1`), and the original often splits responsibilities: one function reads the output size from the stream header, another decompresses `(src, dst)` with no lengths, and the *caller* checks the output fits. The port takes the same arguments and returns the same values as the decompiled body; a length or capacity parameter the original lacks is a new API and a behaviour change — see Behaviour parity below.

## The citation may name the wrong function — or a different format

A header comment citing `FUN_x` as "the parse method" is itself a claim, and it can be wrong: one such citation turned out to be a locked 4-byte stream read, the real ctor/open/load were three other functions, and the class indexed a *different* container than the file format the rebuild parsed (entry count at `buffer+0xb4`, 0xc-byte entries, versus a 28-byte header with 16-byte BTAF entries).

- Read the cited body before extending the comment, and resolve the class vtable (recipe in `class-evidence-in-ghidra.md`) to see which functions the object actually dispatches to.
- Check the *data layout*, not just the name: if the accessor reads its count from a header offset your format does not have, you are looking at another container that happens to share the class name.
- **Negative evidence is evidence.** Grep every decompiled module for the format's distinctive magic (`CRAG` = 0x47415243, `OTAF` = 0x4641544f, `BTAF` = 0x46415442). Zero hits across exefs and all CRO modules means that format's parser is not in the export — report "no located counterpart" rather than labelling the rebuild's parser a port.
- When no counterpart exists, keep the reconstruction's checks but mark them as such (class doc + one comment at the parse site) and align only what *is* evidenced (e.g. the original's entry fetch fatal-aborts on an out-of-range index instead of returning null). Deleting uncited guards is not "matching the binary" — it is a second guess.

## Behaviour parity — do not harden a port

The deliverable is the original's behaviour, defects included. Treat every divergence you are tempted to make as a spec violation:

- **Same variant as the matching call site.** When the binary carries two implementations of one algorithm, rebuild the one its own caller uses, and write no error branch the caller does not have (the GARC extract path goes through the unchecked `FUN_001320d0`, so `ArcFile::extract` calls the unchecked port).
- **Same arity and return convention.** `FUN_0015f800(src, src_len, dst)` returns 0 or 0xffffffff / 0xfffffffe / 0xfffffffc / 0xfffffffd and takes no output capacity. A port that returns byte counts or accepts `dst_size` is a different function.
- **Same quirks.** Keep the unclamped `uVar3 -= uVar4` (a corrupt reference overruns the buffer), the flag byte read *before* the counter decrement (one byte past the end on truncation), the literal byte written before the truncation return, and the >0x20-trailing-bytes error code. A clamp, null guard, bounds check or tidier error code is an improvement — delete it.
- **Same two symbols.** If the original has two entry points, ship two: one shared `always_inline` template body selected by `if constexpr`, then confirm the split in the object (devkitARM's bin directory is not on `PATH`):

  ```
  $DEVKITARM/bin/arm-none-eabi-nm -S --defined-only build/gfl/fs.o | grep -i lz_
  00000584 000001d0 T safe_lz_decompress(...)
  00000754 00000118 T unsafe_lz_decompress(...)
  ```

  If a `lz_decompress<...>` local symbol survives, the core was not inlined into both entry points — mark it `always_inline` and re-check.

## Differential test on real assets

Cheapest strong evidence: run the port and a known-good implementation over every real blob you can extract from the repo's own data, and diff bytes. The running game already exercises the known-good path, so agreement between two independently written decoders on real data beats any amount of eyeballing.

1. **Extract the blobs** with a throwaway Python parser in scratch, not a repo tool (repo rule: no new `tools/` without a ticket). GARC/CRAG layout used by these archives: magic `CRAG`, section start at `+0x04`, data base at `+0x10`; walk `OTAF` (size at section `+4`) to `BTAF` (count at `+8`, 16-byte entries `[bitmask, start, end, size]` from `+12`); blob = `data[base+start : base+start+size]`. Keep every entry whose first byte is a compression magic.
2. **Lift the functions into a host TU.** The source `.cpp` includes `<3ds.h>` and cannot be host-compiled, so slice the function text out of it and paste it into a scratch program with the platform typedefs (`typedef uint8_t u8; typedef uint32_t u32;`):

   ```python
   src = read("src/gfl/fs.cpp")
   a = src.index("u32 gfl_lz_decomp_size(")
   b = src.index("/* Extract subfile from GARC archive")
   ```

3. **Compare on every blob**: declared size, return value, and full bytewise equality (`got == ref`), printing the first differing offset on mismatch. Compile the harness with host `g++ -std=c++23 -Wall -Wextra -Werror` so the port also passes strict warnings.
4. **Cross-check one payload against an independent fact** (a container magic, a decoded string) so two decoders cannot agree on the same wrong answer.
5. Report counts (`34/34 identical, sizes equal`), not adjectives.

## Worked example — the gfl LZ pair (exefs 0x00132230 / 0x001320d0 / 0x0015f800)

- `FUN_00132230` reads the decompressed size: 24-bit LE from bytes 1..3, else 32-bit from bytes 4..7 → `lz_decomp_size(const u8 *src)` — no length parameter and no short-buffer guard, because the original takes neither.
- `FUN_001320d0` (348 B) is the unchecked walker: `(src, dst)` only, size from the header, reference length clamped to the bytes left, no return value. Its caller `FUN_00124438` (chain-named `nn::fs::FileInputStream`) does the space check. Port: `void unsafe_lz_decompress(const u8 *src, u8 *dst)` — the one `ArcFile::extract` calls.
- `FUN_0015f800` (552 B) is the hardened variant: type byte 0x10/0x11, byte-counted input, returns 0 / 0xffffffff / 0xfffffffe / 0xfffffffc / 0xfffffffd, no output capacity, no length clamp. Port: `int safe_lz_decompress(const u8 *src, u32 src_len, u8 *dst)`.
- LZ10/LZ11 token: one flag byte covers 8 items, MSB first. Token `T`'s high nibble selects the length form: `(T>>4)+3` (mode 0, low nibble of header byte 0 == 0), `0x11 + ((T&0xf)<<4 | T+1>>4)`, `0x111 + ((T&0xf)<<12 | T+1<<4 | T+2>>4)`, or `(T>>4)+1`. Offset = `((last length byte & 0xf) << 8 | offset byte) + 1` — the high bits come from the **last length byte** (T, T+1 or T+2 depending on the form), never from the token alone.
- Real coverage: every entry of two compressed archives (34 blobs, 510 B–33 KB compressed, up to 646 KB out) exercises all three length forms and long offsets.
- Error paths need crafted inputs, not just real data: bad type byte → -1, short/truncated stream → -2, back-reference before the output start → -4, and a valid stream with 40 padding bytes → -3. Assert the exact code the decompiled body returns.

The harness lives in scratch, never the repo: a `<3ds.h>`-dependent TU cannot join `make test`, and repo rules forbid new `tools/` files without a ticket. Say that in the report instead of silently adding one.
