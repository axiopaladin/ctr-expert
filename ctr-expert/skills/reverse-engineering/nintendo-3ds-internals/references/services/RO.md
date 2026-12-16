# RO — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 8 command pages, 4120 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## Aliases / redirects

- RO:LoadCROSymbols → RO:UnloadCRO
- RO:UnloadCCR → RO:UnloadCRR


## RO:Initialize

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000100C2] |
| 1 | CRS(usually from "romfs:/cro/static.crs") buffer pointer, in the process memory specified via the below handle. |
| 2 | CRS size |
| 3 | Process-memory address where the CRS will be mapped |
| 4 | Must be zero |
| 5 | KProcess handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## RO:LinkCRO

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00060042]] |
| 1 | Base address of the mapped CRO, in the process memory, originally passed to RO:LoadExeCRO. |
| 2 | Must be zero (translation descriptor) |
| 3 | KProcess handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## RO:LoadCRR

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00020082] |
| 1 | CRR buffer pointer, in the specified(with the below handle) process' memory. |
| 2 | CRR size |
| 3 | Must be zero |
| 4 | KProcess handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This loads a CRR for the RO module, only one CRR can be loaded at a time. Before RO verifies the input CRR, RO uses ControlProcessMemory to set the memory permissions of the input buffer in the process to R--. If verification of the CRR fails, the permissions are set to RW-.


## RO:LoadExeCRO

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000402C2] ([0x000902C2] for the new version) |
| 1 | Process-memory input CRO address(usually located on the process heap). |
| 2 | Process-memory address where the CRO will be mapped, starting at the CRO header(normally in the 0x00100000-0x04000000 range). |
| 3 | Total size of input CRO. |
| 4 | Process-memory buffer address to use for the CRO .data section, all CRO .data section addresses are automatically adjusted to use this address. |
| 5 | Usually zero? |
| 6 | .data section buffer size. |
| 7 | Process-memory buffer address to use for the CRO .bss section, all CRO .bss section addresses are automatically adjusted to use this address. |
| 8 | .bss section buffer size. |
| 9 | Register as auto-link module if non-zero. |
| 10 | Fix level. |
| 11 | Usually zero? |
| 12 | Must be zero (translation descriptor) |
| 13 | KProcess handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | CRO size after fixing |

# Description
This loads a CRO, and maps virtual memory for it with the required memory-permissions.


## RO:Shutdown

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00080042] |
| 1 | CRS buffer pointer originally used with RO:Initialize, in the process memory specified via the below handle. |
| 2 | Must be zero |
| 3 | KProcess handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## RO:UnlinkCRO

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00070042]] |
| 1 | Base address of the mapped CRO, in the process memory, originally passed to RO:LoadExeCRO. |
| 2 | Must be zero (translation descriptor) |
| 3 | KProcess handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## RO:UnloadCRO

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000500C2] |
| 1 | Base address of the mapped CRO, in the process memory, originally passed to RO:LoadExeCRO. |
| 2 | Unknown, usually zero? |
| 3 | Original address where the CRO was first located in process memory(such as the process heap), also passed to RO:LoadExeCRO. |
| 4 | Must be zero |
| 5 | KProcess handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This function patches the CRO binary in memory. It sets up imported symbols (functions+data) according to Import Table(s).


## RO:UnloadCRR

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00030042] |
| 1 | CRR buffer pointer, in the specified(with the below handle) process' memory. |
| 2 | Must be zero |
| 3 | KProcess handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
