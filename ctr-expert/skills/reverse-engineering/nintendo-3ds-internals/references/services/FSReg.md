# FSReg — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 7 command pages, 2387 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## FSReg:CheckHostLoadId

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04060080] |
| 1-2 | u64, Program Handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FSReg:Dummy1

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000100C6] |
| 1 | Buffer1 Size |
| 2 | Buffer2 Size |
| 3 | Buffer3 Size |
| 4 | (buffer1Size << 14) \| 0x2 |
| 5 | void* Buffer1 |
| 6 | (buffer2Size << 14) \| 0x402 |
| 7 | void* Buffer2 |
| 8 | (buffer3Size << 14) \| 0x802 |
| 9 | void* Buffer3 |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This command does nothing. If all three buffers are of size 0, this will return 0xE0C046F8, otherwise it will return 0xD9001830.


## FSReg:GetProgramInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x040300C0] |
| 1 | Entry Count |
| 2-3 | u64, Program Handle |

The following is located 0x100-bytes after the beginning of the above command buffer:

| Index Word | Description |
|---|---|
| 0 | ((entryCount << 10) << 14) \| 2 |
| 1 | u8* outBuffer (size = 0x400 * entryCount) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This retrieves the System Control Info and Access Control Info of a program, writing them to the output buffer.


## FSReg:LoadProgram

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04040100] |
| 1-4 | Program Info |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-3 | u64, Program Handle |


## FSReg:Register

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x040103C0] |
| 1 | Process ID to register |
| 2-3 | u64, Program Handle |
| 4-7 | Program Info |
| 8-15 | Storage Information |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Register a process for filesystem use.


## FSReg:UnloadProgram

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04050080] |
| 1-2 | u64, Program Handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FSReg:Unregister

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04020040] |
| 1 | Process ID of program to unregister |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Unregister a process registered with FSReg:Register
