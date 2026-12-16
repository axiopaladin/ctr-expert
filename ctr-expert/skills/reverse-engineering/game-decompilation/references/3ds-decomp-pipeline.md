# 3DS-Decomp-Pipeline Reference

The 3DS-Decomp-Pipeline is a tool for compiling decompiled CRO modules back into binary-identical CRO files. It handles splitting, compilation, linking, and CRO recreation automatically.

## Repository

https://github.com/AlgebraManiacABC/3DS-Decomp-Pipeline

## Directory Structure

```
working_dir/
├── orig/           # Original CRO files (copy from romfs_dump)
├── src/            # Decompiled source files
│   └── ModuleName.cro/
├── symbols/        # Symbol CSV files (Ghidra format)
├── tools/          # Symlinks to compiler tools (gcc, ld, objcopy)
├── build/          # (generated) Compiled object files
├── split/          # (generated) Split objects from original CRO
└── out/            # (generated) Final CRO files
```

## Setup Steps

### 1. Create working directory

```bash
mkdir -p pipeline_test/{orig,src,symbols,tools,build,split,out}
```

### 2. Copy original CRO files

```bash
cp /path/to/romfs_dump/ModuleName.cro pipeline_test/orig/
```

### 3. Copy decompiled source files

```bash
cp -r /path/to/decomp/cro/ModuleName/src pipeline_test/src/
```

### 4. Set up Python venv

```bash
cd tools/3ds-decomp-pipeline
python3 -m venv .venv
source .venv/bin/activate
pip install pyyaml typing_extensions
```

**Important**: Never install Python packages to the global environment. Always use a venv.

### 5. Set up compiler tools

```bash
cd pipeline_test/tools
ln -s /opt/devkitpro/devkitARM/bin/arm-none-eabi-gcc gcc
ln -s /opt/devkitpro/devkitARM/bin/arm-none-eabi-ld ld
ln -s /opt/devkitpro/devkitARM/bin/arm-none-eabi-objcopy objcopy
```

### 6. Create cc.yaml

```yaml
default:
  cc: gcc
  flags:
    - -mcpu=mpcore      # ARM11 MPCore (3DS CPU)
    - -O2
    - -mthumb           # Thumb mode (3DS uses Thumb-2)
    - -mtp=soft         # Soft thread pointer
    - -ffunction-sections
    - -fdata-sections
    - -std=gnu11
    - -D__3DS__
    - -I../../cro/include    # Adjust relative path to project root
    - -I../../common/include

ModuleName.cro:
  ignored:
    - "*.o"
```

**3DS-specific compiler flags:**
- `-mcpu=mpcore`: ARM11 MPCore (3DS CPU)
- `-mthumb`: 3DS uses Thumb-2 instruction set
- `-mtp=soft`: Soft thread pointer (no hardware TPU on 3DS)
- **Do NOT use `-mfloat-abi=hard`**: 3DS ARM11 doesn't support VFP
- **Do NOT use `-fno-rtti` or `-fno-exceptions` for C files**: These are C++-specific flags

### 7. Create symbol CSV

Convert Ghidra manifest to pipeline format:

```python
import csv

# Read Ghidra manifest
with open('manifest/functions.csv') as f:
    reader = csv.DictReader(f)
    symbols = []
    for row in reader:
        location = int(row['entry'], 16)
        size = int(row['size_bytes'], 16) if row['size_bytes'] else 0
        symbols.append({
            'Name': row['name'],
            'Location': f'{location:08X}',
            'Mode': '$t',  # Thumb mode
            'Size': f'{size:04X}',
            'Segment': '0'  # .text section
        })

# Write symbol CSV
with open('symbols/ModuleName.cro.csv', 'w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=['Name', 'Location', 'Mode', 'Size', 'Segment'])
    writer.writeheader()
    writer.writerows(symbols)
```

## Running the Pipeline

```bash
cd pipeline_test
.venv/bin/python3 ../tools/3ds-decomp-pipeline/main.py . --recreate-binaries
```

**Key flags:**
- `--recreate-binaries`: Required to produce the final CRO file
- `--verbose-compilation`: Show compiler commands
- `--skip-split`: Skip splitting (if already done)
- `--skip-compile`: Skip compilation (use existing objects)

## Verifying Bit-for-Bit Match

