# 3DS Executable, UI and Asset Formats

## CRO0

CRO with extension `.cro` is used for "DLLs". CRS with extension `.crs` is in the same format of CRO but storing the symbol information of the static module (the main application). The end of the file is aligned to a `0x1000`-byte boundary with `0xCC` bytes.

The CRO hashes before the magic are hashed themselves and verified against the CRR hash table.

When the RO module loads the entire CRO into process memory (mapped in the `0x00100000`-`0x04000000` region), it relocates the mapped CRO data (eg. such that offsets can be dereferenced). The magic field is also changed to `FIXD` if fix level is not 0.

Upon loading, the RO module will look for export symbol `nnroAeabiAtexit_` to patch it to its import symbol `__aeabi_atexit`.

For dumping symbols and loading a CRO into IDA, see https://github.com/plutooo/ctr/ and https://github.com/wwylele/IDA_plugin_CRO.

### Structure

| Offset | Size | Description |
|---|---|---|
| `0x00` | `0x20` | SHA-256 hash over the raw data from offset `0x80` to *(code offset), exclusive |
| `0x20` | `0x20` | SHA-256 hash over the raw data from *(code offset) to *(module name offset), exclusive |
| `0x40` | `0x20` | SHA-256 hash over the raw data from *(module name offset) to *(data offset), exclusive |
| `0x60` | `0x20` | SHA-256 hash over the raw data from *(data offset) to *(data offset + data size), exclusive (RO does NOT check this hash) |
| `0x80` | `0x04` | Magic `CRO0` |
| `0x84` | `0x04` | Name offset |
| `0x88` | `0x04` | Next loaded CRO pointer, set by RO during loading (Usually zero when the CRO is being loaded) |
| `0x8C` | `0x04` | Previous loaded CRO pointer, set by RO during loading |
| `0x90` | `0x04` | File size |
| `0x94` | `0x04` | .bss size |
| `0x98` | `0x04` | Fixed size, set by RO after fixing, used to keep track of the new size |
| `0x9C` | `0x04` | Unknown |
| `0xA0` | `0x04` | Segment offset that is always the same as export symbol `nnroControlObject_`. `0xFFFFFFFF` in CRS |
| `0xA4` | `0x04` | Segment offset for `OnLoad` function, which will be called when the module is initialized. Set to `0xFFFFFFFF` if not exists. |
| `0xA8` | `0x04` | Segment offset for `OnExit` function, which will be called when the module is finalized. Set to `0xFFFFFFFF` if not exists. |
| `0xAC` | `0x04` | Segment offset for `OnUnresolved` function, which will be called when an unresolved function is called. Set to `0xFFFFFFFF` if not exists. |
| `0xB0` | `0x04` | Code offset |
| `0xB4` | `0x04` | Code size |
| `0xB8` | `0x04` | .data offset |
| `0xBC` | `0x04` | .data size |
| `0xC0` | `0x04` | Module Name offset |
| `0xC4` | `0x04` | Module Name size |
| `0xC8` | `0x04` | Segment Table offset |
| `0xCC` | `0x04` | Segment Table num (size = num * 12) |
| `0xD0` | `0x04` | Named Export Table offset |
| `0xD4` | `0x04` | Named Export Table num (size = num * 8) |
| `0xD8` | `0x04` | Indexed Export Table offset |
| `0xDC` | `0x04` | Indexed Export Table num (size = num * 4) |
| `0xE0` | `0x04` | Export Strings offset |
| `0xE4` | `0x04` | Export Strings size |
| `0xE8` | `0x04` | Export Trie offset |
| `0xEC` | `0x04` | Export Trie num (size = num * 8) |
| `0xF0` | `0x04` | Import Module Table offset |
| `0xF4` | `0x04` | Import Module Table num (size = num * 20) |
| `0xF8` | `0x04` | Import Relocations offset |
| `0xFC` | `0x04` | Import Relocations num (size = num * 12) |
| `0x100` | `0x04` | Named Import Table offset |
| `0x104` | `0x04` | Named Import Table num (size = num * 8) |
| `0x108` | `0x04` | Indexed Import Table offset |
| `0x10C` | `0x04` | Indexed Import Table num (size = num * 8) |
| `0x110` | `0x04` | Anonymous Import Table offset |
| `0x114` | `0x04` | Anonymous Import Table num (size = num * 8) |
| `0x118` | `0x04` | Import Strings offset |
| `0x11C` | `0x04` | Import Strings size |
| `0x120` | `0x04` | Unknown Relocations base parameter offset |
| `0x124` | `0x04` | Unknown Relocations base parameter num (size = num * 8) |
| `0x128` | `0x04` | Internal Relocations offset |
| `0x12C` | `0x04` | Internal Relocations num (size = num * 12) |
| `0x130` | `0x04` | Unknown Relocations offset |
| `0x134` | `0x04` | Unknown Relocations num (size = num * 12) |

### Segment offset

| Bits | Description |
|---|---|
| `0-3` | Segment index for table |
| `4-31` | Offset into segment |

### Segment Table entry

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x4` | Segment offset |
| `0x4` | `0x4` | Segment size |
| `0x8` | `0x4` | Segment id (`0` = .text, `1` = .rodata, `2` = .data, `3` = .bss) |

### Named Export Table entry

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x4` | Name offset |
| `0x4` | `0x4` | Segment offset for export |

### Indexed Export Table entry

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x4` | Segment offset for export |

### Export Trie entry

Each entry represents a node in the trie:

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x2` | Flags (bits `0-2`: bit index, bits `3-15`: char index) |
| `0x2` | `0x2` | Left node info (bit `0-14`: node index, bit `15`: is leaf) |
| `0x4` | `0x2` | Right node info (same as left node) |
| `0x6` | `0x2` | Index for the named exports table |

The root node is a dummy node, with the right child being a leaf and pointing to the empty string. Hence the search must be performed starting from the left child.

Search is performed by extracting the bit of the input using informations encoded in the flags. If the bit is 0 or the offsets are out of bounds the search continues on the left, else on the right. The search always yields a result, which may not match the input string, so a final strcmp call is required.

### Named Import Table entry

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x4` | Name offset |
| `0x4` | `0x4` | Offset of the head of a linear list that contains the patches for this import |

### Indexed Import Table entry

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x4` | index of the export symbol |
| `0x4` | `0x4` | Offset of the head of a linear list that contains the patches for this import |

### Anonymous Import Table entry

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x4` | Segment offset of the export symbol |
| `0x4` | `0x4` | Offset of the head of a linear list that contains the patches for this import |

### Import Module Table entry

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x4` | Module name offset |
| `0x4` | `0x4` | Offset of the head of a sub list in Indexed Import Table |
| `0x8` | `0x4` | Indexed import num |
| `0xC` | `0x4` | Offset of the head of a sub list in Anonymous Import Table |
| `0x10` | `0x4` | Anonymous import num |

### Relocation entry

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x4` | Segment offset for output. |
| `0x4` | `0x1` | Relocation type (`R_ARM_NONE` = 0, `R_ARM_ABS32` = 2, `R_ARM_REL32` = 3, `R_ARM_THM_PC22` = 10, `R_ARM_CALL` = 28, `R_ARM_JUMP24` = 29, `R_ARM_TARGET1` = 38, `R_ARM_PREL31` = 42) |
| `0x5` | `0x1` | For import relocations, non-zero if last entry; for internal relocations, this is the referred segment index |
| `0x6` | `0x1` | For import relocations, 1 is written to first entry if all symbols loaded successfully; unknown (padding?) for internal relocations |
| `0x7` | `0x1` | Unknown (padding?) |
| `0x8` | `0x4` | addend |

Relocation code from RO:

```c
static Result writeRelocation(u32* out, u32 relocType, u32 addend, u32 base, u32 inputPtr) {
    const s32 branchOffset = inputPtr - base;
    u32 offset = base + addend - inputPtr;

    if (relocType == R_ARM_NONE)
        return 0;

    if (relocType == R_ARM_ABS32 || relocType == R_ARM_TARGET1) {
        *out = base + addend;
        return 0;
    }

    if (relocType == R_ARM_REL32) {
        *out = offset;
        return 0;
    }

    if (relocType == R_ARM_THM_PC22) {
        // +-4MB.
        if (branchOffset >= 0x400000 || branchOffset <= -0x400000)
            return 0xD9012C23;

        if (base & 1) {
            *out = (((offset >> 12) | 0xF000) << 16) | ((offset << 4) >> 5) | 0xF800;
        } else {
            if (offset & 2)
                offset += 2;

            *out = ((offset >> 12) | 0xF000) << 16 | ((offset << 4) >> 5) | 0xE800;
        }

        return 0;
    }

    if (relocType == R_ARM_CALL) {
        // +-32MB.
        if (branchOffset >= 0x2000000 || branchOffset <= -0x2000000)
            return 0xD9012C23;

        if (base & 1) {
            *out = ((offset << 23) & 0x1000000) | ((offset << 6) >> 8) | 0xFA000000;
        } else {
            *out = 0xEB000000 | ((offset << 6) >> 8);
        }

        return 0;
    }

    if (relocType == R_ARM_JUMP24) {
        // +-32MB.
        if (branchOffset >= 0x2000000 || branchOffset <= -0x2000000 || (base & 1))
            return 0xD9012C23;

        *out = (*out & 0xFF000000) | ((offset << 6) >> 8);
        return 0;
    }

    if (relocType == R_ARM_PREL31) {
        *out = addend + ((base << 1) >> 1) - inputPtr;
        return 0;
    }

    return 0xD9012C22;
}
```

### Fields 0x120, 0x130

Field `0x130` is a list of relocations which serve an unknown purpose. Field `0x120` is a list of entries related to the previous list:

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x4` | Offset to a relocation entry in field `0x130` |
| `0x4` | `0x4` | Segment offset used for calculating the "base" parameter |

### nnroControlObject

Signature:

```c
Result nnroControlObject(void* arg, u32 type);
```

| Type | Description |
|---|---|
| `0` | Write address of `nnroEitNode_` to memory pointed by arg (`*(u32*)arg = &nnroEitNode_`) |
| `1` | Set global in CRO to arg, where arg is the CRO end (`g_CRO_end = (u32)arg`) |
| `2` | Write CRO end to memory pointed by arg (`*(u32*)arg = g_CRO_end`) |
| `3` | Write begin, end of function list (C initializers?) to memory pointed by arg (`*(u32*)arg = (u32)listBegin`, `((u32*)arg)[1] = (u32)listEnd`) |
| `4` | Write begin, end of function list (C++ initializers?) to memory pointed by arg (`*(u32*)arg = (u32)listBegin`, `((u32*)arg)[1] = (u32)listEnd`) |

"EitNode" are nodes of a linked list containing informations about the main executable + loaded modules:

| Index Word | Type | Description |
|---|---|---|
| `0` | EitNode* | Pointer to the previous element of the list |
| `1` | EitNode* | Pointer to the next element of the list |
| `2` | u32 | Module code start, for the main executable this is .text base, for CROs this is the value at `CRO+0xB0` |
| `3` | u32 | Module code end (start + size), for the main executable the size is the size of all mapped sections, for CROs it's the value at `CRO+0xB4` |
| `4` | u32* | Unknown, seems to be an array of u32, probably holds debugging informations |
| `5` | u32* | This points at the end of the previous array |
| `6` | ElfNode* (?) | Unknown, this is only set for the main executable node, and it points to itself |

## CGFX

CGFX is a container format used to store graphics resources. It can contain 3D models, textures and animation data.

### CGFX

CGFX header:

| Offset | Length | Description |
|---|---|---|
| `0x0` | `0x4` | Magic `CGFX` |
| `0x4` | `0x2` | Byte order mark: `FFFE` (little endian) or `FEFF` (big endian) |
| `0x6` | `0x2` | CGFX header size |
| `0x8` | `0x4` | Revision |
| `0xC` | `0x4` | File size (bytes) |
| `0x10` | `0x4` | Number of entries |

A typical CGFX file contains two main entries, beginning directly after the CGFX header: DATA and IMAG.

### DATA

DATA contains a list of DICT references.

DATA header (for N = 0..15):

| Offset | Length | Description |
|---|---|---|
| `0x0` | `0x4` | Magic `DATA` |
| `0x4` | `0x4` | DATA Size (in bytes) |
| `0x8 +(N*8)` | `0x4` | Number of entries in DICT N |
| `0xC +(N*8)` | `0x4` | Offset (self-relative) to DICT N |

