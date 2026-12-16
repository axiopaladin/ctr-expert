# CAMU — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 62 command pages, 14874 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## CAMU:Activate

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00130040] |
| 1 | CameraSelect |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:ClearBuffer

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00040040] |
| 1 | Port |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:DriverFinalize

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x003A0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:DriverInitialize

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00390000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:FlipImage

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001D00C0] |
| 1 | CameraSelect |
| 2 | Flip |
| 3 | Context |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:GetActivatedCamera

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x003B0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | CameraSelect |


## CAMU:GetBufferErrorInterruptEvent

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00060040] |
| 1 | Port |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Copy handle descriptor (0x0) |
| 3 | Event Handle |


## CAMU:GetImageQualityCalibrationData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00320000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-7 | ImageQualityCalibrationData |


## CAMU:GetLatestVsyncTiming

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002A0080] |
| 1 | Port |
| 2 | Number of Past Timings |

The following is located 0x100-bytes after the beginning of the above command buffer:

| Index Word | Description |
|---|---|
| 0 | ((PastTimings * 8) << 14) \| 2 |
| 1 | s64* TimingsOutput |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:GetMaxBytes

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000D0080] |
| 1 | s16, Width |
| 2 | s16, Height |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Max Bytes |


## CAMU:GetMaxLines

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000A0080] |
| 1 | s16, Width |
| 2 | s16, Height |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | s16, Max Lines |


## CAMU:GetSleepCamera

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x003C0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | CameraSelect |


## CAMU:GetStereoCameraCalibrationData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002B0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-17 | StereoCameraCalibrationData |


## CAMU:GetSuitableY2rStandardCoefficient

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00360000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | StandardCoefficient |


## CAMU:GetTransferBytes

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000C0040] |
| 1 | Port |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Bytes |


## CAMU:GetTrimmingParams

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00110040] |
| 1 | Port |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | s16, X Start |
| 3 | s16, Y Start |
| 4 | s16, X End |
| 5 | s16, Y End |


## CAMU:GetVsyncInterruptEvent

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00050040] |
| 1 | Port |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Copy handle descriptor (0x0) |
| 3 | Event Handle |


## CAMU:IsAutoExposure

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001A0040] |
| 1 | CameraSelect |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8, 0 = Disabled, 1 = Enabled |


## CAMU:IsAutoWhiteBalance

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001C0040] |
| 1 | CameraSelect |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8, 0 = Disabled, 1 = Enabled |


## CAMU:IsBusy

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00030040] |
| 1 | Port |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8, 0 = Not Busy, 1 = Busy |


## CAMU:IsFinishedReceiving

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00080040] |
| 1 | Port |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8, 0 = Not Finished, 1 = Finished |


## CAMU:IsTrimming

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000F0040] |
| 1 | Port |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8, 0 = Not Trimming, 1 = Trimming |


## CAMU:PlayShutterSound

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00380040] |
| 1 | ShutterSoundType |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:PlayShutterSoundWithWave

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00370202] |
| 1 | Size |
| 2-5 | ChannelParam |
| 6-8 | OptionInfo |
| 9 | (Size << 4) \| 0xA |
| 10 | Wave Data Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# ChannelParam

| Offset | Size | Description |
|---|---|---|
| 0x0 | 0x4 | Pitch |
| 0x4 | 0x4 | Left Volume |
| 0x8 | 0x4 | Right Volume |
| 0xC | 0x1 | u8, 0 = No Interpolation, 1 = Interpolation |

# OptionInfo

| Offset | Size | Description |
|---|---|---|
| 0x0 | 0x4 | Fade Target Volume |
| 0x4 | 0x4 | Fade Time (Milliseconds) |
| 0x8 | 0x1 | u8, 0 = Use Hardware Volume, 1 = Ignore Hardware Volume |
| 0x9 | 0x1 | u8, 0 = Don't Force Speaker Output, 1 = Force Speaker Output |
| 0xA | 0x1 | u8, 0 = Don't Complete Before Sleep, 1 = Complete Before Sleep |


## CAMU:ReadMcuVariableI2cExclusive

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00300080] |
| 1 | CameraSelect |
| 2 | u16, Variable Address |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u16, Value |


## CAMU:ReadRegisterI2cExclusive

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002F0080] |
| 1 | CameraSelect |
| 2 | u16, Register Address |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u16, Value |


