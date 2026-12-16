# FSFile — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 15 command pages, 4210 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## FSFile:Close

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08080000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FSFile:Control

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x040100C4] |
| 1 | Action |
| 2 | Input Size |
| 3 | Output Size |
| 4 | (inputSize << 4) \| 0xA |
| 5 | void* Input |
| 6 | (outputSize << 4) \| 0xC |
| 7 | void* Output |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This allows performing extra actions on files.

# Action

| Value | Description | Input | Output |
|---|---|---|---|
| 0 | ? | ? | ? |


## FSFile:Dummy1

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


## FSFile:Flush

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08090000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FSFile:GetAttributes

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08060000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Attributes |


## FSFile:GetAvailable

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x0C010100] |
| 1-2 | u64, File Offset |
| 3-4 | u64, Size |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-3 | u64, Number of available bytes |

# Description
Gets the number of available bytes to read from an offset, up to the provided size value. Internally, this loops calling FSFile:Read until either the provided size value or the end of the file is reached.


## FSFile:GetPriority

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x080B0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Priority |


## FSFile:GetSize

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08040000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-3 | u64, File Size |


## FSFile:OpenLinkFile

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x080C0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 3 | Handle |

# Description
Opens a clone of a file handle.


## FSFile:OpenSubFile

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08010100] |
| 1-2 | u64, Offset |
| 3-4 | u64, Size |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 3 | Handle |

# Description
Opens a file handle pointing to the specified number of bytes at the specified offset of a file.


## FSFile:Read

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x080200C2] |
| 1-2 | u64, File Offset |
| 3 | Size |
| 4 | (Size << 4) \| 0xC |
| 5 | Data Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Total read data |


## FSFile:SetAttributes

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08070040] |
| 1 | Attributes |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FSFile:SetPriority

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x080A0040] |
| 1 | Priority |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FSFile:SetSize

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08050080] |
| 1-2 | u64, File Size |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FSFile:Write

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08030102] |
| 1-2 | u64, File Offset |
| 3 | Size |
| 4 | WriteOption |
| 5 | (Size << 4) \| 0xA |
| 6 | Data Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Total written data |