The DATA header contains the entry counts and offsets for each DICT entry. The number of entries can vary (probably based on the version?), but are always in the following order. Any unused entries are zeroed.

Typical entries:

| N | Type |
|---|---|
| `0` | Models |
| `1` | Textures |
| `2` | LUTS (Material/Color/Shader look-up tables?) |
| `3` | Materials |
| `4` | Shaders |
| `5` | Cameras |
| `6` | Lights |
| `7` | Fog |
| `8` | Environments |
| `9` | Skeleton animations |
| `10` | Texture animations |
| `11` | Visibility animations |
| `12` | Camera animations |
| `13` | Light animations |
| `14` | Emitters |
| `15` | Unknown |

### DICT

DICTs are generic structures used to store values (and associate them to a key ?). A DICT header is `0x1C` bytes long.

DICT header:

| Offset | Length | Description |
|---|---|---|
| `0x0` | `0x4` | Magic `DICT` |
| `0x4` | `0x4` | DICT size (in bytes) |
| `0x8` | `0x4` | Number of entries |
| `0xC` | `0x4` | ? |
| `0x10` | `0x2` | Unknown. Seems to be shifted left by 4 bits in the source. |
| `0x12` | `0xA` | ? |

DICT entry:

| Offset | Length | Description |
|---|---|---|
| `0x0` | `0x4` | ? |
| `0x4` | `0x2` | ? |
| `0x6` | `0x2` | ? |
| `0x8` | `0x4` | Offset (self-relative) to symbol |
| `0xC` | `0x4` | Offset (self-relative) to object |

### CMDL

CMDL is used to describe a 3D model.

CMDL Header:

| Offset | Length | Description |
|---|---|---|
| `0x0` | `0x4` | Flags (bit `7`: hasSkeletonSobj) |
| `0x4` | `0x4` | Magic `CMDL` |
| `0x8` | `0x4` | ? |
| `0xC` | `0x4` | Offset (self-relative) to model name |
| `0x10` | `0x18` | ? |
| `0x28` | `0x4` | Number of entries in Animation Types DICT |
| `0x2C` | `0x4` | Offset (self-relative) to Animation Types DICT |
| `0x30` | `0xC` | Global scale vector (3 floats : x, y, z) |
| `0x3C` | `0x18` | ? |
| `0x54` | `0x30` | Matrix 1 |
| `0x84` | `0x30` | Matrix 2 |
| `0xB4` | `0x4` | Number of Vertex Info SOBJ entries |
| `0xB8` | `0x4` | Offset (self-relative) to Vertex Info SOBJ list |
| `0xBC` | `0x4` | Number of MTOB DICT entries |
| `0xC0` | `0x4` | Offset (self-relative) to MTOB DICT |
| `0xC4` | `0x4` | Number of Vertex Info SOBJ entries |
| `0xC8` | `0x4` | Offset (self-relative) to Vertex Info SOBJ list |
| `0xCC` | `0x4` | Number of Unknown DICT entries |
| `0xD0` | `0x4` | Offset (self-relative) to Unknown DICT |
| `0xD4` | `0xC` | ? |
| `0xE0` | `0x4` | Skeleton Info SOBJ offset (self-relative) [only present if flag bit `7` is set] |
| `0xB8+[0xB8]` | `0x4*N` | Vertex Info SOBJ self-relative offset list |

A CMDL section refers to outside data; it can not be considered separately from the rest of the CGFX file. The second DICT in the CMDL section contains offsets to MTOB objects.

### SOBJ

SOBJ structures can be used to describe 3D objects that are part of the model. If such is the case then they will follow this structure:

| Offset | Length | Description |
|---|---|---|
| `0x0` | `0x4` | Flags (bit `4`: model; bit `1`: skeleton) |
| `0x4` | `0x4` | Magic `SOBJ` |
| `0x8` | `0x4` | ? |
| `0xC` | `0x4` | Unknown symbol offset (self-relative) |
| `0x10` | `0xC` | ? |
| `0x1C` | `0x4` | Offset (self-relative) to Unknown1 (appears to hold array of floats) ? |
| `0x20` | `0xC` | Mesh position offset (X/Y/Z floats) |
| `0x2C` | `0x4` | Face groups count |
| `0x30` | `0x4` | Offset (self-relative) to face groups offset array |
| `0x34` | `0x4` | ? |
| `0x38` | `0x4` | Vertex groups count |
| `0x3C` | `0x4` | Offset (self-relative) to vertex groups offset array |
| `0x40` | `0x4` | Unknown offset (self-relative) ? |

Face groups:

| Offset | Length | Description |
|---|---|---|
| `0x0` | `0x4` | Bone groups count |
| `0x4` | `0x4` | Offset (self-relative) to UInt32 bone group IDs array |
| `0x8` | `0x4` | ? |
| `0xC` | `0x4` | Unknown2 count |
| `0x10` | `0x4` | Offset (self-relative) to Unknown2 offset array |

Unknown2:

| Offset | Length | Description |
|---|---|---|
| `0x0` | `0x4` | Face group descriptor count |
| `0x4` | `0x4` | Offset (self-relative) to face array descriptors offset array |
| `0x8` | `0x4` | Unknown3 count |
| `0xC` | `0x4` | Offset (self-relative) to UInt32 Unknown3 array |
| `0x10` | `0x8` | ? |

Face array descriptor:

| Offset | Length | Description |
|---|---|---|
| `0x0` | `0x4` | Flags (bit `1`: vertex index format: 0=byte, 1=short) |
| `0x4` | `0x4` | ? |
| `0x8` | `0x4` | Vertex index array size (in bytes) |
| `0xC` | `0x4` | Offset (self-relative) to vertex index array |

Vertex groups come in a number of different formats. Typically the first vertex group entry is of format `0x40000002` and contains the actual vertex array.

Vertex group format `0x40000002`:

| Offset | Length | Description |
|---|---|---|
| `0x0` | `0x4` | Flags (`0x40000002`) |
| `0x4` | `0x4` | ? |
| `0x8` | `0x4` | ? |
| `0xC` | `0x4` | ? |
| `0x10` | `0x4` | ? |
| `0x14` | `0x4` | Vertex array size (in bytes) |
| `0x18` | `0x4` | Offset (self-relative) to vertex array |
| `0x1C` | `0x4` | ? |
| `0x20` | `0x4` | ? |
| `0x24` | `0x4` | Vertex stride/size in bytes (see below) |
| `0x28` | `0x4` | Unknown3 count |
| `0x2C` | `0x4` | Offset (self-relative) to component declaration offset array |

Each mesh's primary vertex group contains an array of vertex component declaration objects, defining the order and parameters for each of a vertex's components.

Vertex component declaration:

| Offset | Length | Description |
|---|---|---|
| `0x0` | `0x4` | Flags (`0x40000001`) |
| `0x4` | `0x4` | Vertex component type (see below) |
| `0x8` | `0x4` | ? |
| `0xC` | `0x4` | ? |
| `0x10` | `0x4` | ? |
| `0x14` | `0x4` | ? |
| `0x18` | `0x4` | ? |
| `0x1C` | `0x4` | ? |
| `0x20` | `0x4` | ? |
| `0x24` | `0x1` | Component data type (see below) |
| `0x25` | `0x1` | ? |
| `0x26` | `0x1` | ? |
| `0x27` | `0x1` | ? |
| `0x28` | `0x4` | Number of values in this component (e.g. XYZ->3, UV->2) |
| `0x2C` | `0x4` | Multiplier for this component's values (float) |
| `0x30` | `0x4` | Position of this component within vertex stride |

Vertex formats with bone data support multiple bone assignment. In this case, the sum of all bone weights is `0x64`.

Vertex component types:

| Value | Type |
|---|---|
| `0x00` | Position |
| `0x01` | Normal |
| `0x02` | ? (unobserved) |
| `0x03` | Color |
| `0x04` | UV0 |
| `0x05` | UV1 |
| `0x06` | ? (unobserved, possibly UV2) |
| `0x07` | Weight |
| `0x08` | Index |

Vertex component data types:

| Value | Type |
|---|---|
| `0x00` | sbyte |
| `0x01` | byte |
| `0x02` | short |
| `0x03` | ? (unobserved, possibly ushort) |
| `0x04` | ? (unobserved, possibly int) |
| `0x05` | ? (unobserved, possibly uint) |
| `0x06` | float |

Vertex components are stored as one of the above data types, and the vertex component declaration contains a multiplier that adapts the values to the float version which the game will use. For example, color RGBA values are stored as bytes, and the multiplier converts them from 0-255 to 0-1.0, and position components using short values are normalized via the multiplier to take advantage of the entire short value range.

### TXOB

TXOBs are contained within MTOBs. They can describe textures; if such is the case, then their structure is as follows:

| Offset | Length | Description |
|---|---|---|
| `0x0` | `0x4` | Flags |
| `0x4` | `0x4` | Magic `TXOB` |
| `0x8` | `0x8` | ? |
| `0xC` | `0x4` | Offset (self-relative) to symbol |
| `0x18` | `0x4` | Texture height |
| `0x1C` | `0x4` | Texture width |
| `0x28` | `0x4` | Mipmap levels |
| `0x34` | `0x4` | Texture format ID (see table below) |
| `0x3C` | `0x4` | Texture height (?) |
| `0x40` | `0x4` | Texture width (?) |
| `0x44` | `0x4` | Texture data size |
| `0x48` | `0x4` | Texture data offset (self-relative) |

| Texture format ID | Description |
|---|---|
| `0x0` | RGBA8 |
| `0x1` | RGB8 |
| `0x2` | RGBA5551 |
| `0x3` | RGB565 |
| `0x4` | RGBA4 |
| `0x5` | LA8 |
| `0x6` | HILO8 |
| `0x7` | L8 |
| `0x8` | A8 |
| `0x9` | LA4 |
| `0xA` | L4 |
| `0xB` | A4 ? |
| `0xC` | ETC1 (see notes below) |
| `0xD` | ETC1A4 ? |

Every texture format has its texture data divided into 8x8 tiles. See SMDH for more information. ETC1 is a compressed texture format which compresses blocks of 4x4 pixels into u64s. These u64 are traditionally stored in big endian; however, nintendo's implementation stores them in little endian. ETC1 textures are stored in 8x8 tiles; decompressed 4x4 therefore have to be organized accordingly. See https://gist.github.com/smealum/8897237 for implementation example.

### LUTS

Appears to contain color lookup tables possibly for use with shaders.

LUTS Header:

| Offset | Length | Description |
|---|---|---|
| `0x0` | `0x4` | Magic `LUTS` |
| `0x4` | `0x2` | Seems to adhere to powers of 2 (width/height/flags?) |
| `0x6` | `0x2` | Seems to adhere to powers of 2 (width/height/flags?) |
| `0x8` | `0x4` | ? |
| `0xC` | `0x8` | all zeroes ? |
| `0x14` | `0x4` | ? |
| `0x18` | `0x4` | Offset to DICT (self-relative) ? |

All observed instances have an otherwise unreferenced DICT section immediately afterward (the last LUTS value being a `0x4`, which may describe the relative position of that DICT), which appears to describe material specularity.

### Skeleton data

Skeleton data is stored in an array. Each entry is `0xE0` bytes in length and organized this way:

| Offset | Length | Description |
|---|---|---|
| `0x0` | `0x4` | Offset (self relative) to name symbol |
| `0x4` | `0x4` | ? |
| `0x8` | `0x4` | Joint ID |
| `0xC` | `0x4` | Parent joint ID |
| `0x10` | `0x4` | Signed offset (self-relative) to parent joint |
| `0x2C` | `0xC` | Angle vector (floats, x, y, z) |
| `0x38` | `0xC` | Position vector (floats, x, y, z) |
| `0x44` | `0x30` | Transformation matrix (4x3) |
| `0x74` | `0x30` | Identity matrix ? (4x3) |

Each entry stores the joint transformation data twice; once as angle/position vectors and once as a transformation matrix. Each entry also stores a second matrix which appears to always be identity. (?)

### CANM

CANMs are used to store skeletal animation data.

### Tools

* Every File Explorer
* Ohana3DS and its forks
* SPICA

### Links

* Another CGFX Format Description (Archived Page): http://florian.nouwt.com/wiki/index.php/CGFX_(File_Format)

