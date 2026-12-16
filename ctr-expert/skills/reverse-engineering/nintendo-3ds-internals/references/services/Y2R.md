# Y2R — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 45 command pages, 9745 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## Aliases / redirects

- Y2R:GetConversionParams → Y2R:GetPackageParameter
- Y2R:SetConversionParams → Y2R:SetPackageParameter
- Y2R:SetSendingYUYV → Y2R:SetSendingYuv


## Y2R:DriverFinalize

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002C0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## Y2R:DriverInitialize

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002B0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## Y2R:GetAlpha

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00230000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | s16, Alpha |


## Y2R:GetBlockAlignment

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00080000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | BlockAlignment |


## Y2R:GetCoefficientParams

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001F0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-5 | CoefficientParams |


## Y2R:GetDitheringWeightParams

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00250000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-9 | DitheringWeightParams |


## Y2R:GetInputFormat

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00020000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | InputFormat |


## Y2R:GetInputLines

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001D0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | s16, Lines |


## Y2R:GetInputLineWidth

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001B0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | s16, Line Width |


## Y2R:GetOutputFormat

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00040000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | OutputFormat |


## Y2R:GetPackageParameter

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002D0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-4 | PackageParameter |


## Y2R:GetRotation

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00060000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Rotation |


## Y2R:GetSpacialDithering

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000A0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8, 0 = Disabled, 1 = Enabled |


## Y2R:GetStandardCoefficientParams

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00210040] |
| 1 | StandardCoefficient |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-5 | CoefficientParams |


## Y2R:GetTemporalDithering

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000C0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8, 0 = Disabled, 1 = Enabled |


## Y2R:GetTransferEndEvent

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000F0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 3 | Event Handle |


## Y2R:GetTransferEndInterrupt

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000E0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8, 0 = Disabled, 1 = Enabled |


## Y2R:IsBusyConversion

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00280000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8, 0 = Not Busy, 1 = Busy |


## Y2R:IsFinishedReceiving

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00190000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8, 0 = Not Finished, 1 = Finished |


## Y2R:IsFinishedSendingU

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00160000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8, 0 = Not Finished, 1 = Finished |


## Y2R:IsFinishedSendingV

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00170000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8, 0 = Not Finished, 1 = Finished |


## Y2R:IsFinishedSendingY

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00150000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8, 0 = Not Finished, 1 = Finished |


## Y2R:IsFinishedSendingYuv

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00140000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8, 0 = Not Finished, 1 = Finished |


## Y2R:PingProcess

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002A0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8, Connected Number |


## Y2R:SetAlpha

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00220040] |
| 1 | s16, Alpha |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## Y2R:SetBlockAlignment

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00070040] |
| 1 | BlockAlignment |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## Y2R:SetCoefficientParams

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001E0100] |
| 1-4 | CoefficientParams |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## Y2R:SetDitheringWeightParams

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00240200] |
| 1-8 | DitheringWeightParams |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## Y2R:SetInputFormat

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00010040] |
| 1 | InputFormat |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## Y2R:SetInputLines

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001C0040] |
| 1 | s16, Lines |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## Y2R:SetInputLineWidth

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001A0040] |
| 1 | s16, Line Width |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## Y2R:SetOutputFormat

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00030040] |
| 1 | OutputFormat |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## Y2R:SetPackageParameter

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002901C0] |
| 1-3 | PackageParameter |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## Y2R:SetReceiving

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00180102] |
| 1 | Destination Pointer |
| 2 | Size |
| 3 | s16, Transfer Unit |
| 4 | s16, Transfer Stride |
| 5 | 0x0 |
| 6 | Destination Process Handle (usually 0xFFFF8001) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## Y2R:SetRotation

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00050040] |
| 1 | Rotation |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## Y2R:SetSendingU

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00110102] |
| 1 | Source U-component Buffer |
| 2 | Buffer Size |
| 3 | s16, Transfer Unit |
| 4 | s16, Transfer Stride |
| 5 | 0x0 |
| 6 | Source Process Handle (usually 0xFFFF8001) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## Y2R:SetSendingV

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00120102] |
| 1 | Source V-component Buffer |
| 2 | Buffer Size |
| 3 | s16, Transfer Unit |
| 4 | s16, Transfer Stride |
| 5 | 0x0 |
| 6 | Source Process Handle (usually 0xFFFF8001) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## Y2R:SetSendingY

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00100102] |
| 1 | Source Y-component Buffer |
| 2 | Buffer Size |
| 3 | s16, Transfer Unit |
| 4 | s16, Transfer Stride |
| 5 | 0x0 |
| 6 | Source Process Handle (usually 0xFFFF8001) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## Y2R:SetSendingYuv

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00130102] |
| 1 | Source YUV Buffer |
| 2 | Buffer Size |
| 3 | s16, Transfer Unit |
| 4 | s16, Transfer Stride |
| 5 | 0x0 |
| 6 | Source Process Handle (usually 0xFFFF8001) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## Y2R:SetSpacialDithering

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00090040] |
| 1 | u8, 0 = Disable, 1 = Enable |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## Y2R:SetStandardCoefficient

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00200040] |
| 1 | StandardCoefficient |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## Y2R:SetTemporalDithering

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000B0040] |
| 1 | u8, 0 = Disable, 1 = Enable |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## Y2R:SetTransferEndInterrupt

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000D0040] |
| 1 | u8, 0 = Disable, 1 = Enable |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## Y2R:StartConversion

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00260000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## Y2R:StopConversion

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00270000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
