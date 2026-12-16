# LOADER — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 4 command pages, 1946 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## Aliases / redirects

- LOADER:GetExheader → LOADER:GetProgramInfo


## LOADER:GetProgramInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00040080] |
| 1-2 | u64, Program Handle |

The following is located 0x100-bytes after the beginning of the above command buffer:

| Index Word | Description |
|---|---|
| 0 | (0x400 << 14) \| 2 |
| 1 | u8* outBuffer (size = 0x400) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This retrieves the System Control Info and Access Control Info of a program, writing them to the output buffer.


## LOADER:LoadProcess

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00010080] |
| 1-2 | u64, Program Handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 3 | KProcess handle |

# Description
This maps 0x10000000 and reads ExeFS:/.code there, then decompresses it if needed. It uses the exheader information to find how many pages to allocate for each section (text,rodata,data). The way the allocation works is that it rounds each size field to the nearest page and then assumes that the decompressed ExeFS:/.code fits each section to the rounded size (NOT the size specified in the exheader if that size is not page aligned!). This is different from how the sysmodules (fs,loader,etc) are loaded. The size field for those modules are actually used as-specified. This then uses svcCreateCodeSet and then svcCreateProcess. Once finished this writes the KProcess handle to cmdreply[3].


## LOADER:RegisterProgram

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


## LOADER:UnregisterProgram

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