## SHBIN

The SHBIN (SHader BINary) format is used to contain compiled and linked shader programs. These can include vertex shaders and geometry shaders. In commercial applications, SHBIN files can be found as standalone files with the extension `.shbin`, or within container formats like, for example, CGFX (with the extension `.bcsdr`). They are typically compiled from `.vsh` files, `.gsh` files, and sometimes `.asm` files.

A SHBIN's structure starts with a binary header (DVLB), then a single program header (DVLP), then one or more executable headers DVLE(s). The binary header specifies the number and location of DVLEs. The program header specifies the generic parts of the shader (i.e. the shader program data, the operand descriptor data, and a filename symbol table). The executable headers specify the contextual details (i.e. entry point, constant values, debug symbols, etc). There may be multiple executable headers, so in this sense multiple shaders sharing the same program code can be stored in a single SHBIN. Hence for the following, note the distinction between "program" and "executable".

For a description of the instruction set, see the following page: Shader Instruction Set.

### Header

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x4` | Magic `DVLB` |
| `0x4` | `0x4` | N = number of DVLEs in SHBIN |
| `0x8` | `0x4*N` | DVLE offset table; each offset is a u32 relative to the start of the DVLB section |

The DVLP section comes directly after the binary header.

### DVLP

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x4` | Magic `DVLP` |
| `0x4` | `0x4` | Unknown, same value as in DVLE. (Likely a version number) |
| `0x8` | `0x4` | Offset (relative to DVLP start) to the compiled shader binary blob |
| `0xC` | `0x4` | Size of compiled shader binary blob, in words |
| `0x10` | `0x4` | Offset (relative to DVLP start) to operand descriptor table |
| `0x14` | `0x4` | Number of operand descriptor table entries (each entry is 8-bytes long) |
| `0x18` | `0x4` | Unknown (Same value as offset to filename symbol table?) |
| `0x1C` | `0x4` | Unknown (Always zero?) |
| `0x20` | `0x4` | Offset (relative to DVLP start) to filename symbol table |
| `0x24` | `0x4` | Size of filename symbol table |

### DVLE

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x4` | Magic `DVLE` |
| `0x4` | `0x2` | Unknown, same value as in DVLP. (Likely a version number) |
| `0x6` | `0x1` | Shader type (`0x0` = vertex shader, `0x1` = geometry shader; might contain other flags) |
| `0x7` | `0x1` | true = merge vertex and geometry shader outmaps (geometry shader) |
| `0x8` | `0x4` | Executable's main offset in binary blob (in words) |
| `0xC` | `0x4` | Executable's program's endmain offset in binary blob (in words) |
| `0x10` | `0x2` | Bitmask of used input registers |
| `0x12` | `0x2` | Bitmask of used output registers |
| `0x14` | `0x1` | Geometry shader type (point = `0x0`, variable/subdivide = `0x1`, fixed/particle = `0x2`) |
| `0x15` | `0x1` | Starting float constant register number for storing the fixed-size primitive vertex array (geometry shader, fixed mode) |
| `0x16` | `0x1` | Number of fully-defined vertices in the variable-size primitive vertex array (geometry shader, variable mode) |
| `0x17` | `0x1` | Number of vertices in the fixed-size primitive vertex array (geometry shader, fixed mode) |
| `0x18` | `0x4` | Offset (relative to DVLE start) to constant table |
| `0x1C` | `0x4` | Number of entries in constant table (each entry is `0x14`-byte long) |
| `0x20` | `0x4` | Offset (relative to DVLE start) to label table |
| `0x24` | `0x4` | Number of entries in label table (each entry is `0x10`-byte long) |
| `0x28` | `0x4` | Offset (relative to DVLE start) to output register table |
| `0x2C` | `0x4` | Number of entries in output register table (each entry is `0x8`-byte long) |
| `0x30` | `0x4` | Offset (relative to DVLE start) to uniform table |
| `0x34` | `0x4` | Number of entries in uniform table (each entry is `0x8`-byte long) |
| `0x38` | `0x4` | Offset (relative to DVLE start) to symbol table |
| `0x3C` | `0x4` | Size of symbol table (in bytes) |

#### Label Table Entry

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x2` | Label ID |
| `0x0` | `0x2` | Unknown (always 1?) |
| `0x4` | `0x4` | Offset (relative to shader program blob start) to label's location, in words |
| `0x8` | `0x4` | Size of label's location (in words). `0xFFFFFFFF`/(uint32_t)-1 if there is no size. |
| `0xC` | `0x4` | Offset (relative to DVLE symbol table start) to label's symbol |

#### Constant Table Entry

Each executable's constants are stored in a constant table. This information is used by ctrulib's SHDR framework to automatically send those values to the GPU when changing to a given program. An entry is constituted by a header and the constant data, the latter of which uses a format specific to the constant type.

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x1` | Constant type (`0`=bool, `1`=ivec4, `2`=vec4) |
| `0x2` | `0x1` | Constant register ID |

Corresponding constant entry formats:

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x1` | `0x0` |
| `0x2` | `0x1` | Boolean constant register ID |
| `0x4` | `0x1` | Value (boolean) |

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x1` | `0x1` |
| `0x2` | `0x1` | Integer constant register ID |
| `0x4` | `0x1` | x (u8) |
| `0x5` | `0x1` | y (u8) |
| `0x6` | `0x1` | z (u8) |
| `0x7` | `0x1` | w (u8) |

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x1` | `0x2` |
| `0x2` | `0x1` | floating-point constant register ID |
| `0x4` | `0x4` | x (float24) |
| `0x8` | `0x4` | y (float24) |
| `0xC` | `0x4` | z (float24) |
| `0x10` | `0x4` | w (float24) |

#### Output Table Entry

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x2` | Output type (see table below) |
| `0x2` | `0x2` | Register ID |
| `0x4` | `0x2` | Output attribute component mask (e.g. 5=xz) |
| `0x6` | `0x2` | Unknown (Consistently the same number throughout the DVLE, may vary between DVLEs?) |

Output types:

| Type | Description |
|---|---|
| `0x0` | result.position |
| `0x1` | result.normalquat |
| `0x2` | result.color |
| `0x3` | result.texcoord0 |
| `0x4` | result.texcoord0w |
| `0x5` | result.texcoord1 |
| `0x6` | result.texcoord2 |
| `0x7` | ? |
| `0x8` | result.view |

#### Uniform Table Entry

Keep in mind that the usage of the term "Uniform" here is used as defined by Nvidia (variable who obtains its initial value from an external environment) and not as defined by RenderMan/GLSL (variables whose values are constant over a shaded surface).

The uniform table contains a list of all registers whose initial values are derived by an external source along with their layout and associated symbol.

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x4` | Offset (relative to DVLE symbol table start) to variable's symbol |
| `0x4` | `0x2` | Register index of the start of the uniform |
| `0x6` | `0x2` | Register index of the end of the uniform (equal to start register for non-arrays) |

The register indices refer to a unified register space for non-output registers. The mapping of register index values to registers is the following:

| Values | Registers |
|---|---|
| `0x00-0x0F` | v0-v15 |
| `0x10-0x6F` | c0-c95 |
| `0x70-0x73` | i0-i3 |
| `0x78-0x87` | b0-b15 |

### DVOJ

There is another file format for shaders, which starts with the string `DVOJ`. This format seems to be used for unlinked shader objects. It seems likely that one or multiple DVOJs can be linked to a DVLB file, similarly to the C compilation model.

Structurally, a DVOJ header captures all information there is about a single shader instance. It uses the same fields like the DVLB, DVLP, and DVLE structures, but also stores two unknown blocks of data. It seems that the entry point of a DVOJ is always the first shader instruction.

All offsets in the following table are given relative to the DVOJ start.

| Offset | Size | Description |
|---|---|---|
| `0x00` | `0x4` | Magic `DVOJ` |
| `0x04` | `0x2` | Unknown. (Likely a version number) |
| `0x06` | `0x1` | Shader type (`0x0` = vertex shader, `0x1` = geometry shader; might contain other flags) |
| `0x07` | `0x1` | true = merge vertex and geometry shader outmaps (geometry shader) |
| `0x08` | `0x2` | Bitmask of used input registers. |
| `0x10` | `0x2` | Bitmask of used output registers. |
| `0x0C` | `0x4` | Padding? (usually `0xFFFFFFFF`) |
| `0x10` | `0x4` | Offset to constant table |
| `0x14` | `0x4` | Number of entries in constant table (each entry is `0x14`-byte long) |
| `0x18` | `0x4` | Offset to label table |
| `0x1C` | `0x4` | Number of entries in label table (each entry is `0x10`-byte long) |
| `0x20` | `0x4` | Offset to the compiled shader binary blob |
| `0x24` | `0x4` | Size of compiled shader binary blob, in words |
| `0x28` | `0x4` | Offset to operand descriptor table |
| `0x2C` | `0x4` | Number of operand descriptor table entries (each entry is 8-bytes long) |
| `0x30` | `0x4` | Offset to unknown block 1 |
| `0x34` | `0x4` | Number of items in unknown block 1 (each item is 8-byte long). This seems to be equal to the total number of instructions. |
| `0x38` | `0x4` | Offset to unknown block 2 |
| `0x3C` | `0x4` | Number of items in unknown block 2 (each item is 12-byte long). This seems to be equal to the number of instructions taking arguments (i.e. excluding NOP, END, ...) |
| `0x40` | `0x4` | Offset to output register table |
| `0x44` | `0x4` | Number of entries in output register table (each entry is `0x8`-byte long) |
| `0x48` | `0x4` | Offset to uniform table |
| `0x4C` | `0x4` | Number of entries in uniform table (each entry is `0x8`-byte long) |
| `0x50` | `0x4` | Offset to symbol table |
| `0x54` | `0x4` | Size of symbol table (in bytes) |

#### Unknown Block 1 Item

A wild guess is that this denotes shader source line information. Take the information with a grain of salt, though, since it hasn't been backed by any empirical data so far.

The index N of the item within Unknown Block 1 corresponds to the Nth instruction in the shader binary.

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x4` | Byte offset within symbol table pointing to a source shader filename. |
| `0x4` | `0x4` | Line number of the corresponding shader instruction within the shader source code. |

#### Unknown Block 2 Item

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x4` | This seems to be an index of a shader instruction. All non-nullary instructions seem to be referenced exactly once. |
| `0x4` | `0x4` |  |
| `0x8` | `0x4` |  |

## CLYT format

CLYT (`.bclyt`) is the layout format used on the 3DS. It stands for (Binary) CTR Layout, and is similar to the RLYT format used on the Wii.

### Header

| Offset | Size | Type | Description |
|---|---|---|---|
| `0x00` | `0x4` | String | Signature (CLYT) |
| `0x04` | `0x2` | UInt16 | Byte Order Mark |
| `0x06` | `0x2` | UInt16 | Header Length |
| `0x08` | `0x4` | UInt32 | Revision |
| `0x0C` | `0x4` | UInt32 | File Size |
| `0x10` | `0x2` | UInt16 | Nr Sections |
| `0x12` | `0x2` | UInt16 | Padding |

### lyt1 (Layout 1)

| Offset | Size | Type | Description |
|---|---|---|---|
| `0x00` | `0x4` | String | Signature (lyt1) |
| `0x04` | `0x4` | UInt32 | Section Size |
| `0x08` | `0x4` | UInt32 | Origin type |
| `0x0C` | `0x8` | Vector2 | Canvas Size |

### txl1 (Texture List 1)

| Offset | Size | Type | Description |
|---|---|---|---|
| `0x00` | `0x4` | String | Signature (txl1) |
| `0x04` | `0x4` | UInt32 | Section Size |
| `0x08` | `0x4` | UInt32 | Nr Textures = N |
| `0x0C` | `N * 4` | UInt32[] | Texture Name Offsets (relative to the start of this array) |

After this, the null terminated names follow.

### fnl1 (Font List 1)

| Offset | Size | Type | Description |
|---|---|---|---|
| `0x00` | `0x4` | String | Signature (fnl1) |
| `0x04` | `0x4` | UInt32 | Section Size |
| `0x08` | `0x4` | UInt32 | Nr Fonts = N |
| `0x0C` | `N * 4` | UInt32[] | Font Name Offsets (relative to the start of this array) |

After this, the null terminated names follow.

### mat1 (Materials 1)

