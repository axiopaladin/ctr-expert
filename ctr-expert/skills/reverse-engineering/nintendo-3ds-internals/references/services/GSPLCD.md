# GSPLCD — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 20 command pages, 6020 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## Aliases / redirects

- GSPLCD:DisableAdaptiveBacklight → GSPLCD:DisableABL
- GSPLCD:EnableAdaptiveBacklight → GSPLCD:EnableABL
- GSPLCD:SetAdaptiveArea → GSPLCD:SetABLArea


## GSPLCD:DisableABL

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00020040] |
| 1 | Screen (1 = top, 2 = bottom, 3 = both) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## GSPLCD:EnableABL

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00010040] |
| 1 | Screen (1 = top, 2 = bottom, 3 = both) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## GSPLCD:GetBrightness

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00150040] |
| 1 | Screen index (top = 1, bottom = 2) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Screen brightness |

# Description
Gets the current brightness of the given screen. Screen brightness values can range between 0x10 and 0xAC, inclusively.


## GSPLCD:GetPowerState

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000E0040] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Power state (u8) |

# Power state flags

| Bit | Description |
|---|---|
| 0 | Top backlight on |
| 1 | Bottom backlight on |
| 2 | LC panel on |
| 3 | Operation in progress |
| 7 | Fatal error |

# Description
Read LCD power state. If set, the fatal error bit halts any successive power operation; the result code tells the cause of the error.


## GSPLCD:GetVendor

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00140000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8, vendor identifier |

# Description
Gets the vendors of the screens, and returns it encoded in an u8. The least significant half of the number contain the bottom screen vendor identifier number, the most significant half of the number contains the top screen vendor identifier number.


## GSPLCD:PowerOffAllBacklights

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00100000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## GSPLCD:PowerOffBacklight

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00120040] |
| 1 | Screen (1 = top, 2 = bottom, 3 = both) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## GSPLCD:PowerOnAllBacklights

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000F0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## GSPLCD:PowerOnBacklight

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00110040] |
| 1 | Screen (1 = top, 2 = bottom, 3 = both) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## GSPLCD:ReloadConfig

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000C0040] |
| 1 | Screen index (top = 1, bottom = 2) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Reload LCD configuration from the Cfg NAND savegame.


## GSPLCD:RestoreConfig

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000D0040] |
| 1 | Screen index (top = 1, bottom = 2) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Restore LCD configuration from GSP memory.


## GSPLCD:SetABLArea

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00050140] |
| 1 | Screen (1 = top, 2 = bottom, 3 = both) |
| 2 | X offset |
| 3 | Width |
| 4 | Y offset |
| 5 | Height |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Sets the area for ABL.


## GSPLCD:SetBrightness

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000B0080] |
| 1 | Screen index (top = 1, bottom = 2) |
| 2 | Brightness level (1 - 5) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Sets the brightness of the given screen. The function will automatically cap the brightness level between 1 and 5, inclusive. This function behaves exactly like the brightness selector in the Home Menu, except that the brightness switch on the Home Menu remains at the same position regardless of the actual brightness level.


## GSPLCD:SetBrightnessRaw

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000A0080] |
| 1 | Screen index (top = 1, bottom = 2) |
| 2 | Brightness level (0x10 - 0xAC) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Sets the brightness of the given screen. The function will automatically cap the brightness level between 0x10 and 0xAC, inclusive.


## GSPLCD:SetDitherMode

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000800C0] |
| 1 | Screen (1 = top, 2 = bottom, 3 = both) |
| 2 | ? (bool) |
| 3 | ? (bool) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## GSPLCD:SetDitherParams

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00090140] |
| 1 | Screen (1 = top, 2 = bottom, 3 = both) |
| 2 | ? |
| 3 | ? |
| 4 | ? |
| 5 | ? |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## GSPLCD:SetInertia

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00070080] |
| 1 | Screen (1 = top, 2 = bottom, 3 = both) |
| 2 | Inertia |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## GSPLCD:SetLedForceOff

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00130040] |
| 1 | u8 state: 0 = 3D LED enable, 1 = 3D LED disable. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This command sets 3D_LEDSTATE to the input state value.


## GSPLCD:SetRSLut

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00030080] |
| 1 | Screen (1 = top, 2 = bottom, 3 = both) |
| 2 | Level (0-5) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## GSPLCD:SetRSParams

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000400C0] |
| 1 | Screen (1 = top, 2 = bottom, 3 = both) |
| 2 | Min |
| 3 | Max |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
