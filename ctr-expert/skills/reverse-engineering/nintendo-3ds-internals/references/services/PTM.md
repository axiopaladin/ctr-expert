# PTM — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 9 command pages, 2869 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## PTM:CheckNew3DS

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x040A0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8 output: 0 = Old3DS, 1 = New3DS. |

# Description
This command was added with 8.0.0-18.

With the original 3DS PTM module, hard-coded value 0 is written to the output. With the New_3DS PTM module, hard-coded value 1 is written to the output.


## PTM:GetAdapterState

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00050000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8 output: 0 = not connected, 1 = connected. |

# Description
Similar to PTM:GetBatteryChargeState, but when the battery is already fully charged with the adapter still connected, this function returns 1, while PTM:GetBatteryChargeState returns 0.


## PTM:GetBatteryChargeState

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00080000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8 output: 0 = not charging, 1 = charging. |


## PTM:GetBatteryLevel

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00070000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8 output |

# Output Values

These values are only reliable when no external power is connected.

| Value | State of charge |
|---|---|
| 5 | 100~61% (4 blue bars) |
| 4 | 60~31% (3 blue bars) |
| 3 | 30~11% (2 blue bars) |
| 2 | 10~6% (1 red bar) |
| 1 | 5~1% (1 red bar & notification LED both blink) |
| 0 | 0% (system shutdown) |


## PTM:GetPedometerState

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00090000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8 output: 0 = not counting steps, 1 = counting steps. |


## PTM:GetPlayHistory

# Request

- Header code [0x08070082]
- Entry offset
- Total entries
- mapped buffer descriptor ( bytes) + pointer word: Destination pointer

# Response

- Header code
- Result code
- u32, unknown.

# Description
Returns the PTM PlayHistory.


## PTM:GetShellState

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00060000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8 output: 0 = closed, 1 = open (not tested on 2DS). |


## PTM:GetTotalStepCount

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000C0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Step count |

# Description
This returns the total steps taken with this system, this value is displayed in the Activity Log application as "Steps Taken".


## PTM:ShutdownAsync

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x040700C0] |
| 1 | 0 ? |
| 2-3 | u64 timeout value in nanoseconds |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
