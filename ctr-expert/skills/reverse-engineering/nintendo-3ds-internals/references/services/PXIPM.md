# PXIPM — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 3 command pages, 884 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## Aliases / redirects

- PXIPM:LoadTitle → PXIPM:RegisterProgram


## PXIPM:GetProgramInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00010082] |
| 1-2 | u64, Program Handle |
| 3 | (0x400 << 8) \| 0x4 |
| 4 | u8* outBuffer (size = 0x400) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This retrieves the System Control Info and Access Control Info of a program, writing them to the output buffer.


## PXIPM:RegisterProgram

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00020200] |
| 1-4 | Program Info for the title |
| 5-8 | Program Info for an update title |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-3 | u64, Program Handle |


## PXIPM:UnregisterProgram

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00030080] |
| 1-2 | u64, Program Handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
