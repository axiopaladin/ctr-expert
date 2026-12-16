# AMFile — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 10 command pages, 2500 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## AMFile:Close

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08080000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## AMFile:Control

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


## AMFile:Flush

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08090000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x08090040] |
| 1 | Result code |


## AMFile:GetAttributes

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08060000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x08060080] |
| 1 | Attributes |


## AMFile:GetSize

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08040000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |
| 2 | Filesize lower word |
| 3 | Filesize upper word |


## AMFile:OpenSubFile

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08010100] |
| 1-2 | u64, Offset |
| 3-4 | u64, Size |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x08010040] |
| 1 | Result code |
| 3 | Handle |


## AMFile:Read

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x080200C2] |
| 1 | File offset lower word |
| 2 | File offset upper word |
| 3 | Size |
| 4 | (Size<<4) \| 12 |
| 5 | Data ptr |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |
| 2 | Total read data |


## AMFile:SetAttributes

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08070040] |
| 1 | Attributes |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x08070040] |
| 1 | Result code |


## AMFile:SetSize

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08050080] |
| 1 | Filesize lower word |
| 2 | Filesize upper word |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |


## AMFile:Write

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08030102] |
| 1 | File offset lower word |
| 2 | File offset upper word |
| 3 | Size |
| 4 | Flush flags |
| 5 | (Size<<4) \| 10 |
| 6 | Data ptr |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |
| 2 | Total written data |
