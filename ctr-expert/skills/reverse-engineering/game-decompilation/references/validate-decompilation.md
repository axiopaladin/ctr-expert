# Validating Decompilation Accuracy

## The Problem: Pipeline Validation is Misleading

The 3DS-Decomp-Pipeline's `--recreate-binaries` mode validates by:
1. Loading the **original CRO** as a template
2. Replacing only the `.text` section with your compiled output
3. Rebuilding the CRO container with the original's headers, symbol tables, and hash tables
4. Comparing the final hash against the original

This means a "match" only validates that your **compiled text section** matches the original's text section. It does **not** validate:
- Whether your decompiled source is complete
- Whether other sections (data, rodata, bss) match
- Whether the symbol tables and export/import tables are correct

## Section-by-Section Validation Tool

Create a tool that compares your built CRO against the original section-by-section:

```python
#!/usr/bin/env python3
"""Validate decompilation accuracy by comparing built CRO against original."""
import sys
from pathlib import Path
from tools.cro_build.cro_format import parse_cro, read_text_section

def validate_decompilation(original_cro: Path, built_cro: Path):
    """Compare original and built CROs section-by-section."""
    
    orig = parse_cro(original_cro)
    built = parse_cro(built_cro)
    
    # Compare .text section
    orig_text = read_text_section(original_cro)
    built_text = read_text_section(built_cro)
    
    if len(orig_text) != len(built_text):
        print(f"[TEXT] Size mismatch: original={len(orig_text)} built={len(built_text)}")
        return False
    
    if orig_text == built_text:
        print("[TEXT] ✓ Exact match")
    else:
        print("[TEXT] ✗ DIFFERS")
        # Find first difference
        for i in range(min(len(orig_text), len(built_text))):
            if orig_text[i] != built_text[i]:
                print(f"       First diff at offset 0x{i:X}: {orig_text[i]:02x} vs {built_text[i]:02x}")
                break
    
    # Compare other sections if they exist
    # (data, rodata, bss would need similar handling)
    
    return orig_text == built_text

if __name__ == '__main__':
    if len(sys.argv) != 3:
        print("Usage: validate_decompilation.py <original.cro> <built.cro>")
        sys.exit(1)
    
    validate_decompilation(Path(sys.argv[1]), Path(sys.argv[2]))
```

## What to Validate

### 1. Text Section (.text)
- **Required**: This is the only section the pipeline validates
- **How**: Compile your decompiled source and compare against original
- **Meaning**: If this matches, your compiled code is byte-identical to the original

### 2. Data Section (.data)
- **Optional**: Contains initialized global variables
- **How**: Extract from original CRO, compare against compiled output
- **Meaning**: If this differs, your decompiled source may be missing global variable initializations

### 3. Read-Only Data (.rodata)
- **Optional**: Contains constants, strings, lookup tables
- **How**: Extract from original CRO, compare against compiled output
- **Meaning**: If this differs, your decompiled source may be missing or modifying constants

### 4. BSS Section
- **Optional**: Contains zero-initialized data
- **How**: Verify size matches (BSS is all zeros, so exact byte comparison isn't meaningful)
- **Meaning**: Size mismatch indicates missing or extra global variables

## Interpretation Guide

| Result | Meaning |
|--------|---------|
| Text matches, data/rodata differ | Text section is correct, but source may be missing globals/constants |
| Text differs, data/rodata match | Text section needs work (compilation differences, missing functions) |
| All sections match | Decompilation is likely complete and accurate |
| All sections differ | Decompilation may be significantly incomplete or inaccurate |

## Ghidra Completeness Check

Ghidra may only capture a subset of functions in a binary. To verify completeness:

1. **Compare function count**: Check `functions.csv` against the total number of functions in the original binary
2. **Check for gaps**: Look for uncovered regions in the disassembly
3. **Verify entry points**: Ensure all export symbols are accounted for

```python
# Check for gaps in disassembly coverage
import csv

with open('manifest/functions.csv') as f:
    reader = csv.DictReader(f)
    functions = [(int(row['entry'], 16), int(row['size_bytes'], 16)) for row in reader]
    
    # Sort by address and check for gaps
    functions.sort()
    for i in range(len(functions) - 1):
        end = functions[i][0] + functions[i][1]
        next_start = functions[i+1][0]
        if end < next_start:
            gap_size = next_start - end
            if gap_size > 0:
                print(f"Gap at 0x{end:08X}: {gap_size} bytes uncovered")
```

## Common Issues

### Pipeline "Match" but Source is Incomplete

The pipeline's validation only checks the `.text` section. If your decompiled source is missing functions or globals, the pipeline may still report a match if the compiled `.text` happens to match the original (e.g., if missing functions are in other sections or if the missing code is unreachable).

### ARM Mode vs Thumb Mode

Original 3DS CROs are typically compiled in **ARM mode** (4-byte instructions), not Thumb mode (2-byte instructions). If your decompiled source is compiled in Thumb mode, the `.text` section will differ even if the logic is correct.

Check the original CRO's symbol CSV for the Mode column:
- `$t` = Thumb mode
- (empty) = ARM mode

If the original is ARM mode, ensure your compilation flags include `-marm` or remove `-mthumb`.

### Linker Script Memory Regions

If your linker script has MEMORY regions with gaps, the linker may spread sections across memory, resulting in a much larger binary than the original. A proper CRO linker script should place sections sequentially without gaps.

Example of a problematic linker script:
```ld
MEMORY {
  text (rx) : ORIGIN = 0x00100000, LENGTH = 0x00010000
  data (rw) : ORIGIN = 0x00120000, LENGTH = 0x00010000  /* Gap at 0x00110000 */
}
```

Fix: Use sequential sections without gaps, or use a single memory region.