| Offset | Size | Type | Description |
|---|---|---|---|
| `0x00` | `0x4` | String | Signature (mat1) |
| `0x04` | `0x4` | UInt32 | Section Size |
| `0x08` | `0x4` | UInt32 | Nr Materials = N |
| `0x0C` | `N * 4` | UInt32[] | Material Entry Offsets (relative to the start of this section) |

After this, the material entries follow.

| Offset | Size | Type | Description |
|---|---|---|---|
| `0x00` | `0x14` | String | Material Name |
| `0x14` | `0x4` | RGBA8 | Tev Color (Buffer Color?) |
| `0x18` | `0x18` | RGBA8[6] | Tev Constant Colors |
| `0x30` | `0x4` | UInt32 | Flags / bitfield |

#### Texture Map Entry

| Offset | Size | Type | Description |
|---|---|---|---|
| `0x00` | `0x2` | UInt16 | Texture Index |
| `0x02` | `0x1` | Byte | Bitfield |
| `0x03` | `0x1` | Byte | Bitfield |

#### Texture Matrix Entry

| Offset | Size | Type | Description |
|---|---|---|---|
| `0x00` | `0x8` | Vector2 | Translation |
| `0x08` | `0x4` | Single | Rotation |
| `0x0C` | `0x8` | Vector2 | Scale |

#### Texture Coordinate Generation Entry

| Offset | Size | Type | Description |
|---|---|---|---|
| `0x00` | `0x1` | UInt8 | Type |
| `0x01` | `0x1` | UInt8 | Source (N = Tex N, max 2) |
| `0x02` | `0x2` | UInt8[] | Padding |

TODO: tevStage, alphaCompare, blendMode, etc...

### pan1 (Pane 1)

Defines a Null pane, used mostly to keep panes grouped in hierarchies or to control the children of a given pan1 without having to do so individually.

| Offset | Size | Type | Description |
|---|---|---|---|
| `0x00` | `0x4` | String | Signature (pan1) |
| `0x04` | `0x4` | UInt32 | Section Size |
| `0x08` | `0x1` | UInt8 | Flags |
| `0x09` | `0x1` | UInt8 | Origin (`1` = centered, `2` = right, `3` = left) |
| `0x0A` | `0x1` | UInt8 | Alpha |
| `0x0B` | `0x1` | UInt8 | Padding |
| `0x0C` | `0x10` | String | Pane name |
| `0x1C` | `0x8` | String | Data |
| `0x24` | `0xC` | Vector3 | Translation |
| `0x30` | `0xC` | Vector3 | Rotation |
| `0x3C` | `0x8` | Vector2 | Scale |
| `0x44` | `0x8` | Vector2 | Size |

### pic1 (Picture 1)

pic1 represents a picture that can be displayed in a layout. The first `0x4C` bytes are defined the same as pan1 with minor differences.

| Offset | Size | Type | Description |
|---|---|---|---|
| `0x00` | `0x4` | String | Signature (pic1) |
| `0x04` | `0x4` | UInt32 | Section size (including the texture coordinates) |
| Same as pan1 from `0x8` to `0x4c` |  |  |  |
| `0x4C` | `0x4` | RGBA8 | Top left vertex color |
| `0x50` | `0x4` | RGBA8 | Top right vertex color |
| `0x54` | `0x4` | RGBA8 | Bottom left vertex color |
| `0x58` | `0x4` | RGBA8 | Bottom right vertex color |
| `0x5C` | `0x2` | UInt16 | Material ID |
| `0x5E` | `0x2` | UInt16 | Nr texture coordinates = N |
| Texture coordinates entry |  |  |  |
| `0x60 + (N-1) * 0x20` | `0x8` | Vector2 | Top left vertex texture coordinate |
| `0x64 + (N-1) * 0x20` | `0x8` | Vector2 | Top right vertex texture coordinate |
| `0x68 + (N-1) * 0x20` | `0x8` | Vector2 | Bottom left vertex texture coordinate |
| `0x6C + (N-1) * 0x20` | `0x8` | Vector2 | Bottom right vertex texture coordinate |

### txt1 (Text 1)

A textbox used in layouts. The first `0x4C` bytes are defined the same as pan1 with minor differences.

| Offset | Size | Type | Description |
|---|---|---|---|
| `0x00` | `0x4` | String | Signature (txt1) |
| `0x04` | `0x4` | UInt32 | Section size (including the textbox string) |
| Same as pan1 from `0x8` to `0x4c` |  |  |  |
| `0x4C` | `0x2` | Unknown | Flags (H Direction?) |
| `0x4E` | `0x2` | Unknown | Flags (V Direction?) |
| `0x50` | `0x4` | UInt32 | Material ID |
| `0x54` | `0x2` | Unknown | Flags (Line alignment?) |
| `0x56` | `0x2` | Unknown | Padding |
| `0x58` | `0x4` | UInt32 | Offset from signature to beginning of the string |
| `0x5C` | `0x4` | RGBA8 | Font top color |
| `0x60` | `0x4` | RGBA8 | Font bottom color |
| `0x64` | `0x8` | Vector2 | Font scale |
| `0x6C` | `0x4` | Float | Horizontal font spacing |
| `0x70` | `0x4` | Float | Vertical font spacing |
| `0x74` | User defined | String | Textbox text (must be multiple of 4), can be usd1 |

### wnd1 (Window 1)

A more complex type of image pane, where the user can define the content, the corners and the sides of it, depending on what mode it's set to.

| Offset | Size | Type | Description |
|---|---|---|---|
| `0x00` | `0x4` | String | Signature (wnd1) |
| `0x04` | `0x4` | UInt32 | Section size (including the texture coordinates) |
| Same as pan1 from `0x8` to `0x4c` |  |  |  |
| `0x4C` | `0x4` | float | Coordinate 1 |
| `0x50` | `0x4` | float | Coordinate 2 |
| `0x54` | `0x4` | float | Coordinate 3 |
| `0x58` | `0x4` | float | Coordinate 4 |
| `0x5C` | `0x1` | Byte | Number of frames (n) |
| `0x5D` | `0x1` | Byte | Flag |
| `0x5E` | `0x2` | UInt16 | Padding |
| `0x60` | `0x4` | UInt32 | Window content offset (Points to `0x68`) |
| `0x64` | `0x4` | UInt32 | Window frame offsets, offset to offsets of the materials for the frames. (W) |
| `0x68` | `0x4` | RGBA8 | Content box top left vertex color |
| `0x6C` | `0x4` | RGBA8 | Content box top right vertex color |
| `0x70` | `0x4` | RGBA8 | Content box bottom left vertex color |
| `0x74` | `0x4` | RGBA8 | Content box bottom right vertex color |
| `0x78` | `0x2` | UInt16 | Content box Material ID |
| `0x7A` | `0x2` | UInt16 | Number of Texture coordinates (N) |
| Texture coordinates entry |  |  |  |
| `0x7C + (N-1) * 0x20` | `0x8` | Vector2 | Top left vertex texture coordinate |
| `0x84 + (N-1) * 0x20` | `0x8` | Vector2 | Top right vertex texture coordinate |
| `0x8C + (N-1) * 0x20` | `0x8` | Vector2 | Bottom left vertex texture coordinate |
| `0x94 + (N-1) * 0x20` | `0x8` | Vector2 | Bottom right vertex texture coordinate |
| Window frames |  |  |  |
| `0x(W)` | `0x4 * n` | UInt32 | Offsets to frame materials |
| `0x(W)` | `0x4 * n` | Window frame |  |

Below is a table of possible material flip types. (From Mario Kart Wii Wiki)

| Type | Description |
|---|---|
| `0` | None |
| `1` | Flip (Horizontal) |
| `2` | Flip (Vertical) |
| `3` | Rotate 90 Degrees |
| `4` | Rotate 180 Degrees |
| `5` | Rotate 270 Degrees |

### bnd1 (Bounding 1)

Same data structure as Panes, but used to limit interaction with buttons.

| Offset | Size | Type | Description |
|---|---|---|---|
| `0x00` | `0x4` | String | Signature (bnd1) |
| `0x04` | `0x4` | UInt32 | Section size (including the texture coordinates) |
| Same as pan1 from `0x8` to `0x4c` |  |  |  |

### pas1 (Pane Start 1)

Marks the start of a pane hierarchy, with the parent being the previous pane.

| Offset | Size | Type | Description |
|---|---|---|---|
| `0x00` | `0x4` | String | Signature (pas1) |
| `0x04` | `0x4` | UInt32 | Section Size |

### pae1 (Pane End 1)

Marks the end of a pane hierarchy.

| Offset | Size | Type | Description |
|---|---|---|---|
| `0x00` | `0x4` | String | Signature (pae1) |
| `0x04` | `0x4` | UInt32 | Section Size |

### grp1 (Group 1)

Starts a pane group, which can be inside other pane groups.

| Offset | Size | Type | Description |
|---|---|---|---|
| `0x00` | `0x4` | String | Signature (grp1) |
| `0x04` | `0x4` | UInt32 | Section Size |
| `0x08` | `0x10` | String | Group Name |
| `0x18` | `0x4` | UInt32 | Nr Pane References (=N) |
| `0x1C` | `0x10 * N` | String[N] | Pane References |

### grs1 (Group Start 1)

Starts a group hierarchy.

| Offset | Size | Type | Description |
|---|---|---|---|
| `0x00` | `0x4` | String | Signature (grs1) |
| `0x04` | `0x4` | UInt32 | Section Size |

### gre1 (Group End 1)

Ends a group hierarchy.

| Offset | Size | Type | Description |
|---|---|---|---|
| `0x00` | `0x4` | String | Signature (gre1) |
| `0x04` | `0x4` | UInt32 | Section Size |

### usd1 (User Data 1)

Contains a dictionary with strings as keys and variable values.

| Offset | Size | Type | Description |
|---|---|---|---|
| `0x00` | `0x4` | String | Signature (usd1) |
| `0x04` | `0x4` | UInt32 | Section Size |
| `0x08` | `0x4` | UInt32 | Number of entries (= N) |
| `0xC` | `0xC * N // Variable` | Entries[] | Entries |

#### User Entries

Where an entry is as follows:

| Offset | Size | Type | Description |
|---|---|---|---|
| `0x0` | `0x4` | UInt32 | Key offset (from start of this entry) to null-terminated ascii string that serves as key. |
| `0x4` | `0x4` | UInt32 | Value offset (from start of this entry). |
| `0x8` | `0x2` | UInt16 | Number of entries or string length. |
| `0xA` | `0x2` | UInt16 | Value type |

### Tools

* Every File Explorer and Switch Toolbox both have limited support for viewing these.
* Clypo allows exporting these files to yml and importing back to bclyt but it only supports scale, size, translation and rotation of panes.

### See also

* https://wiki.tockdom.com/wiki/BRLYT_(File_Format)
* http://florian.nouwt.com/wiki/index.php/CLYT_%28File_Format%29 (Archived)
* https://github.com/Gericom/EveryFileExplorer/tree/master/3DS/NintendoWare/LYT1
* https://github.com/KillzXGaming/Switch-Toolbox/tree/master/File_Format_Library/FileFormats/Layout/CTR/Panes

## Makerom

| Field | Value |
|---|---|
| title | makerom |
| type | pc utility |
| author | 3dsguy |
| download | https://github.com/profi200/Project_CTR/releases |
| source | https://github.com/profi200/Project_CTR/tree/master/makerom |
| version | `0.15` |

makerom is a tool which can be used to create NCCH, CCI, and CIA files.

### Format Overviews

#### NCCH

The native format storing code binaries and data archives for the 3DS is NCCH. NCCH files are comprised of:

* code/exheader/plainregion (used for code execution) (plainregion just lists included SDK library add-ons)
* icon (app title text, icon, homemenu settings, see here)
* banner (cbmd + cwav, i.e. the upper screen banner/sound shown on the homemenu)
* logo (the splash screen displayed after an application is launched from the homemenu)
* romfs (read-only filesystem used to store resources)

Typical uses for NCCH files include:

* Executable image (code+exheader+icon+banner+logo+romfs)
* e-Manual archive (accessed from homemenu) (romfs)
* DLP child CIA archive (accessed from application) (romfs)
* Update Data archive (romfs)
* Standalone data archive (romfs)
* DLC index archive (icon+romfs)
* DLC archive (romfs)

#### CCI

