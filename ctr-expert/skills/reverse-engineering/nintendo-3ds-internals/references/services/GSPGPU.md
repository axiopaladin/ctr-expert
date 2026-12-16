# GSPGPU — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 27 command pages, 12586 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## GSPGPU:AcquireRight

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00160042] |
| 1 | Flag, normally zero. |
| 2 | Value 0x0 (translation descriptor) |
| 3 | Process handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
When flag is non-zero additional hardware initialization is done, in some cases this includes executing the hw-init function used for GSPGPU:ResetGpuCore. That function is only executed when a state field is value 0, after executing that function this field is set to value 1.

Only one process can have rendering rights at a time. When another process has those rights, this command blocks until the process with the rights uses GSP:ReleaseRight.


## GSPGPU:FlushDataCache

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00080082] |
| 1 | Address |
| 2 | Size |
| 3 | Value zero |
| 4 | KProcess handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This calls svcFlushProcessDataCache with the specified KProcess handle, address, and size. The address must be within the linearmem region, otherwise error 0xE0E02BF5 is returned.


## GSPGPU:GetPerfLog

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00120000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-15 | Performance log info structure |

# Performance Log Info

| Index Word | Description |
|---|---|
| 0 | PSC0 delta time |
| 1 | PSC0 sum time |
| 2 | PSC1 delta time |
| 3 | PSC1 sum time |
| 4 | PDC0 delta time |
| 5 | PDC0 sum time |
| 6 | PDC1 delta time |
| 7 | PDC1 sum time |
| 8 | PPF delta time |
| 9 | PPF sum time |
| 10 | P3D delta time |
| 11 | P3D sum time |
| 12 | DMA delta time |
| 13 | DMA sum time |

All times are in nanoseconds.

# Description
Get performance logs.


## GSPGPU:ImportDisplayCaptureInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00180000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00180240] |
| 1 | Result code |
| 2-5 | Capture info for the top screen |
| 6-9 | Capture info for the bottom screen |

# Capture info

| Index Word | Description |
|---|---|
| 0 | Left framebuffer VA |
| 1 | Right framebuffer VA (top screen only) |
| 2 | Format |
| 3 | Stride (offset 0x90) |

# Description
This returns the current framebuffer state. The returned framebuffer addresses are for the new framebuffers (the ones that will be displayed next frame, after VBlank) for the process with GPU rights.


## GSPGPU:InvalidateDataCache

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00090082] |
| 1 | Address |
| 2 | Size |
| 3 | Value zero |
| 4 | KProcess handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This calls svcInvalidateProcessDataCache with the specified KProcess handle, address, and size. The address must be within the application GSP heap, or within the VRAM region.


## GSPGPU:ReadHWRegs

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00040080] |
| 1 | GPU address based at 0x1EB00000, must be word-aligned |
| 2 | Size, must be <=0x80 and word-aligned |

The following is located 0x100-bytes after the beginning of the above command buffer:

| Index Word | Description |
|---|---|
| 0 | Translation descriptor: (Size<<14) |
| 1 | Output buffer address |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Translation descriptor: (Size<<14) |
| 3 | Output data pointer |

# Description
The GPU register offset must be <0x420000.


## GSPGPU:RegisterInterruptRelayQueue

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00130042] |
| 1 | Flags |
| 2 | Translation descriptor: 0x0 |
| 3 | KEvent handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00130082] |
| 1 | Result code |
| 2 | GSP module thread index |
| 3 | Translation descriptor: 0x0 |
| 4 | Shared memory handle |

# Description
The specified KEvent handle is used by the application GSP thread, when the event is triggered by GSP module this application thread can then write GX commands to the shared memory.


## GSPGPU:ReleaseRight

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00170000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Releases rights to the GPU. Only one process can have rendering rights at a time.


## GSPGPU:ResetGpuCore

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001B0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## GSPGPU:RestoreVramSysArea

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001A0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This restores the contents of VRAM. This also restores the LCD hw registers values(primary framebuffer addresses/settings), using the saved state from GSPGPU:SaveVramSysArea. This command can be used multiple times, without needing to use GSPGPU:SaveVramSysArea again. This command seems to do nothing when GSPGPU:SaveVramSysArea wasn't used at all.


## GSPGPU:SaveVramSysArea

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00190000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This saves the contents of VRAM. This also DMAs the current framebuffers' data into VRAM.


## GSPGPU:SetAxiConfigQoSMode

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00100040] |
| 1 | Quality of service |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Quality of service

| Index Bit | Description |
|---|---|
| 2-0 | Tidemark |
| 15-8 | Access control |

# Description

This is used to program the QoS (Quality of Service). Tidemark is the maximum allowed number of transactions initiated but not completed with FCRAM, after which next transactions will be limited to certain masters. Access control sets which masters have this privilege. For more info, see CoreLink™ NIC-301 r1p2.

Old systems have a total of 7 masters (guesses are ARM11, ARM9, GPU, DSP, CDMA, CSND, AHB); new systems have 3 additional masters (likely NewCDMA and L2 controller, and N3DS-GPU (enabled by CFG11_GPU_N3DS_CNT)).

GSP limits the maximum value of tidemark to 7; meanwhile, the maximum value for access control is 2^N-1, 1 bit for each slave interface, where N = number of slave interfaces.

