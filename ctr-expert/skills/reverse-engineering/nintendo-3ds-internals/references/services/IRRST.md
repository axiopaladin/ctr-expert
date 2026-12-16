# IRRST — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 3 command pages, 929 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## IRRST:GetHandles

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00010000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00010043] |
| 1 | Result code |
| 2 | 0x4000000, translate-header used by ARM11-kernel. |
| 3 | Output shared-memory handle. |
| 4 | Output event handle. |


## IRRST:Initialize

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00020080] |
| 1 | u32, HID data update period in ms. only values in range [10, 21] are allowed. |
| 2 | u8, if the value is non-zero, raw C-stick axis data without calibration will be written to IRRST Shared Memory, and won't generate C-stick PAD state. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00020040] |
| 1 | Result code |


## IRRST:Shutdown

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00030000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00030040] |
| 1 | Result code |