The native format for gamecard images is CCI and is a NCCH container format. CCI files are limited to containing 8 NCCH files, and can contain NCCH files for applications titles only.

NCCH configuration for CCI:

| NCCH | Required | Index |
|---|---|---|
| Executable image | YES | `0` |
| e-Manual archive | NO | `1` |
| DLP child CIA archive | NO | `2` |
| Update Data archive | NO | `7` |

#### CIA

The native format for packaging NCCH files for install is CIA, which is also a NCCH container format. CIA files are limited to containing 65535 NCCH files and can be used to contain NCCH files for any title type. CIA files also contain signed data used by the 3DS for general title management and DRM. Installing custom CIA files on a 3DS which also uses eShop/SysUpdates is unwise as conflicts will likely occur.

NCCH configurations for CIA:

Applications (Application/DlpChild/Demo/Patch/SystemApplication):

| NCCH | Required | Index |
|---|---|---|
| Executable image | YES | `0` |
| e-Manual archive | NO | `1` |
| DLP child CIA archive | NO | `2` |

System Applet/Module:

| NCCH | Required | Index |
|---|---|---|
| Executable image | YES | `0` |

System Data Archives:

| NCCH | Required | Index |
|---|---|---|
| Data archive | YES | `0` |

DLC: The number of DLC data archives in DLC varies for each DLC.

| NCCH | Required | Index |
|---|---|---|
| DLC index archive | YES | `0` |
| DLC data archive | YES | Varies |

### Using Makerom

#### Command line

```
makerom [general args] [rsf args] [crypto args] [ncch 0 build args] [cci args] [cia args]
```

General Arguments

| Argument | Acceptable values | Notes |
|---|---|---|
| `-f <format>` | 'ncch'/'cxi'/'cfa'/'cci'/'cia' | Specify the output file format. 'ncch'/'cxi'/'cfa' has no affect, probably parsed without error for legacy support. |
| `-o` | Valid file path. | Specify name/path for output file. Makerom will decided a name if this is not specified. |
| `-v` | not required | Enables verbose output. |

RSF Arguments

