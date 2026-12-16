# CfgS — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 7 command pages, 3125 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## CfgS:ClearParentalControls

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x040F0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This clears the parental controls option found in Settings. Although the parental controls are cleared, the secret answer and pin code are not cleared from config block 0x00100001. However the email stored in config block 0x000C0002 is cleared.


## CfgS:GetConfigInfoBlk2

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00010082] |
| 1 | Size |
| 2 | BlkID |
| 3 | (Size<<4) \| 12 |
| 4 | Output data pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This loads data from the Cfg NAND savegame, with the ConfigInfoBlk flag 0x2 set. The above input size field must match the size field for the corresponding block entry.


## CfgS:GetConfigInfoBlk8

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04010082] ("cfg:i": 0x04010082 / 0x08010082) |
| 1 | Size |
| 2 | BlkID |
| 3 | (Size<<4) \| 12 |
| 4 | Output data pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This loads data from the Cfg NAND savegame, with the block flag 0x8 set. The above input size field must match the size field for the corresponding block entry.


## CfgS:GetLocalFriendCodeSeed

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04050000] (Alternate header-code for CfgI: 0x08100000) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | LocalFriendCodeSeed lower word |
| 3 | LocalFriendCodeSeed upper word |

# Description
This returns the u64 stored in LocalFriendCodeSeed from the already-loaded buffer, at offset 0x108.


## CfgS:SecureInfoGetByte101

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04070000] (Alternate header for "cfg:i": 0x08170000) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8 value loaded from SecureInfo offset 0x101, from the already-loaded SecureInfo buffer. |


## CfgS:SecureInfoGetSerialNo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04080042] (Alternate header for "cfg:i": 0x08180042) |
| 1 | Size, this is normally 0xF. Cfg module only uses this for the output buffer "12 \| (Size<<4)" field. |
| 2 | 12 \| (Size<<4) |
| 3 | Buffer for the 0xF-byte SecureInfo serial number, from the already-loaded SecureInfo buffer. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | 12 \| (Size<<4) |
| 3 | Buffer |


## CfgS:SetConfigInfoBlk4

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04020082] ("cfg:i": 0x04020082 / 0x08020082) |
| 1 | BlkID |
| 2 | Size |
| 3 | (Size<<4) \| 10 |
| 4 | Input data pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This writes data to the Cfg savegame buffer in memory, the specified block must have flags bitmask 0x4 set. The above input size field must match the size field for the corresponding block entry. This only writes to the buffer in memory, the NAND savegame is not updated.