New GSP forces SI7 (corresponding to N3DS-GPU) to be always set.


## GSPGPU:SetBufferSwap

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00050200] |
| 1 | Screen ID (0 = top, 1 = bottom) |
| 2-8 | Framebuffer info structure |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This sets GSP state for the LCD framebuffers. When the value of VCount (offset 0x54) is greater than a certain constant, the GSP state for the specified screen is immediately written to the LCD registers. This constant is 0x52 on GSP for 11.16.0-48, though it used to be 0x54.

This command should only be used when directly writing to the framebuffers; when using the GPU the framebuffer info stored in GSP shared memory should be used instead.


## GSPGPU:SetDisplayTransfer

# Request

  Header: Cmd=0x000D, Param=5, Xlat=0
- Physical source address
- Source parameters (bit0-15: width, bit 16-31: height)
- Physical destination address
- Destination parameters (bit0-15: width, bit 16-31: height)
- Flags

# Response

  Header: Cmd=0x000D, Param=1, Xlat=0
- Result code

# Description
Stubbed, replaced by the DisplayTransfer command request.


## GSPGPU:SetInternalPriorities

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001E0080] |
| 1 | Session thread priority |
| 2 | Command queue priority for this session |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Sets the priority for the thread handling incoming GSPGPU commands, and the priority for the command queue reader thread when the current session has acquired GPU rights. Both values must be < 0x40.


## GSPGPU:SetLcdForceBlack

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000B0040] |
| 1 | u8 Black color fill flag |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
When the input flag is non-zero, REG_LCDCOLORFILL for both LCDs is enabled with color black, otherwise when this flag is zero this color fill is disabled.


## GSPGPU:SetLedForceOff

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001C0040] |
| 1 | u8 state: 0 = 3D LED enable, 1 = 3D LED disable. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This service command allows processes to control the 3D LED. The input u8 is written to GSP module state, the register for this is not updated immediately. By default the 3D LED is enabled, when this GSP state field is set or 3D_LEDSTATE is set the 3D LED is disabled.


## GSPGPU:SetMemoryFill

# Request

  Header: Cmd=0x000F, Param=8, Xlat=0
- First buffer physical start address
- First buffer physical end address
- First buffer fill value
- First buffer fill width
- Second buffer physical start address
- Second buffer physical end address
- Second buffer fill value
- Second buffer fill width

# Response

  Header: Cmd=0x000F, Param=1, Xlat=0
- Result code

# Description
Stubbed, replaced by the MemoryFill command request.


## GSPGPU:SetPerfLogMode

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00110040] |
| 1 | Mode (0 = disabled, 1 = enabled) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This sets the logging mode, then resets the previous state.


## GSPGPU:SetTextureCopy

# Request

  Header: Cmd=0x000E, Param=6, Xlat=0
- Physical source address
- Physical destination address
- Size
- Source parameters (bit0-15: line width, bit 16-31: gap)
- Destination parameters (bit0-15: line width, bit 16-31: gap)
- Flags (bit2: set when using gaps, bit3: always set)

# Response

  Header: Cmd=0x000E, Param=1, Xlat=0
- Result code

# Description
Stubbed, replaced by the TextureCopy command request.


## GSPGPU:StoreDataCache

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001F0082] |
| 1 | Address |
| 2 | Size |
| 3 | Value zero |
| 4 | KProcess handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This calls svcStoreProcessDataCache with the specified KProcess handle, address, and size. The address(+size) must be within LINEAR virtual memory.


## GSPGPU:TriggerCmdReqQueue

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000C0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This triggers handling of the GX command written to the command buffer in shared memory.


## GSPGPU:TryAcquireRight

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00150002] |
| 1 | Value 0x0 |
| 2 | Process handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description

This is a non-blocking version of AcquireRight. It returns error 0xc8402bf0 if the rights couldn't be acquired.


## GSPGPU:UnregisterInterruptRelayQueue

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00140000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00140000] |
| 1 | Result code |


## GSPGPU:WriteHWRegRepeat

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00030082] |
| 1 | GPU address based at 0x1EB00000, must be word-aligned |
| 2 | Size, must be <=0x80 and word-aligned |
| 3 | (Size<<14) \| 2 |
| 4 | Data pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This repeatedly writes the input data to the specified fixed GPU register address. The GPU register offset must be <0x420000.


## GSPGPU:WriteHWRegs

# Request

  Header: Cmd=0x0001, Param=2, Xlat=2
- GPU address based at 0x1EB00000, must be word-aligned
- Size, must be <=0x80 and word-aligned
- static buffer descriptor (id 0) + pointer word: Data pointer

# Response

  Header: Cmd=0x0001, Param=1, Xlat=0
- Result code

# Description
This writes the input data to the specified GPU register address. The GPU register offset must be <0x420000.


## GSPGPU:WriteHWRegsWithMask

# Request

  Header: Cmd=0x0002, Param=2, Xlat=4
- GPU address based at 0x1EB00000, must be word-aligned
- Size, must be <=0x80 and word-aligned
- static buffer descriptor (id 0) + pointer word: Data pointer
- static buffer descriptor (id 1) + pointer word: Mask data pointer

# Response

  Header: Cmd=0x0002, Param=2, Xlat=0
- Result code

# Description
The GPU register offset must be <0x420000. GPU register = (register & ~maskword) | (data & maskword).