| Argument | Acceptable values | Notes |
|---|---|---|
| `-rsf` | Valid file path | Specify the path to Rom Specification File(RSF). See below for creating RSF. |
| `-D<NAME>=<VALUE>` | This is used to substitute where "$(NAME)" exists in the RSF files with "<VALUE>". (Uppercase isn't a requirement) |  |

Crypto Arguments

| Argument | Acceptable values | Notes |
|---|---|---|
| `-target <target>` | 't'/'d'/'p' | Specify key-chain. This affects encryption, signing and '-desc' template availability. t=test, suitable for homebrew. d=devkit(incomplete), suitable for devkits. p=retail(unusable), suitable for signing retail software? |
| `-ckeyid` | Any value between 0-255 (inclusive). | Overrides the default common key used to encrypt CIA title keys. |
| `-showkeys` | none | Dumps loaded key-chain to stdout. |

NCCH Build Arguments

| Argument | Acceptable values | Notes |
|---|---|---|
| `-elf <file>` | Valid file path | Specify ELF. See below for creating ELF. |
| `-icon <file>` | Valid file path | Specify icon. |
| `-banner <file>` | Valid file path | Specify banner. |
| `-desc <apptype>:<fw>` | apptype='app'/'ecapp'/'demo'/'dlpchild'. fw='kernel version minor'. | Use a template for exheader/accessdesc. These are hard-coded, so not all firmwares have a template. A value from 1-7 can be used in place of 'kernel version minor'. A template shouldn't be used if the title needs "special" permissions, the RSF must be configured fully. |
| `-exefslogo` | none | Include logo in ExeFS. Required for usage on <5.0 systems. |

Arguments useful for rebuilding a NCCH file:

| Argument | Acceptable values | Notes |
|---|---|---|
| `-code <file>` | Valid file path | Specify decompressed/plaintext exefs code binary. |
| `-exheader <file>` | Valid file path | Specify plaintext exheader binary. |
| `-logo <file>` | Valid file path | Specify logo. |
| `-plainrgn <file>` | Valid file path | Specify NCCH plain-region. |
| `-romfs <file>` | Valid file path | Specify an unencrypted RomFS binary. |

CCI Arguments

| Argument | Acceptable values | Notes |
|---|---|---|
| `-content` | =Valid file path. =Any value between 0-7 (inclusive) | Include a built NCCH file in the CCI container. "-i" can be used instead of "-content". |
| `-devcci` | none | Build a debug CCI? |
| `-nomodtid` | none | Don't modify the TitleIds of NCCH files included to match NCCH0 |
| `-alignwr` | none | Align the offset for the Card2 writable region to the end of the last NCCH in the CCI. |

CIA Arguments

| Argument | Acceptable values | Notes |
|---|---|---|
| `-content` | =Valid file path. =Any value between 0x0-0xFFFF (inclusive). =Any value between 0x0-0xFFFFFFFF (inclusive) | Include a built NCCH file in the CIA container. If isn't specified, it will be generated randomly. "-i" can be used instead of "-content". |
| `-major <version>` | Any value between 0-63 (inclusive) | Specify the version major for the title. This cannot be used with "-dver". |
| `-minor <version>` | Any value between 0-63 (inclusive) | Specify the version minor for the title. This cannot be used with "-dver". |
| `-micro <version>` | Any value between 0-15 (inclusive) | Specify the version micro for the title. |
| `-dver <version>` | Any value between 0-4095 (inclusive) | Specify the data-title version for the title. This cannot be used with "-major" or "-minor". |
| `-dlc` | none | Specify this flag when building a DLC CIA. |
| `-rand` | none | Use a random title key to encrypt CIA content. |

##### Examples

General examples:

Create CXI:

```
makerom -o sample.cxi -rsf sample.rsf -target t -elf sample.elf -icon sample.icn -banner sample.bnr -desc app:4
```

Create CFA:

```
makerom -o sample.cfa -rsf sample.rsf -target t
```

Create CCI:

```
makerom -f cci -o sample.cci -target t -i sample.cxi:0 -i sample.cfa:1
```

Create CIA:

```
makerom -f cia -o sample.cia -target t -i sample.cxi:0:0 -i sample.cfa:1:1
```

Makerom supports building a NCCH file and including it automatically (as index 0) into a NCCH container:

Create CCI and CXI at the same time and include a CFA:

```
makerom -f cci -o sample.cci -rsf sample.rsf -target t -elf sample.elf -icon sample.icn -banner sample.bnr -desc app:4 -i sample.cfa:1
```

Create CIA and CXI at the same time and include a CFA:

```
makerom -f cia -o sample.cia -rsf sample.rsf -target t -elf sample.elf -icon sample.icn -banner sample.bnr -desc app:4 -i sample.cfa:1:1
```

Rebuilding CXI:

```
makerom -o rebuild.cxi -rsf rebuild.rsf -target t -code rebuild/code.bin -exheader rebuild/exheader.bin -icon rebuild/icon.bin -banner rebuild/banner.bin -romfs rebuild/romfs.bin
```

#### Creating RSF files

Inspired by Nintendo's format for their makerom, a yaml configuration file is required for creating NCCH files. CIA/CCI can be created without using a RSF file, but default settings will be used.

For CXI, RSF files can be used to specify permissions, and access control settings. Makerom can use default settings by use of the "-desc" option, which removes the requirement for specifying them in the RSF file.

Sample RSF to be used with "-desc": download (link broken)

Sample RSF to be used without "-desc": download

#### Creating ELF files

The latest devkitARM used in conjunction with ctrulib can create ELF files compatible with makerom.

ELF files that are created using the official SDK are also supported by makerom.

### Compiling Source

For Windows a MinGW-W64/MSYS build setup is required.

For Linux, gcc/g++/make must be installed.

All additional libraries used by makerom (polarssl/libyaml) are included in the source, and are linked statically.

## SMDH

This page describes the format of the icon stored at `CXI ExeFS:/icon` and CIA icons. The size of icons are `0x36c0` bytes. The CXI icon is displayed by Home Menu and System Settings(3DS Software Management), while CIA icons are dummies and not yet utilised by Dev 3DS' (as of rev 47586).

### Format

| OFFSET | SIZE | DESCRIPTION |
|---|---|---|
| `0x00` | `0x04` | Magic 'SMDH' |
| `0x04` | `0x02` | Version |
| `0x06` | `0x02` | Reserved |
| `0x8` | `0x2000` | 16 application titles structs, each `0x200` bytes |
| `0x2008` | `0x30` | Application Settings |
| `0x2038` | `0x8` | Reserved |
| `0x2040` | `0x1680` | Icon graphics |

### Application Titles

| START | SIZE | DESCRIPTION |
|---|---|---|
| `0x00` | `0x80` | Short Description |
| `0x80` | `0x100` | Long Description |
| `0x180` | `0x80` | Publisher |

All encoded in UTF-16. There are 16 app title structs (currently only 12 are used), each one for separate languages.

The languages by order of appearance:

* 1st: Japanese title name
* 2nd: English title name
* 3rd: French title name
* 4th: German title name
* 5th: Italian title name
* 6th: Spanish title name
* 7th: Simplified Chinese title name
* 8th: Korean title name
* 9th: Dutch title name
* 10th: Portuguese title name
* 11th: Russian title name
* 12th: Traditional Chinese title name

### Application Settings

Most of these flags are only used by the Home Menu. All of these are represented in SMDH files in little endian. But when documented below, the tables represent values in big endian.

| START | SIZE | DESCRIPTION |
|---|---|---|
| `0x2008` | `0x10` | Region Specific Game Ratings (For use with Parental Controls) |
| `0x2018` | `0x4` | Region Lockout |
| `0x201C` | `0xC` | Match Maker IDs (Online Play) |
| `0x2028` | `0x4` | Flags |
| `0x202C` | `0x2` | EULA Version |
| `0x202E` | `0x2` | Reserved |
| `0x2030` | `0x4` | 'Optimal Animation Default Frame' (for BNR) |
| `0x2034` | `0x4` | CEC (StreetPass) ID (So the Home Menu knows which application icon to show the 'Green' CEC notification for) |

#### Region Specific Game Age Ratings

These flags tell the 3DS the 'Age Rating' of the software for the below regions:

| START | SIZE | DESCRIPTION |
|---|---|---|
| `0x2008` | `0x1` | CERO (Japan) |
| `0x2009` | `0x1` | ESRB (USA) |
| `0x200A` | `0x1` | Reserved |
| `0x200B` | `0x1` | USK (German) |
| `0x200C` | `0x1` | PEGI GEN (Europe) |
| `0x200D` | `0x1` | Reserved |
| `0x200E` | `0x1` | PEGI PRT (Portugal) |
| `0x200F` | `0x1` | PEGI BBFC (England) |
| `0x2010` | `0x1` | COB (Australia) |
| `0x2011` | `0x1` | GRB (South Korea) |
| `0x2012` | `0x1` | CGSRR (Taiwan) |
| `0x2013` | `0x1` | Reserved |
| `0x2014` | `0x1` | Reserved |
| `0x2015` | `0x1` | Reserved |
| `0x2016` | `0x1` | Reserved |
| `0x2017` | `0x1` | Reserved |

Active ratings have a bitmask of `0x80`, and inactive ratings have no bitmask at all. Ratings without the `0x80` bitmask are ignored. `0x40` bitmask indicates Rating Pending. `0x20` bitmask indicates No Age Restriction. Age limits are set by adding the minimal age to `0x80` (for example, limiting to 12 years and up would give a bitmask of `0x8C`).

#### Region Lockout

This u32 flag is what the Home Menu uses to determine the Region Lockout of a title.

| REGION | BITMASK |
|---|---|
| Japan | `0x01` |
| North America | `0x02` |
| Europe | `0x04` |
| Australia | `0x08` |
| China | `0x10` |
| Korea | `0x20` |
| Taiwan | `0x40` |

Regions are 'included' in region lock by setting their bitmask value. Nintendo defines region free as `0x7fffffff`. Early in the 3DS' development, Nintendo grouped the Australian and Europe markets together. Nintendo defines market Europe as having the combined bitmasks of Europe and Australia. No 3DS' which check the Australia bitmask have been seen (Australia uses the European 3DS model).

#### Match Maker IDs

These IDs are an application's online gaming IDs.

| START | SIZE | DESCRIPTION |
|---|---|---|
| `0x201C` | `0x4` | Match Maker ID |
| `0x2020` | `0x8` | Match Maker BIT ID |

#### Flags

The u32 is used for storing flags as bit-masks.

| FLAG | BITMASK VALUE |
|---|---|
| Visibility Flag (Required for visibility on the Home Menu) | `0x0001` |
| Auto-boot this gamecard title | `0x0002` |
| Allow use of 3D? (For use with parental Controls. An application can use the 3D affect, even when this flag isn't set) | `0x0004` |
| Require accepting CTR EULA before being launched by Home (see below) | `0x0008` |
| Autosave on exit? (see below) | `0x0010` |
| Uses an Extended Banner? | `0x0020` |
| Region game rating required | `0x0040` |
| Uses save data? (see below) | `0x0080` |
| Application usage is to be recorded. If this is not set, it causes the application's usage to be omitted from the Home Menu's icon cache, as well as in other places. | `0x0100` |
| Disables SD Savedata Backups for this title. This is in addition to the blacklist. | `0x0400` |
| New 3DS exclusive title. Shows an error if used on Old 3DS. | `0x1000` |
| Application is restricted by Parental Controls. | `0x4000` |

##### Effect of SaveData and AutoSave

These options have no effect on the performance of the application itself: they're used to select an appropriate warning when closing an application from Home.

* Both off: "Closing software" (no warning if quitting directly with X)
* SaveData: "Do you want to close [...]? (Unsaved data will be lost.)"
* AutoSave: ?
* Both on: "Saving data and closing software..." (no warning if quitting directly with X)

#### EULA Version

This is the EULA version which is checked when the Accept EULA flag is set, the version is compared to one stored in the 3DS. If the SMDH version is greater, then the user will be prompted to accept the EULA.

| START | SIZE | DESCRIPTION |
|---|---|---|
| `0x202C` | `0x01` | EULA Version Minor |
| `0x202D` | `0x01` | EULA Version Major |

#### 'Optimal Animation Default Frame' (for BNR)

This is a float, indicating the preferred (or 'most representative') frame for the banner animation.

#### CEC (StreetPass) ID

This u32 represents the application CEC ID. This is likely loaded by applications for use with the CEC services as well.

### Icon graphics

At offset `0x2040`, there are two icons:

| START | SIZE | DESCRIPTION |
|---|---|---|
| `0x2040` | `0x480` | Small - 24x24 (shown on top screen when pausing the app) |
| `0x24C0` | `0x1200` | Large - 48x48 icon (the general icon) |

Both of the icons are encoded in RGB565 meaning 16bpp. Although both icons are known to be RGB565, developers have the option of encoding icons (and banners) with the following encodings:

* RGBA8
* RGB8
* RGBA5551
* RGB565
* RGBA4
* LA8
* HILO8
* L8
* A8
* LA4
* L4
* ETC1
* ETC1A4

This does not necessarily mean the other encodings will be used, it is just that those are the options when compiling. Like we've seen with Super Mario 3D Land Nintendo has changed save file encryption, and likewise they can encode icons and banners differently should they choose to. Currently we've seen just RGB565 so don't be fooled if an icon doesn't show up right! It is probably one of these formats above. Although we will probably not see other formats used for a while it's nice to know they have an opportunity to change. Also note that it seems Nintendo stores each pixel in word-order, so the actual order of each color channel in memory will depend on the endianness.

The data is encoded in tiles (starting from size 8x8, continuing recursively).

If the buffer is like this:

| 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

Then the image would look like this:

| x=0 | x=1 | x=2 | x=3 | x=4 |
|---|---|---|---|---|
| 0 | 1 | 4 | 5 | 16 |
| 2 | 3 | 6 | 7 | ... |
| 8 | 9 | 12 | 13 |  |
| 10 | 11 | 14 | 15 |  |

### Tools

* CiTRUS - (GUI)(Windows Only) Generating ICN files
* 3DSExplorer - (GUI)(Windows Only) Parsing ICN files

## BCMA

BCMA is the file format used for the electronic manuals on the Nintendo 3DS. It presumably stands for Binary CTR Manual.

### Region and language codes

In several places, three letter uppercase region codes and two letter lowercase language codes are used. These will be indicated by the italic placeholders REG and la respectively on this page.

The following region and language codes are known:

| Region code | Region | Language code | Language |
|---|---|---|---|
| EUR | Europe | de | German |
|  |  | en | British English |
|  |  | fr | French |
|  |  | es | Spanish |
|  |  | it | Italian |
|  |  | nl | Dutch |
|  |  | pt | Portuguese |
|  |  | ru | Russian |
| USA | America | en | American English |
|  |  | es | American Spanish |
|  |  | fr | American French |
| JPN | Japan | ja | Japanese |
| CHN | China | sc | Simplified Chinese |
| TWN | Taiwan | tc | Traditional Chinese |
| KOR | South Korea | ko | Korean |

### Top-level archive overview

A BCMA file is a regular, uncompressed DARC archive which contains a set of LZ10-compressed DARC archives. These subarchives contain files containing either textures in the BCLIM format or metadata and manual pages in the binary CLYT format.

At least the following archives should be found in the top level archive:

| Archive path | Comment |
|---|---|
| `./BcmaInfo.arc` | Archive containing metadata about this manual, such as available languages and version information. |
| `./REG_la_index.arc` | Archive containing the table of contents for a specific locale. |
| `./REG_la_large.arc` | Archive containing the pages of the manual in a large font size. |
| `./REG_la_small.arc` | Archive containing the pages of the manual in a small font size. |

Other archives not named here may be present as well. Usually, these contain locale specific images.

### BcmaInfo.arc

This archive has a single BCLYT file located in `./blyt/BcmaInfo.bclyt`. This file contains the following panes, all direct children of the RootPane:

| Pane name | Pane type | User data | Other info |
|---|---|---|---|
| Key | Type | Value description |  |
| LangInfo | pan1 | LangNum, Int[1]: The number of languages following this property | This pane lists all languages in this manual. |
| Lang_xxx | String | xxx is a number from 000 until the value of LangNum. This value is a language-region pair in the form of REG_la. |  |
| RegionInfo | pan1 | RegionNum, Int[1]: The number of regions following this property |  |
| Region_xxx | String | xxx is a number from 000 until the value of RegionNum. This value is a region name in the form of REG. |  |
| REG | pan1 | LangNum, Int[1]: The number of languages following this property | This pane lists all languages in the region indicated by the name of this pane. There is one pane for every region listed in the RegInfo pane. |
| Lang_xxx | String | xxx is a number from 000 until the value of LangNum. This value is a language-region pair in the form of REG_la. |  |
| REG_la | txt1 | TexResNum, Int[1]: The number of texture resources following this property | This pane lists all additional archives with locale-dependent textures that should be loaded. The text string of this text pane is set to the localized name of the language. There is an instance of this pane for every language listed in the LangInfo pane. |
| TexRes_xxxx | String | xxxx is a number from 0000 until the value of TexResNum. This value is a file name referring to an archive in the top-level BCMA file, for example Common_texture.arc. |  |
| VersionInfo | pan1 | CurrentVersion, Int[1]: The version of the file format. Only the value 2 has been found so far. |  |
| Description | String | Contains a human-readable description about the export settings and software. For example, the Kid Icarus manual contains "Multi Region (Old Style Langinfo Include). (ManualEditor 0.33.0.0)" |  |

All other properties of the panes seem to be set to a default value and do not seem to matter.

### REG_la_index.arc

This archive contains the table of contents for a certain language. This archive contains exactly one file, `./blyt/Index.bclyt`, which contains the following panes, all children of the RootPane:

| Pane name | Pane type | User data | Other info |
|---|---|---|---|
| Key | Type | Value description |  |
| MetaData | pan1 | PageNum, Int[1]: The amount of pages in this manual |  |
|  |  | CategoryNum, Int[1]: The amount of categories in this manual. |  |
|  |  | SplitNumL, Int[PageNum]: Each integer in this array maps to the amount of parts each page in the manual with the large font size has been split. |  |
|  |  | SplitNumS, Int[PageNum]: Each integer in this array maps to the amount of parts each page in the manual with the small font size has been split. |  |
| PageTitle_xxx | txt1 | None | The text of this textbox contains the page title of the page at index xxx, where xxx ranges from 000 until PageNum |
| Category_xxx | txt1 | IsValid, Int[1]: Either 0 or 1, whether this category is valid. This seems to be always 0 for the first category, usually named \_\_CATEGORY_INVALID\_\_. Other sections have this set to 1. | This pane describes each category. The text of the textbox is the localized name of the category shown to the user. |
|  |  | CategoryPageNum, Int[1]: The amount of pages in this category |  |
|  |  | PageID_xxx, Int[1]: The xxx ranges from 000 until CategoryPageNum. The value refers to the same page number used in PageTitle_xxx, which should be part of this category. |  |

### REG_la_size.arc

These archives actually contain the contents of a page in the manual. It contains the following files:

| File name | Description |
|---|---|
| `./blyt/Page_xxx_size_y.bclyt` | Contains the text and foreground images of page number xxx, part y and size size. |
| `./blyt/Page_xxx_size_bg.bclyt` | Contains all background images on the page. |
| `./blyt/Page_xxx_size_info.bclyt` | Could perhaps contain metadata from the manual editor? |

In the filenames, xxx should be replaced by the page number, starting from 000. size should be replaced by either "large" or "small". Finally, y should be replaced by the page part, starting from 0.

## System Transfer

System Transfer is functionality that was added with the 2.0.0-2 June 6/7 2011 system update, which allows you to transfer DSiWare, recorded audio from the Nintendo DSi Sound title, "internal memory" pictures, WFC configuration, from DSi to 3DS. On DSi this is done with the "Nintendo 3DS Transfer Tool" that is downloaded from DSi Shop, while on 3DS System Transfer is accessible in the System Settings. System Transfer can also be used to transfer 3DSWare to other 3DS systems.

### DSi System Transfer

With the DSiWare DSi->3DS transfer, savegames are not transferred. When transferring DSiWare, the DSi system transfer title will send a SOAP request to the DSi Shop server, this transfers the DSiWare license/ticket to the 3DS shop account. The DSi title will then delete the ticket from NAND. The 3DS will then download the ticket, tmd, and content immediately from shop/CDN.

The 3DS broadcasts beacons with Nintendo tag vendor `0009bf`. This includes the 3DS user-name, and possibly some consoleID? The DSi authenticates/associates with some binary SSID. The rest uses cleartext ntr/twl multi-cast communications, a lot of keep-alive frames are sent.

The DSi will then send its country code, username, and serial number to the 3DS, 3DS will send its country-code/username/serial# to DSi as well. The DSi sends a list of owned titles to the 3DS. The 3DS then seems to query the shop server via SOAP to check which titles may be transferred, it then replies to the DSi with a list of titles(of the titles which were sent to it) that can be transferred. When the user selects which title to transfer, DSi sends the banner of that title to the 3DS and many frames later the titleID.

When the DSi transfer tool and 3DS transfer tool startup, the DSi sends HTTPS SOAP requests to ecs.t.nintendowifi.net, ias.t.nintendowifi.net, and cas.t.nintendowifi.net. The 3DS sends HTTPS (mostly SOAP, unknown why the first one is used) requests to nus.c.nintendowifi.net, ecs.c.nintendowifi.net, and cas.c.nintendowifi.net. When entering the transfer DSiWare list menu, DSi requests from ecs* and cas*, 3DS does likewise. The 3DS system transfer will not allow you(likely server-side or so) to transfer etc at all unless you have the latest system update.

When DSi sends the title list, after the first 6 bytes of the 802.11 data payload, is the below header. Following the header is the list of titles.

| Offset | Length | Notes |
|---|---|---|
| `0x0` | `0x4` | Always zero? |
| `0x0` | `0x4` | ? |
| `0x8` | `0x4` | Total titles? |
| `0xc` | `0x1` | Filler |
| `0xd` | `0x48` | All `0xFF` bytes. |

3DS title list header:

| Offset | Length | Notes |
|---|---|---|
| `0x0` | `0x4` | ? |
| `0x4` | `0x4` | Usually zero? |
| `0x8` | `0x4` | ? |
| `0xc` | `0x4` | Total titles? |
| `0x10` | `0x4` | ? |
| `0x14` | `0x4` | ? |
| `0x18` | `0xf` | 3DS serial number |
| `0x27` | `0x11` | Bytes alternates between `0xbd` and `0xf7`: first byte is `0xbd`, second is `0xf7`, third is `0xbd` etc. |
| `0x28` | `0x8` | Unknown, ASCII 3DS ticket consoleID used with DSi Shop SOAPs for the DeviceId?(Unconfirmed) |
| `0x30` | `0x18` | Always zero? |

#### Title record from DSi and 3DS

Total record size is `0x128` bytes.

| Offset | Length | Notes |
|---|---|---|
| `0x0` | `0x8` | TitleID |
| `0x8` | `0x8` | Little-endian ticketID |
| `0x10` | `0x4` | Usually zero? |
| `0x14` | `0x4` | Usually one? |
| `0x18` | `0x4` | Some ID? |
| `0x1c` | `0x4` | Usually zero? |
| `0x20` | ? | Sometimes the title name is stored here? |

### 3DS System Transfer

3DS System Transfer is now available since 3.0.0-5. It seems to unlock out of region eShop on the source 3DS (tested on old, not tested on new). See also 3DS System transfer.

### System Save Data / Shared Extdata Transfer

During a system transfer, the source system transfers raw (DISA/DIFF) System Save Data and possible Shared NAND Extdata images (AES-128-CTR encrypted) to the destination system.

It appears that both the save data for the nim sysmodule and the Configuration Savegame are skipped during this process.

The source system first begins by using FS:StartDeviceMoveAsSource to generate a Device Move Context.

It then uses FS:EnumerateSystemSaveData to obtain a list of system save data IDs.

The source system then creates the encrypted, raw system save data / extdata dumps using System Savedata Transfer / Extdata Transfer / Shared Extdata Transfer.

The following encryption is used for these dumps:

- AES Keyslot `0x20` is used for the key.
- For the CTR, first, the random 16 bytes from the Device Move Context are hashed with SHA256.
- The SHA256 hash is updated using the UTF-16 path for the save data file (relative to `nand:/data/`), beginning with a / (and including a two-byte NULL termination).

Therefore the path would be UTF-16 `/sysdata/<lowercase, 8 character hex system save id>/00000000` and two additional NULL bytes.

For Shared Extdata, the path would similarly be `/extdata///<file path>` and two additional NULL bytes.

- The CTR is generated as follows: `ctr[i] = hash[i] ^ hash[i + 16]` for i from 0 to 16.

The entire DISA save image for each system save is encrypted.

On the destination system, FS:StartDeviceMoveAsDestination is called using the Device Move Context from the source console.

Similarly, System Savedata Transfer / Extdata Transfer / Shared Extdata Transfer is used to import the raw save images, though on the destination system, in the destination mode.

The encrypted save images are written directly to the destination system using the FS interface (and decrypted on the fly).

### See also

* Nintendo of Japan System Transfer page.

## System Font

During system boot, the system-font is loaded by NS to LINEAR-memory (in the original `0x14000000` vmem region) which always gets allocated at SYSTEM_memregion+0. Due to it being located there, all of this is GPU accessible. The BCFNT is loaded from the font title for the system region into that memory. During loading, the font-data is modified: the magic-num at fontdata+0 is changed from `CFNT` to `CFNU`, and all file offsets are converted to addresses in this allocated linearmem. Processes can get the sharedmem_handle+vaddr for mapping the sharedmem for this via APT:GetSharedFont.

With font-data title-version v0 for USA/EUR/JPN, the size of this entire sharedmem is `0x332000`-bytes.

Shared mem structure:

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x80` | Header |
| `0x80` | Font data size | The actual font data. |
| `0x80` + Font data size | `0x332000` - `0x80` - Font data size | This is leftover data from decompression operation. During the font loading process, compressed data is loaded to `sharedmem + 0x332000 - compressed_size_aligned_to_4`, and then is decompressed to `sharedmem + 0x80`. Compressed data at the end that doesn't get overwritten by decompressed data remains in the shared memory |

Header structure:

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x4` | Status. 1: loading system font 2: system font loaded 3: failed to load system font |
| `0x4` | `0x4` | Region. Indicates which system font archive is loaded 1: region JPN/EUR/USA (archive `0004009B00014002`) 2: region CHN (archive `0004009B00014102`) 3: region KOR (archive `0004009B00014202`) 4: region TWN (archive `0004009B00014302`) |
| `0x8` | `0x4` | Decompressed font data size. |
| `0xC` | `0x74` | Normally all-zero? |

### Unicode Private Use characters

Some of these characters are used for tutorial message boxes and notifications; they can also be generally used in Mii names, application titles, etc.

Most of these originated in the "icons" tab of the DS's standard software keyboard, and were extensively used in its firmware UI.

| U+ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | A | B | C | D | E | F |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E00x | A button | B button | X button | Y button | L button | R button | D-pad (unmarked) | DS alarm clock | Boxed emoticon :) | Boxed emoticon >( | Boxed emoticon :O | Boxed emoticon -_- | Sun | Cloud | Umbrella | Snowman |
| E01x | Negative boxed exclamation mark | Negative boxed question mark | Envelope | Cell phone | Thickly-boxed + (touch calibration mark) | Spades | Diamonds | Hearts | Flowers | Right arrow | Left arrow | Up arrow | Down arrow | Circled dot (like "your position" in smartphone maps) | Camera | Crossed-out square |
| E02x | Spinner up-left | Spinner up | Spinner up-right | Spinner right | Spinner down-right | Spinner down | Spinner down-left | Spinner left | Large cross | Boxed A (Pictochat room) | Boxed B (Pictochat room) | Boxed C (Pictochat room) | Boxed D (Pictochat room) | Negative boxed A (Automatic DS boot) | Negative boxed M (Manual DS boot) | Crossed-out square |
| E03x | "P" (Pictochat logo) | "I" (Pictochat logo) | "C" (Pictochat logo) | "T" (Pictochat logo) | "H" (Pictochat logo) | "A" (Pictochat logo) | Crossed-out square | Crossed-out square | Crossed-out square | Crossed-out square | Crossed-out square | Crossed-out square | Crossed-out square | Crossed-out square | Boxed negative X (small letter) | Boxed negative X (big bold letter) |
| E04x | Power button (Wiimote) | D-pad (Wiimote) | A button (Wiimote) | B button (Wiimote) | Home button (Wiimote) | Start button (Wiimote) | Select button (Wiimote) | 1 button (Wiimote) | 2 button (Wiimote) | Analog stick (Nunchuck) | C button (Nunchuck) | Z button (Nunchuck) | a button (Classic) | b button (Classic) | x button (Classic) | y button (Classic) |
| E05x | Left analog stick (Classic) | Right analog stick (Classic) | L button (Classic) | R button (Classic) | ZL button (Classic) | ZR button (Classic) | Return (keyboard symbol) | Space (keyboard symbol) | Wii pointer | Wii pointer "1" | Wii pointer "2" | Wii pointer "3" | Wii pointer "4" | Wii pointer dragging | Wii pointer dragging "1" | Wii pointer dragging "2" |
| E06x | Wii pointer dragging "3" | Wii pointer dragging "4" | Wii pointer panning | Wii pointer panning "1!" | Wii pointer panning "2" | Wii pointer panning "3" | Wii pointer panning "4" | Wii logo | Superscripr "er" | Superscript "re" | Superscript "e" | Negative boxed question mark | nothing | nothing | nothing | nothing |
| E07x | Boxed X | Boxed negative X (Close button) | Back | Home | Steps | Play coin | Video camera | Analog stick (3DS) | Power button (O3DS) | D-pad up | D-pad down | D-pad left | D-pad right | D-pad vertical | D-pad horizontal | nothing |

Table courtesy Wikibooks.

## Extended Banner

### Overview

The Extended Banner format is very simple. The Extended Banner is used to add text (and optionally an extra texture) to a given banner. It can also (optionally) be used to set an expiration date for a banner.

See here for how the extended-banners are loaded from extdata. The Home Menu extended-banner loading function will immediately return without loading anything if the programID is for System Settings.

#### SpotPass

When Home Menu loads extended-banners, it also attempts to load a "CBMD" banner via SpotPass service commands. Normally this CBMD banner doesn't exist in extended-banner extdata. This is broken with New3DS titles since Home Menu uses these BOSS commands with the New3DS bitmask in the programID set. The common and language-specific(when offset is non-zero) "CGFX" specified by the CBMD are decompressed and processed.

The "CGFX" sections in this CBMD are actually the exact same exbanners loaded from normal extdata. The exbanner data from SpotPass is stored to the same state as the extdata-exbanners. No CWAV is loaded from SpotPass data.

The exbanners from SpotPass must have a timestamp less than current_datetime, otherwise they won't be parsed. The timestamp for the banner is calculated with: `nintimestamp_mktime(out, exbanner->year, exbanner->month, exbanner->day, <hour=23>, <minute = 59>, , <millisecond = 999>);`

### Format

Extension: `.BIN`

| OFFSET | SIZE | DESCRIPTION |
|---|---|---|
| `0x000` | `0x002` | Texture width (if texture is used) |
| `0x002` | `0x002` | Texture height (if texture is used) |
| `0x004` | `0x002` | Texture colour format (if texture is used) |
| `0x006` | `0x004` | Year to expire |
| `0x00A` | `0x002` | Month to expire |
| `0x00C` | `0x002` | Day to expire |
| `0x00E` | `0x016` | Name of texture (if texture is used) |
| `0x024` | `0x200` | Plain text comment (255 character max) to be displayed in the banner on the HOME Menu |
| `0x224` | If used, this is where the extra texture is located, otherwise file ends. |  |

The date used for never-expiring exbanners varies, on retail like with Mii Maker this is December 31, 2099, where year is `0x833`, month is `0xC`, and day is `0x1F`. The expiration-timestamp is only used for SpotPass exbanners, not extdata-exbanners.

### Texture Colour Formats

| CODE | ENCODING |
|---|---|
| `0x00` | RGBA8 |
| `0x01` | RGB8 |
| `0x02` | RGBA5551 |
| `0x03` | RGBA565 |
| `0x04` | RGBA4 |
| `0x05` | LA8 |
| `0x06` | HILO8 |
| `0x07` | L8 |
| `0x08` | A8 |
| `0x09` | LA4 |
| `0x0A` | L4 |
| `0x0B` | A4 |
| `0x0C` | ETC1 |
| `0x0D` | ETC1A4 |

### Titles using extended banners

System:

* Mii Maker
* Face Raiders

## PNEL

PNEL is a file format that is used by Puzzle Swap of StreetPass Mii Plaza for loading additional puzzles to the 7 default ones. PNEL probably stands for Panel.

### File Format

#### Header

| Offset | Size | Description |
|---|---|---|
| `0x00` | `0x04` | Magic word "PNEL" |
| `0x04` | `0x04` | Magic word "0800". Probably last 4 digits of the japanese title ID. |
| `0x08` | `0x04` | Number of puzzles |
| `0x0C` | `0x04` | Unknown. Always `0x00000001` |
| `0x10` | `0x04` | CRC-32 over the `0x14` bytes of the header with this field being 0. |

After the header the first additional puzzle begins.

#### Puzzle Entry

| Offset | Size | Description |
|---|---|---|
| `0x00` | `0x04` | Order number. First puzzle is a 7 because 0-6 are the preinstalled puzzles |
| `0x04` | `0x04` | CRC-32 over the `0xC30` bytes of the puzzle entry with this field beeing 0. |
| `0x08` | `0x04` | Absolut offset of start of puzzle image |
| `0x0C` | `0x04` | Absolut offset of start of puzzle settings |
| `0x10` | `0x04` | Absolut offset of start of puzzle model/figure |
| `0x14` | `0x04` | Size of puzzle image |
| `0x18` | `0x04` | Size of puzzle settings |
| `0x1C` | `0x04` | Size of puzzle model/figure |
| `0x20` | `0x04` | CRC-32 over data of the puzzle image |
| `0x24` | `0x04` | CRC-32 over data of the puzzle settings |
| `0x28` | `0x04` | CRC-32 over data of the puzzle model/figure |
| `0x2C` | `0xC00` | Name of the puzzle in different languages |
| `0xC2C` | `0x01` | ID of number of puzzle pieces: 0 => 15 pieces; 1 => 24 pieces; 2 => 40 pieces; 3 => 540 pieces |
| `0xC2D` | `0x01` | Pink puzzle pieces |
| `0xC2E` | `0x02` | Unknown or Padding |

The data of the image, settings and model/figure are always padded at the end with `0x00` until size is divisible by 4 (4 byte alignment). These padding bytes are not part of the CRC-32 calculation.

For more information about the (pink) puzzle piece IDs see https://tcrf.net/StreetPass_Mii_Plaza#Unused_Pink_Puzzle_Piece_Formats

After all puzzle entries the data of the image of the first puzzle entry begins followed by settings data and then by the model data. Then the second puzzle image data begins followed by settings data and then by the model data. And so on...

As already mentioned every single data is 4 byte aligned.

#### Image Data

The image data is a 512x256 pixel image in a CGFX container.

#### Settings Data

Unknown format.

#### Model Data

The model data is in a CGFX container.

### Tools

* PanelData Extractor Extracts a PNEL file into its components.
* PanelData Builder Builds a PNEL file from components.

## CRR0

CRR files are used for attestation of relocatable modules. Each hash stored in the hash table is over the corresponding module's hash table.

CRR files must be stored under `romfs:/.crr/`. The end of the file is aligned to a `0x1000`-byte boundary with `0xCC` bytes.

### Structure

| Offset | Size | Description |
|---|---|---|
| `0x00` | `0x04` | Magic "CRR0" |
| `0x04` | `0x04` | Reserved |
| `0x08` | `0x04` | Next loaded CRR (must be zero in file, set by RO during loading) |
| `0x0C` | `0x04` | Previous loaded CRR (must be zero in file, set by RO during loading) |
| `0x10` | `0x04` | Debug Info Offset |
| `0x14` | `0x04` | Debug Info Size |
| `0x18` | `0x08` | Reserved |
| `0x20` | `0x04` | UniqueID Mask |
| `0x24` | `0x04` | UniqueID Pattern |
| `0x28` | `0x18` | Reserved |
| `0x40` | `0x100` | RSA-2048 modulo |
| `0x140` | `0x100` | RSA-2048 signature signed by Nintendo, starting at offset `0x20` with size `0x120` |
| `0x240` | `0x100` | RSA-2048 signature verified with the above modulo, over the data starting at `0x340` until hash table end |
| `0x340` | `0x04` | Process UniqueID<<8, from the ProgramID |
| `0x344` | `0x04` | Size of the whole CRR file |
| `0x348` | `0x08` | Reserved |
| `0x350` | `0x04` | Hash table Offset |
| `0x354` | `0x04` | Total hashes in the hash table |
| `0x358` | `0x04` | Offset to the plain region containing text tags, from the process NCCH |
| `0x35C` | `0x04` | Size of plain region |
| `0x360` | SHA-256 hash table |  |

### Debug Info

The debug info region starts with an header:

| Offset | Size | Description |
|---|---|---|
| `0x00` | `0x04` | Offset to a list of entries, one for each CRO module |
| `0x04` | `0x04` | Total number of entries |

The entries are ordered following the hash table, and are structured as such:

| Offset | Size | Description |
|---|---|---|
| `0x00` | `0x04` | Offset to a structure encoding the filename/path for a CRO |
| `0x04` | `0x04` | Unknown |

A CRO filename/path is structured as such:

| Offset | Size | Description |
|---|---|---|
| `0x00` | `0x04` | Offset to the filename/path data |
| `0x04` | `0x04` | Size (excluding null terminator, if any) |

These informations are then used for setting up a CRO debug info structure:

| Offset | Size | Description |
|---|---|---|
| `0x00` | `0x04` | Virtual address of the filename/path data |
| `0x04` | `0x04` | Size of filename/path + 1 |
| `0x08` | `0x04` | Mapping address of CRO |
| `0x0C` | `0x04` | Mapping address for the .data segment, if any |

The info structure is passed to svcBreak with reason = LOAD_CRO or UNLOAD_CRO.

## CTPK

CTPK - CTR Texture PacKage

CTPK is a container file for one or multiple textures that are in various formats readable by the 3ds system. Offsets are relative to the beginning of the header section unless specified.

### CTPK Header

| Offset | Length | Description |
|---|---|---|
| `0x0` | `0x4` | Magic "CTPK" |
| `0x4` | `0x2` | Version? |
| `0x6` | `0x2` | Number of Texture Entries |
| `0x8` | `0x4` | Texture Data section offset |
| `0xC` | `0x4` | Texture Data section size |
| `0x10` | `0x4` | Hash section offset |
| `0x14` | `0x4` | Conversion Info section offset |
| `0x18` | `0x8` | Padding |

### Texture Info Entry

The Header block is followed by a texture info entry for each texture in the container. This block is usually followed by the bitmap size arrays and then the file paths. `0x20` byte aligned.

| Offset | Length | Description |
|---|---|---|
| `0x0` | `0x4` | File path Offset |
| `0x4` | `0x4` | Texture Data Size |
| `0x8` | `0x4` | Texture Data Offset (Relative to texture data block offset) |
| `0xC` | `0x4` | Texture Format |
| `0x10` | `0x2` | Width |
| `0x12` | `0x2` | Height |
| `0x14` | `0x1` | Mip Level |
| `0x15` | `0x1` | Type (0: Cube Map, 1: 1D, 2: 2D) |
| `0x16` | `0x2` | Cube Map Related |
| `0x18` | `0x4` | Bitmap Size Array Offset (Relative to to this block) |
| `0x1C` | `0x4` | Unix Timestamp |

### Hash Block Entry

The texture info block is followed by a hash entry for each texture entry. `0x8` byte aligned.

| Offset | Length | Description |
|---|---|---|
| `0x0` | `0x4` | Crc32 of the file path |
| `0x4` | `0x4` | Index |

### Conversion Info Block Entry

The hash block is followed by a conversion info entry for each texture entry. `0x4` byte aligned.

| Offset | Length | Description |
|---|---|---|
| `0x0` | `0x1` | Texture Format |
| `0x1` | `0x1` | Unknown |
| `0x2` | `0x1` | Compressed |
| `0x3` | `0x1` | ETC1 Related (Quality?) |

### Texture Data Block

This block and all it's texture entries are `0x80` byte aligned.

### Texture Formats

| Value | Description |
|---|---|
| `0x0` | RGBA8888 |
| `0x1` | RGB888 |
| `0x2` | RGBA5551 |
| `0x3` | RGB565 |
| `0x4` | RGBA4444 |
| `0xC` | ETC1 |
| `0xD` | ETC1 + Alpha |

## CLAN format

CLAN (`.bclan`) is the layout animation format used on the 3DS. It stands for (Binary) CTR Layout Animation, and is similar to the RLAN format used on the Wii.

### Header

| Offset | Size | Type | Description |
|---|---|---|---|
| `0x00` | `0x4` | String | Signature (CLAN) |
| `0x04` | `0x2` | UInt16 | Byte Order Mark |
| `0x06` | `0x2` | UInt16 | Header Length |
| `0x08` | `0x4` | UInt32 | Revision |
| `0x0C` | `0x4` | UInt32 | File Size |
| `0x10` | `0x4` | UInt32 | Nr Sections |

### pat1 (Pattern 1)

| Offset | Size | Type | Description |
|---|---|---|---|
| `0x00` | `0x4` | String | Signature (pat1) |
| `0x04` | `0x4` | UInt32 | Section Size |
| `0x08` | `0x4` | UInt32 | Flags? |
| `0x0C` | `0x4` | UInt32 | ? |
| `0x10` | `0x4` | Int32 | ? |
| `0x14` | `0x4` | UInt32 | ? |
| `0x18` | `0x10` | String | Pattern name |

### pai1 (Pattern Instruction? 1)

| Offset | Size | Type | Description |
|---|---|---|---|
| `0x00` | `0x4` | String | Signature (pai1) |
| `0x04` | `0x4` | UInt32 | Section Size |
| `0x08` | `0x4` | UInt32 | ? |
| `0x0C` | `0x4` | UInt32 | Flags? |
| `0x10` | `0x4` | UInt32 | Nr entries? |
| `0x14` | `0x4` | UInt32 | Entries offset (relative to pai1) |

#### Instruction? entry

| Offset | Size | Type | Description |
|---|---|---|---|
| `0x00` | `0x14` | String | Target panel name |
| `0x14` | `0x4` | UInt32 | Flags? |
| `0x18` | `0x4` | UInt32 | Animation entry offset (relative to entry) |
| `0x1C` | `0x4` | UInt32 | ? (if flag bit 1 is set) |

#### Animation entry

| Offset | Size | Type | Description |
|---|---|---|---|
| `0x00` | `0x4` | String | Animation type |
| `0x04` | `0x1` | UInt8 | Nr of animations |
| `0x05` | `0x3` | UInt8[3] | Padding |
| ? | ? | ? | ? |

### See also

* http://wiki.tockdom.com/wiki/BRLAN
* http://wiibrew.org/wiki/Wii_Animations#Animations_.28.2A.brlan.29

## CBMD

CBMD - CTR Banner Model Data

This page describes the format used for banners' models. These are stored in `CXI ExeFS:/banner` and optionally in extdata exbanner. CBMD is a container file for CGFX blocks. This is used for banners of titles you see in the home menu. BNR used for the app banners in the CXI/exbanner is the same as CBMD with CWAV at the end.

### CBMD Header

| Offset | Length | Description |
|---|---|---|
| `0x0` | `0x4` | Magic "CBMD" |
| `0x4` | `0x4` | Zero |
| `0x8` | `0x4` | Offset for common CGFX |
| `0xc` | `0x34` | Optional offsets for region/language specific CGFX |
| `0x40` | `0x44` | Padding? |
| `0x84` | `0x4` | BCWAV offset |

The common CGFX is used if the CGFX offset for the system region/language is zero. Those optional offsets can be used in extdata exbanner, but separate CBMD banner files for each region/language can be used as well.

#### Indexes for CGFX offset array

| Index | Description |
|---|---|
| `0` | EUR-English |
| `1` | EUR-French |
| `2` | EUR-German |
| `3` | EUR-Italian |
| `4` | EUR-Spanish |
| `5` | EUR-Dutch |
| `6` | EUR-Portuguese |
| `7` | EUR-Russian |
| `8` | JPN-Japanese |
| `9` | USA-English |
| `10` | USA-French |
| `11` | USA-Spanish |
| `12` | USA-Portuguese |

### CGFX

CGFX are compressed using LZ11. For CXI banner CGFX, the decompressed size must be no larger than `0x80000`.

Graphics containers. Contains: 3D Models, Shaders, Objects, Materials, Textures, etc. See CGFX for more information.

### BCWAV

The included BCWAV total channels must be 2, and the length of the audio must be 3 seconds or less, otherwise the sound will play incorrectly (beeping/clicking) or the model may fail to load.

## CTXT

This page describes the structure of the `.ctx` files located at `nand:/title/<titlepath>/00000000.ctx`.

### Structure

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x10` | AESMAC over SHA256 of bytes `0x10..0x30` |
| `0x10` | `0x4` | Magic "CTXT" |
| `0x14` | `0x4` | Value 0 usually? |
| `0x18` | `0x4` | Value 1 usually? |
| `0x1C` | `0x4` | Value 0 usually? |
| `0x20` | `0x8` | TitleID |
| `0x28` | `0x4` | Unknown u32 |
| `0x2C` | `0x1D4` | All-zero |
| `0x200` | `0x10` | AES-MAC? |
| `0x210` | `0x8` | TitleID |
| `0x218` | `0x4` | contentID for contentindex0 |
| `0x21C` | `0x4` | Unknown u32 for contentindex0 |
| `0x220` | `0x8` | content-size for contentindex0 |
| `0x228` | `0x8` | Usually zero? |
| `0x230` | `0x3CC` | Usually `0xFF`? |
| `0x5FC` | `0x4` | This has the same value as the u32 at `0x28`. |

## Logo

This page describes the format of the file stored in `CXI ExeFS:/logo`.

The Logo contains distribution licensing Binary data. (Types: Nintendo, Licensed, Published, or Distributed) Additionally it could have no license (type None). System applications and applets that interact with the Home Menu are typically set to type 'none' as they don't display that information.

This file is a LZ11 compressed DARC. The last `0x20`-bytes of the decompressed data is a HMAC SHA256 hash over the actual DARC.

## RSF Files

RSF files are files with descriptive data used when outputting a CCI/CXI file. Specifying options such as title, save type, and so on are available.