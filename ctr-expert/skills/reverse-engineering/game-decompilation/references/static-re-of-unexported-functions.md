# Recovering a format from methods Ghidra did not export

Use when the class you need is in the decompiled exports but its accessor/parser methods are missing from `functions.csv`, or `objdump` on the ELF prints `.word` instead of instructions.

Absence of the format's magic constants from every decompiled module is **not** proof the parser is unlocated: many parsers never check a magic, and the methods may sit in an unanalysed address range. Resolve the class through its vtable first.

## 1. Class → vtable → method addresses

- Mangled names live in rodata: grep `<export>/manifest/strings.tsv` for the namespace prefix (e.g. `N3gfl2fs`) to get name + address.
- An object's vtable pointer is the word at its `+0`. In the rodata image, the RTTI pointer sits at `vtable-4` and the mangled-name pointer at `*(typeinfo+4)` — that confirms which class a vtable belongs to.
- Read data symbols from the rodata dump by `off = VA - ro_base` (the image is usually mapped at a fixed base, e.g. `0x57a000`). Dump ~24 words at the vtable and map each slot: code that calls `(*(*obj + 0xNN))(...)` uses the word at `vtable + 0xNN`.
- Slots often point at veneers in a far region (`0x4c7xxx`); disassemble those too — they are the real methods, and they are frequently absent from the function manifest.
- Confirm the load base before trusting any dump: read `entry - base` for a function whose address you already know and match its prologue bytes (e.g. `0x100000` in the 3DS exefs). A wrong base yields plausible-looking garbage, not an error.
- Table head: the first two words are usually the deleting and non-deleting destructors; a `0x0` word followed by a pointer into the rodata/strings region means you have run into the next object's table, not a null method.
- The manifest is partial, so a slot target missing from `functions.csv` and `.ghidra/*/src` is not a missing method — slice it out of `code.bin` and read it. Report "not exported", never "does not exist".

## 2. Disassemble from the code binary, not the ELF

`arm-none-eabi-objdump -d exefs.elf` prints `.word` for ranges without ARM mapping symbols. Slice `code.bin` (which usually loads at a fixed VA, e.g. `0x100000`) and force ARM:

```bash
cd <contents>/exefs
dd if=code.bin bs=1 skip=$((0x4C70C0-0x100000)) count=$((0x340)) of=/tmp/slice.bin status=none
$DEVKITARM/bin/arm-none-eabi-objdump -D -b binary -m arm --adjust-vma=0x4C70C0 /tmp/slice.bin
```

Function boundaries are not marked: read `push`/`pop {...,pc}` / `bx lr` to find each method's extent, and take the slot address as the entry.

## 3. Read the arithmetic, never the decompiler's rendering

- Ghidra renders some loads misleadingly: raw `e1d000b8` is `ldrh r0,[r0,#8]` and `e1d112b4` is `ldrh r1,[r1,#0x24]` — the `b8`/`b4` byte is encoding, not the immediate. Quoting the hex as an offset invents a bogus field and can send you chasing a header layout that does not exist.
- Track which register is the file base and which is a section base. An off-by-4 base converts "entry stride 16 from `+0xc`" into "from `+0x10`" and makes a correct layout look wrong.
- Watch for overlapping-record models: a generic accessor may treat the 12 bytes before an entry's bitmask as a "header" that is really the previous entry's record. When the field values line up with the asset's bytes, the effective per-file layout is what matters, not the accessor's abstract shape.

## 4. Byte-validate against a real asset before rewriting code

Predict the header numbers from the disassembly, then hexdump the actual file and check each one:

```bash
xxd -s 0x0 -l 0xe0 romfs/a/0/0/0
```

Every predicted number must appear: section offsets, section sizes (they usually equal `header + stride*count`), the u16/u32 count at the offset the getter loads, and the data offset. A count that matches the real file at the predicted offset is the strongest single confirmation.

If the decoded model contradicts a parser that already produces correct data, **the decode is wrong** — suspect pointer bases, signed/unsigned, and index conventions before touching working code.

## 5. Record the result as a spec, not a story

Write the recovered layout into the class doc with the accessor addresses per field:

```
+0x04 header size -> OTAF section          (set-buffer 0x36e9d8)
OTAF +0x04 size, +0x08 u16 count, +0x0c per-file offsets   (count getter 0x4c71c8)
BTAF = OTAF + size; 16-byte records {start,end,size,bitmask} (0x4c7104 / 0x4c7260 / 0x4c71e0)
+0x10 data offset                           (inside 0x4c71e0)
```

Then state which validations the original performs — often none (no magic check, no range check) — and make the rebuild match that, including the crash-on-corrupt-input behaviour.
