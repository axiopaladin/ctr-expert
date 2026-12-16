# CRO Data Extraction Reference

## CRO File Structure

### Header Layout

CRO files have a **128-byte header** before the `CRO0` magic:

```
Offset 0x00-0x7F: Header/padding (may be encrypted or random)
Offset 0x80:      CRO0 magic (43524f30)
Offset 0x80+:     Actual CRO data
```

**Important:** The `module.json` file_off values are **relative to the start of CRO data** (after the 128-byte header), NOT from the start of the file. This means offsets in `module.json` can be used directly to read from the original CRO file.

### Segment Structure

CRO files contain multiple segments (code, data, BSS). The `module.json` provides:
- `file_off`: Offset in the CRO data (after 128-byte header)
- `size`: Size of the segment
- `vaddr`: Virtual address when loaded
- `type`: Segment type (0=code, 1=data, 2=BSS)

## Table Data Extraction

### Identifying Data Types

1. **Ghidra decompilation** shows access patterns:
   - `ushort` reads → 2-byte values (uint16_t)
   - `float` operations → 4-byte values (float)
   - Pointer dereferences → 4-byte pointers (uint32_t)

2. **Pattern analysis**:
   - Entry size = sum of field sizes
   - Common pattern: 2+2+4+4+4 = 16 bytes

3. **Value range analysis**:
   - Float values should be in reasonable ranges for the context
   - Animation data: typically -10 to 100
   - Position/scale: typically -1000 to 1000
   - Frame counts: typically 0 to 1000

### Common Table Patterns

#### Contest Portrait Table (16 bytes/entry)

```c
typedef struct {
    uint16_t key1;    // ID or index (2 bytes)
    uint16_t key2;    // Sub-index or variant (2 bytes)
    float val1;       // First float value (4 bytes)
    float val2;       // Second float value (4 bytes)
    float val3;       // Third float value (4 bytes)
} ContestPortraitEntry;
```

Access pattern in Ghidra:
```c
puVar3 = (ushort *)(uVar2 * 0x10);  // Each entry is 16 bytes
uVar1 = *puVar3;                     // Read 2 bytes (ushort)
```

### Extraction Workflow

1. **Locate the table** in `module.json`:
   ```json
   {
     "index": 1,
     "type": 1,
     "file_off": 4096,
     "size": 3680,
     "vaddr": 1052672
   }
   ```

2. **Read the data**:
   ```python
   with open('original.cro', 'rb') as f:
       f.seek(4096)  # file_off from module.json
       data = f.read(3680)  # size from module.json
   ```

3. **Parse entries**:
   ```python
   import struct
   
   entries = []
   for i in range(num_entries):
       offset = i * entry_size
       entry = data[offset:offset+entry_size]
       # Parse based on identified types
       key1 = struct.unpack('<H', entry[0:2])[0]
       key2 = struct.unpack('<H', entry[2:4])[0]
       val1 = struct.unpack('<f', entry[4:8])[0]
       # ... etc
   ```

4. **Verify extraction**:
   - Check total size matches expected (entries × entry_size)
   - Verify no NaN, Inf, or unusual values
   - Cross-reference with Ghidra decompilation

### Verification Checklist

- [ ] Table size matches expected (entries × entry_size)
- [ ] All values are in reasonable ranges
- [ ] No NaN, Inf, or uninitialized values
- [ ] Data types match Ghidra decompilation patterns
- [ ] Key values make sense (IDs, indices, etc.)

## Common Pitfalls

### 1. Offset Confusion

**Problem:** Assuming file_off values are from the start of the file.

**Fix:** The 128-byte header means file_off values in module.json are relative to the CRO data start (after the header). Use file_off values directly.

### 2. Entry Size Miscalculation

**Problem:** Guessing entry size without verification.

**Fix:** Calculate from Ghidra decompilation access patterns or verify total size = entries × entry_size.

### 3. Type Confusion

**Problem:** Assuming int32 when the data is float.

**Fix:** Cross-reference with Ghidra decompilation and verify value ranges make sense.

### 4. Endianness

**Problem:** Using big-endian unpacking for little-endian data.

**Fix:** ARM is little-endian. Use `<` prefix in struct.unpack (e.g., `<H`, `<f`, `<I`).

## Example: Extracting Contest Portrait Table

```python
import struct

def extract_contest_portrait_table(cro_path):
    """Extract contest portrait table from DllContestPortrait.cro"""
    
    # Data segment location (from module.json)
    data_offset = 4096
    data_size = 3680
    num_entries = 230
    entry_size = 16
    
    with open(cro_path, 'rb') as f:
        f.seek(data_offset)
        data = f.read(data_size)
    
    # Verify size
    assert len(data) == data_size
    assert data_size == num_entries * entry_size
    
    entries = []
    for i in range(num_entries):
        offset = i * entry_size
        entry = data[offset:offset+entry_size]
        
        key1 = struct.unpack('<H', entry[0:2])[0]
        key2 = struct.unpack('<H', entry[2:4])[0]
        val1 = struct.unpack('<f', entry[4:8])[0]
        val2 = struct.unpack('<f', entry[8:12])[0]
        val3 = struct.unpack('<f', entry[12:16])[0]
        
        entries.append({
            'index': i,
            'key1': key1,
            'key2': key2,
            'val1': val1,
            'val2': val2,
            'val3': val3
        })
    
    return entries
```