```python
import hashlib
from pathlib import Path

final_hash = hashlib.sha256(Path('out/ModuleName.cro').read_bytes()).hexdigest()
original_hash = hashlib.sha256(Path('orig/ModuleName.cro').read_bytes()).hexdigest()

print(f"Final CRO SHA256: {final_hash}")
print(f"Original CRO SHA256: {original_hash}")
print(f"Match: {final_hash == original_hash}")
```

## Common Issues

### Include Path Resolution

The `-I` paths in cc.yaml are relative to the **working directory**, not the source file. Calculate the correct relative path from working dir to include directory:

```python
from pathlib import Path

working_dir = Path('pipeline_test')
include_path = (working_dir / '../../cro/include').resolve()
print(f"Resolved include path: {include_path}")
print(f"Exists: {include_path.exists()}")
```

### Compiler Flags for 3DS

3DS uses ARM11 MPCore (MP11) which doesn't support VFP (Vector Floating Point). Use:
- `-mcpu=mpcore`
- `-mthumb`
- `-mtp=soft`

**Do NOT use:**
- `-mfloat-abi=hard` (causes "Thumb-1 'hard-float' VFP ABI" error)
- `-fno-rtti` or `-fno-exceptions` for C files (these are C++-specific)

### Symbol CSV Format

The pipeline expects symbol CSV with columns:
- `Name`: Function name
- `Location`: Hex address in original binary (e.g., `00100000`)
- `Mode`: ARM/Thumb mapping symbol (`$t` for Thumb, default for ARM)
- `Size`: Hex size of the symbol (e.g., `0030` for 48 bytes)
- `Segment`: Segment index (usually `0` for .text section)

## Example: DllContestPortrait

```bash
# Setup
mkdir -p pipeline_test/{orig,src,symbols,tools,build,split,out}
cp romfs_dump/DllContestPortrait.cro pipeline_test/orig/
cp -r cro/DllContestPortrait/src pipeline_test/src/

# Set up venv
cd tools/3ds-decomp-pipeline
python3 -m venv .venv
source .venv/bin/activate
pip install pyyaml typing_extensions

# Set up tools
cd ../../build/pipeline_test/tools
ln -s /opt/devkitpro/devkitARM/bin/arm-none-eabi-gcc gcc
ln -s /opt/devkitpro/devkitARM/bin/arm-none-eabi-ld ld
ln -s /opt/devkitpro/devkitARM/bin/arm-none-eabi-objcopy objcopy

# Create symbol CSV from Ghidra manifest
# (see Python script above)

# Run pipeline
cd ../..
.venv/bin/python3 tools/3ds-decomp-pipeline/main.py build/pipeline_test . --recreate-binaries

# Verify
python3 -c "
import hashlib
from pathlib import Path
final = hashlib.sha256(Path('build/pipeline_test/out/DllContestPortrait.cro').read_bytes()).hexdigest()
original = hashlib.sha256(Path('romfs_dump/DllContestPortrait.cro').read_bytes()).hexdigest()
print(f'Match: {final == original}')
"
```

Result: **Bit-for-bit identical CRO file** (SHA256 match)

## Integration Patterns: Extracting Useful Parts

When an external tool requires a rigid directory structure that conflicts with your existing project layout, **extract the useful parts** rather than restructuring your entire project to fit the tool.

### Pattern: Streamlined Internal Tool

Create a lightweight internal tool that:
1. **Works with your existing project structure** (e.g., `cro/DllXXX/src/`, `romfs_dump/`)
2. **Extracts only the useful functionality** from the external tool
3. **Integrates with your existing build system** (Makefiles, CI)

**Example**: For CRO building, extract the CRO format handling code (`cro_format.py`) and create a simple build script that:
- Compiles C sources from your existing directory layout
- Links using your existing linker script
- Rebuilds the CRO container with updated `.text` section

### When to Use Each Approach

| Approach | Use When |
|----------|----------|
| **Full external tool** | Need byte-for-bit matching, objdiff, or full round-trip validation |
| **Extracted parts** | Need quick builds, validation against originals, or integration with existing build system |

### Key Considerations

- **Don't restructure your project to fit the tool** — extract the tool's useful parts to fit your project
- **Keep the external tool as a reference** for byte-for-bit matching workflows
- **Document the trade-offs** — extracted tools may not produce byte-identical output
- **Make it pluggable** — allow both approaches to coexist (e.g., `make cro` vs `make cro-tool`)
