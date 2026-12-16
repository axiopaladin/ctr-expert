# MICU — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 13 command pages, 3840 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## Aliases / redirects

- MICU:GetBias → MICU:GetPower
- MICU:Initialize → MICU:StartSampling
- MICU:SetBias → MICU:SetPower


## MICU:AdjustSampling

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00040040] |
| 1 | u8, SampleRate |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## MICU:GetClamp

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000E0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8, clamp (0 = don't clamp, non-zero = clamp) |


## MICU:GetEventHandle

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00070000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 3 | Event handle |

# Description
This event is signaled by MIC-module when more audio-data is available in shared-mem.


## MICU:GetGain

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00090000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8, gain |

# Description
This is a wrapper for CDCMIC command 0x00020000.


## MICU:GetPower

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000B0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8, power (0 = off, 1 = on) |

# Description
This is a wrapper for CDCMIC command 0x00040000.


## MICU:IsSampling

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00060000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8, 0 = not sampling, non-zero = sampling |


## MICU:SetAllowShellClosed

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000F0040] |
| 1 | u8, sampling allowed while shell closed (0 = disallow, non-zero = allow) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This sets whether sampling is allowed while the 3DS shell is closed. If sampling is disallowed, calls to StartSampling while the shell is closed will return result code 0xC9408C01.


## MICU:SetClamp

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000D0040] |
| 1 | u8, clamp (0 = don't clamp, non-zero = clamp) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## MICU:SetGain

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00080040] |
| 1 | u8, gain |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is a wrapper for CDCMIC command 0x00010040.


## MICU:SetIirFilterMic

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000C0042] |
| 1 | Size |
| 2 | (Size << 4) \| 0xA |
| 3 | Pointer to IIR Filter Data |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is a wrapper for CDCMIC command 0x00050042.


## MICU:SetPower

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000A0040] |
| 1 | u8, power (0 = off, 1 = on) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is a wrapper for CDCMIC command 0x00030040. When recording is disabled with this, MIC-module writes value 0xFFFF to the output audio sample data in shared-mem, since that's what the MIC hardware returns here.


## MICU:StartSampling

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00030140] |
| 1 | u8, Encoding |
| 2 | u8, SampleRate |
| 3 | u32, base offset for audio data in sharedmem (Normally zero). |
| 4 | u32, size of the audio data in sharedmem (Normally sharedmem_size-4, since the base offset is normally 0 and offset-field is at sharedmem_size-4). |
| 5 | u8, loop at end of buffer (0 = stop, non-zero = loop). |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## MICU:StopSampling

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00050000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
