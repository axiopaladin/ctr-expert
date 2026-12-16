# CRO Format and Building Reference

## Overview

CRO (Code Relocatable Object) is a 3DS relocatable dynamic module format loaded by the RO service. It is **NOT** a simple container for raw executable binary — it's a complex format with symbol tables, relocations, and verification hashes.

## CRO Header Structure (0x138 bytes)

```
Offset 0x00-0x7F: Hash table (4 × 0x20-byte SHA-256 hashes)
Offset 0x80:      Magic "CRO0"
Offset 0x84:      Name offset
Offset 0x88:      Next loaded CRO pointer (set by RO service)
Offset 0x8C:      Previous loaded CRO pointer (set by RO service)
Offset 0x90:      File size
Offset 0x94:      BSS size
Offset 0x98:      Unknown
Offset 0x9C:      Unknown
Offset 0xA0-0xAC: Core function segment offsets
                  - nnroControlObject_ (index 0)
                  - OnLoad (index 1)
                  - OnExit (index 2)
                  - OnUnresolved (index 3)
Offset 0xB0-0x137: 17 section entries (offset, size/count)
```

### Section Indices

| Index | Section | Size Formula |
|-------|---------|--------------|
| 0 | Code | size |
| 1 | Data | size |
| 2 | Module Name | size |
| 3 | Segment Table | num*12 |
| 4 | Named Export Table | num*8 |
| 5 | Indexed Export Table | num*4 |
| 6 | Export Strings | size |
| 7 | Export Tree | num*8 |
| 8 | Import Module Table | num*20 |
| 9 | Import Patches | num*12 |
| 10 | Named Import Table | num*8 |
| 11 | Indexed Import Table | num*8 |
| 12 | Anonymous Import Table | num*8 |
| 13 | Import Strings | size |
| 14 | Unknown | size |
| 15 | Relocation Patches | num*12 |
| 16 | Unknown | size |

## Key Components

### Symbol Tables
- **Named Export Table**: name offset → segment offset
- **Indexed Export Table**: segment offset only
- **Named Import Table**: name offset → patch list offset
- **Indexed Import Table**: export symbol index → patch list offset
- **Anonymous Import Table**: segment offset → patch list offset

### Relocation/Patch Entries
- **PatchType_Ignore** (0): No action
- **PatchType_WriteU32Absolute** (2): base + addend
- **PatchType_WriteU32Relative** (3): base + addend - input_ptr
- **PatchType_ThumbBranch** (10): Thumb branch
- **PatchType_ARM32Branch** (28): ARM32 branch
- **PatchType_ModifyARM32BranchOffset** (29): Modify existing branch
- **PatchType_WriteU32Absolute_2** (38): Duplicate of WriteU32Absolute
- **PatchType_WriteU32Relative_2** (42): (((signed int)base*2)/2+addend-in_ptr)

### Segment Types
- **SegmentId_Text** (0): Executable code
- **SegmentId_RoData** (1): Read-only data
- **SegmentId_Data** (2): Read/write data
- **SegmentId_Bss** (4): Zero-initialized data

## Building CRO Files

### The Problem

Standard toolchains (arm-none-eabi-gcc, arm-none-eabi-ld) produce **ELF executables**, not CRO files. CRO is a specialized format that requires:

1. Symbol table construction
2. Relocation table construction
3. Export/import table construction
4. Hash table construction
5. Segment table construction

### Option 1: Extend ctrtool with CRO Support

ctrtool has complete CRO format structures in `cro.h` but lacks CRO processing implementation.

**What's needed:**
- `CroProcess` class (similar to `ExeFsProcess`, `RomFsProcess`)
- CRO file type detection
- CRO reading/parsing
- CRO writing/creation
- ELF-to-CRO conversion

**Pros**: Complete toolchain, integrates with existing tools
**Cons**: Significant work, requires CRO format expertise

### Option 2: Use Specialized 3DS Tools

- **3DSLinker** - 3DS-specific linker
- **devkitPro tools** - 3DS development tools
- **Custom tools** - Tools specifically for 3DS homebrew

### Known CRO Tools and Their Limitations

#### crotools (shinyquagsire23/crotools)
- **Purpose**: Set of tools for converting between 3DS CTR Relocatable Objects (CROs) and ELFs
- **Language**: C++
- **Status**: Last updated 2022, 14 stars, 3 forks
- **Limitations**:
  - `elf2cro` tool crashes with segmentation fault when trying to convert certain ELF files to CRO format
  - Appears to have segment indexing issues that cause crashes
  - May not be compatible with all ELF formats produced by standard toolchains
- **Use case**: Reverse engineering and patching existing CRO files (cro2elf works reliably)