## CAMU:SetAutoExposure

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00190080] |
| 1 | CameraSelect |
| 2 | u8, 0 = Disable, 1 = Enable |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:SetAutoExposureWindow

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00260140] |
| 1 | CameraSelect |
| 2 | s16, X |
| 3 | s16, Y |
| 4 | s16, Width |
| 5 | s16, Height |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:SetAutoWhiteBalance

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001B0080] |
| 1 | CameraSelect |
| 2 | u8, 0 = Disable, 1 = Enable |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:SetAutoWhiteBalanceWindow

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00270140] |
| 1 | CameraSelect |
| 2 | s16, X |
| 3 | s16, Y |
| 4 | s16, Width |
| 5 | s16, Height |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:SetBrightnessSynchronization

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x003E0040] |
| 1 | u8, 0 = Disable, 1 = Enable |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:SetContrast

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00230080] |
| 1 | CameraSelect |
| 2 | Contrast |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:SetDetailSize

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001E0200] |
| 1 | CameraSelect |
| 2 | s16, Width |
| 3 | s16, Height |
| 4 | s16, Crop X0 |
| 5 | s16, Crop Y0 |
| 6 | s16, Crop X1 |
| 7 | s16, Crop Y1 |
| 8 | Context |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:SetEffect

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002200C0] |
| 1 | CameraSelect |
| 2 | Effect |
| 3 | Context |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:SetExposure

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00150080] |
| 1 | CameraSelect |
| 2 | s8, Exposure |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:SetFrameRate

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00200080] |
| 1 | CameraSelect |
| 2 | FrameRate |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:SetImageQualityCalibrationData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00310180] |
| 1-6 | ImageQualityCalibrationData |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:SetLensCorrection

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00240080] |
| 1 | CameraSelect |
| 2 | LensCorrection |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:SetNoiseFilter

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00280080] |
| 1 | CameraSelect |
| 2 | u8, 0 = Disable, 1 = Enable |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:SetOutputFormat

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002500C0] |
| 1 | CameraSelect |
| 2 | OutputFormat |
| 3 | Context |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:SetPackageParameterWithContext

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00340140] |
| 1-2 | PackageParameterContext |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:SetPackageParameterWithContextDetail

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x003501C0] |
| 1-4 | PackageParameterContextDetail |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:SetPackageParameterWithoutContext

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x003302C0] |
| 1-7 | PackageParameterCameraSelect |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:SetPhotoMode

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00210080] |
| 1 | CameraSelect |
| 2 | PhotoMode |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:SetReceiving

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00070102] |
| 1 | Destination Pointer |
| 2 | Port |
| 3 | Image Size |
| 4 | s16, Transfer Unit |
| 5 | 0x0 |
| 6 | Destination Process Handle (usually 0xFFFF8001) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Copy handle descriptor (0x0) |
| 3 | Receive Event Handle |


## CAMU:SetSharpness

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00180080] |
| 1 | CameraSelect |
| 2 | s8, Sharpness |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:SetSize

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001F00C0] |
| 1 | CameraSelect |
| 2 | Size |
| 3 | Context |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:SetSleepCamera

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x003D0040] |
| 1 | CameraSelect |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:SetStereoCameraCalibrationData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002C0400] |
| 1-16 | StereoCameraCalibrationData |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:SetTransferBytes

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000B0100] |
| 1 | Port |
| 2 | Bytes |
| 3 | s16, Width |
| 4 | s16, Height |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:SetTransferLines

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00090100] |
| 1 | Port |
| 2 | s16, Lines |
| 3 | s16, Width |
| 4 | s16, Height |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:SetTrimming

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000E0080] |
| 1 | Port |
| 2 | u8, 0 = Not Trimming, 1 = Trimming |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:SetTrimmingParams

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00100140] |
| 1 | Port |
| 2 | s16, X Start |
| 3 | s16, Y Start |
| 4 | s16, X End |
| 5 | s16, Y End |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:SetTrimmingParamsCenter

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00120140] |
| 1 | Port |
| 2 | s16, Trim Width |
| 3 | s16, Trim Height |
| 4 | s16, Camera Width |
| 5 | s16, Camera Height |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:SetWhiteBalance

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00160080] |
| 1 | CameraSelect |
| 2 | WhiteBalance |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:SetWhiteBalanceWithoutBaseUp

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00170080] |
| 1 | CameraSelect |
| 2 | WhiteBalance |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:StartCapture

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00010040] |
| 1 | Port |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:StopCapture

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00020040] |
| 1 | Port |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:SwitchContext

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00140080] |
| 1 | CameraSelect |
| 2 | Context |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:SynchronizeVsyncTiming

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00290080] |
| 1 | CameraSelect 1 |
| 2 | CameraSelect 2 |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:WriteMcuVariableI2c

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002E00C0] |
| 1 | CameraSelect |
| 2 | u16, Variable Address |
| 3 | u16, Data |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CAMU:WriteRegisterI2c

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002D00C0] |
| 1 | CameraSelect |
| 2 | u16, Register Address |
| 3 | u16, Data |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
