# CfgNor — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 8 command pages, 1864 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## CfgNor:Initialize

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00010040] |
| 1 | Unknown u8, this is usually value 1. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This command must be used after obtaining the service handle, before using other CfgNor service commands.


## CfgNor:ReadData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00050082] |
| 1 | Offset |
| 2 | Size |
| 3 | (Size<<4) \| 12 |
| 4 | Output buffer ptr |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CfgNor:ReadDataOther

# Request

- Header code [0x000F0082]
- Offset
- Size
- mapped buffer descriptor ( bytes) + pointer word: Output buffer ptr

# Response

- Header code
- Result code


## CfgNor:ReadIdentification

# Request

- Header code [0x00090000]

# Response

- Header code
- Result code
- Output

# Description
This writes 0x1-bytes to SPI for command 0x9F(RDID), then reads 2-bytes of output which are then copied to cmdreply[2].


## CfgNor:ReadStatusRegister

# Request

- Header code [0x000E0000]

# Response

- Header code
- Result code
- Output

# Description
This writes 0x1-byte to SPI for command 0x05(RDSR), then reads 0x1-byte of output which are then copied to cmdreply[2].


## CfgNor:Shutdown

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00020000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This command must be used before closing the service handle.


## CfgNor:WriteData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00060082] |
| 1 | Offset |
| 2 | Size |
| 3 | (Size<<4) \| 10 |
| 4 | Input buffer ptr |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CfgNor:WriteDataOther

# Request

- Header code [0x00100082]
- Offset
- Size
- mapped buffer descriptor ( bytes) + pointer word: Input buffer ptr

# Response

- Header code
- Result code