#### 3DS-Decomp-Pipeline (AlgebraManiacABC/3DS-Decomp-Pipeline)
- **Purpose**: Python-based build pipeline for decompiling Nintendo 3DS titles
- **Language**: Python
- **Status**: Last updated 2026, actively maintained
- **Features**:
  - Binary splitting based on Ghidra symbol lists
  - Compilation of decompiled source files
  - Object comparison with relocation masking
  - Linking via `ld` or compatible linker
  - **CRO reconstruction**: Reconstructs full CRO container including SHA-256 hashes
  - Verification via SHA-256 hash check
- **Use case**: Full 3DS decompilation pipeline including CRO building
- **Link**: https://github.com/AlgebraManiacABC/3DS-Decomp-Pipeline

#### ctr-elf2 (NWPlayer123/ctr-elf2)
- **Purpose**: Rewrite of ctr-elf to convert 3DS code.bin to .elf
- **Language**: Python
- **Status**: Last updated 2021
- **Features**: Convert 3DS code.bin to .elf for reverse engineering
- **Use case**: Extracting code.bin to ELF for analysis
- **Link**: https://github.com/NWPlayer123/ctr-elf2

### Option 3: Hand-Roll a CRO Packager

Create a custom tool using CRO format structures:

1. Parse ELF output from `arm-none-eabi-ld`
2. Extract code, data, and symbol information
3. Build CRO header and tables
4. Add relocations and symbol tables
5. Generate hash tables

**Pros**: Full control, tailored to project needs
**Cons**: Most work, requires deep CRO format understanding

### Option 4: Focus on Decompilation Goals

For decompilation projects, building exact CRO binaries may not be necessary:

- **Decompilation goal**: Readable, functionally equivalent code
- **Recompilation goal**: Byte-equivalent binary (requires original compiler)
- **Documentation goal**: Understanding how modules work

The key insight is that **CRO building is a separate task class** from decompilation.

## Common Pitfalls

### 1. Linker Flag Confusion

**Problem:** Using GCC flags with linker directly.

```bash
# WRONG: These are GCC flags, not linker flags
arm-none-eabi-ld -nostartfiles -nodefaultlibs -nostdlib

# CORRECT: Use -- prefix for linker flags
arm-none-eabi-ld --nostartfiles --nodefaultlibs --nostdlib
```

### 2. CRO vs ELF Confusion

**Problem:** Assuming CRO files are just ELF executables with a different extension.

**Fix:** CRO is a completely different format with its own structure. Use `file` command or check the magic bytes.

### 3. Missing Symbol Tables

**Problem:** Building CRO without proper export/import tables.

**Fix:** CRO requires symbol tables for module linking. The RO service resolves imports at load time.

### 4. Linker Script Limitations

**Problem:** Adding `.dynsym` and `.dynstr` sections to a linker script does NOT automatically create dynamic symbol tables.

**Fix:** Dynamic symbol sections are created by the compiler/linker based on symbols that are exported. The linker script alone cannot force their creation. Use `-shared` or proper linker flags to generate dynamic sections, or use specialized tools like `elf2cro` that can extract symbol information from ELF files.

### 5. CRO Class Design: Preserve Raw Data Separately

**Problem:** When implementing a CRO parser/writer class, storing the parsed data sections in the same attribute as the raw file content causes section offsets to become invalid when rebuilding. This results in corrupted output files with zeroed-out segment tables.

**Fix:** Always store the original raw file content in a separate attribute (e.g., `raw_data`) before parsing. The `data` attribute should only contain the data section bytes, while `raw_data` preserves the entire file content for reconstruction.

```python
class CRO:
    def __init__(self, data: bytes):
        self.raw_data = data  # Preserve entire file content
        self.data = data      # Will be overwritten by _parse() with just the data section
        self._parse()
```

When rebuilding, use `raw_data` for all section offsets:

```python
def rebuild_with_text(self, new_text: bytes) -> bytes:
    # ... write header ...
    
    # Write segment table (use raw_data, not data)
    seg_table_bytes = self.segment_table_info.size * 12
    writer.write_bytes(self.raw_data[self.segment_table_info.off:self.segment_table_info.off + seg_table_bytes])
```

This pattern applies to any binary format parser that needs to reconstruct output from parsed input.

## Resources

- **CRO0 format spec**: available locally — `skill_view("nintendo-3ds-internals", "references/09-formats-exec-ui.md")` § CRO0 (full field-by-field structure, from 3dbrew.org/wiki/CRO0; no web fetch needed)
- **reverseengineering.wiki** - CRO format details
- **ctrtool source** - CRO format structures in `cro.h`
- **Project_CTR** - ctrtool repository with CRO structures

## Related Skills

- `game-decompilation` - Decompilation and recompilation strategy
- `devkitpro-3ds` - 3DS homebrew building with devkitPro
