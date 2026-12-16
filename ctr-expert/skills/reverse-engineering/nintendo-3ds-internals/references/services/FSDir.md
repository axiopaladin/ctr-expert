# FSDir — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 6 command pages, 1844 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## FSDir:Close

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08020000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FSDir:Control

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
This allows performing extra actions on directories.

# Action

| Value | Description | Input | Output |
|---|---|---|---|
| 0 | ? | ? | ? |


## FSDir:Dummy1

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


## FSDir:GetPriority

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08040000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Priority |


## FSDir:Read

# Request

  Header: Cmd=0x0801, Param=1, Xlat=2
- Entry Count
- mapped buffer descriptor ((Entry Count × 0x228) bytes) + pointer word: Entry Output Pointer

# Response

  Header: Cmd=0x0801, Param=2, Xlat=0
- Result code
- Actual Entry Count


## FSDir:SetPriority

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08030040] |
| 1 | Priority |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
