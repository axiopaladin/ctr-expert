# HID — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 8 command pages, 2583 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## Aliases / redirects

- HID:GetInfo → HID:GetIPCHandles


## HID:DisableAccelerometer

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00120000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## HID:DisableGyroscopeLow

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00140000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## HID:EnableAccelerometer

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00110000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |


## HID:EnableGyroscopeLow

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00130000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |


## HID:GetGyroscopeLowCalibrateParam

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00160000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-6 | GyroscopeLowCalibrateParam |

# GyroscopeLowCalibrateParam

| Offset | Size | Description |
|---|---|---|
| 0x0 | 0x2 | s16 x zero point? |
| 0x2 | 0x2 | s16 x positive unit point? |
| 0x4 | 0x2 | s16 x negative unit point? |
| 0x6 | 0x2 | s16 z zero point? |
| 0x8 | 0x2 | s16 z positive unit point? |
| 0xA | 0x2 | s16 z negative unit point? |
| 0xC | 0x2 | s16 y zero point? |
| 0xE | 0x2 | s16 y positive unit point? |
| 0x10 | 0x2 | s16 y negative unit point? |


## HID:GetGyroscopeLowRawToDpsCoefficient

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00150000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |
| 2 | float (32 Bit) |


## HID:GetIPCHandles

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000A0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Translation descriptor: 0x14000000 |
| 3 | Shared memory handle |
| 4 | Event handle signaled by HID-module, when the sharedmem+0(PAD/circle-pad)/+0xA8(touch-screen) region was updated. |
| 5 | Event handle signaled by HID-module, when the sharedmem+0(PAD/circle-pad)/+0xA8(touch-screen) region was updated. |
| 6 | Event handle signaled by HID-module, when the sharedmem accelerometer state was updated. |
| 7 | Event handle signaled by HID-module, when the sharedmem gyroscope state was updated. |
| 8 | Event handle signaled by HID-module, when the sharedmem DebugPad state was updated. |


## HID:GetSoundVolume

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00170000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8 output value, see here. |

# Description
This is an interface for MCUHID:GetSoundVolume.
