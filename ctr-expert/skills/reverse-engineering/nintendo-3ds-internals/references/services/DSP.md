# DSP — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 27 command pages, 9232 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## DSP:CheckSemaphoreRequest

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000B0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8, 0 = not requested, non-zero = requested |


## DSP:ClearSemaphore

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00090040] |
| 1 | Semaphore mask |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## DSP:ConvertProcessAddressFromDspDram

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000c0040] |
| 1 | Address |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |
| 2 | Address. Typically (inaddr<<1)+0x1FF40000. |


## DSP:FlushDataCache

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00130082] |
| 1 | Address |
| 2 | Size |
| 3 | Value zero |
| 4 | KProcess handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00130040] |
| 1 | Result code |

# Description
This calls svcFlushProcessDataCache with the specified KProcess handle, address, and size. The address must be within the application GSP heap.


## DSP:ForceHeadphoneOut

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00200040] |
| 1 | u8, 0 = don't force, 1 = force |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Wrapper for cdc:DSP cmd 8.


## DSP:GetHeadphoneStatus

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001F0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8, 0 = not inserted, non-zero = inserted |

# Description
Wrapper for cdc:DSP cmd 6.


## DSP:GetIsDspOccupied

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00210000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8, 0 = not occupied, non-zero = occupied |


## DSP:GetPhysicalAddress

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00180040] |
| 1 | Virtual address |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Physical address |


## DSP:GetPipeReadableSize

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000F0080] |
| 1 | Channel |
| 2 | Peer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u16, Readable size |


## DSP:GetSemaphore

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00080000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u16, Semaphore value |


## DSP:GetSemaphoreEventHandle

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00160000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |
| 2 | Zero |
| 3 | EventHandle |

# Semaphore

The ARM11 application signals this semaphore to indicate it has finished writing to the DSP Memory Region this audio frame.


## DSP:GetVirtualAddress

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00190040] |
| 1 | Physical address |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Virtual address |


## DSP:InvalidateDCache

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00140082] |
| 1 | Address |
| 2 | Size |
| 3 | Value zero |
| 4 | KProcess handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00140040] |
| 1 | Result code |

# Description
This calls svcInvalidateProcessDataCache with the specified KProcess handle, address, and size. The address must be within the application GSP heap, or the DSP region.


## DSP:LoadComponent

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001100C2] |
| 1 | Size |
| 2 | Program Mask (observed 0x00FF) (Program ram blocks the component should be loaded into) |
| 3 | Data Mask (observed 0x00FF) (Data ram blocks the component should be loaded into) |
| 4 | (Size << 4) \| 0xA |
| 5 | Component Buffer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00110082] |
| 1 | Result code |
| 2 | u8, Component Loaded (0 = not loaded, 1 = loaded) |
| 3 | (Size << 4) \| 0xA |
| 4 | Component Buffer |

# Description
This requires RSA-signed DSP firmware specified via the input buffer for this command, the firmware data is eventually written to DSPmem+0(0x1FF00000). This has been observed to call a subroutine which calls a string named "synthe".


## DSP:MaskSemaphore

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000A0040] |
| 1 | Semaphore mask |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## DSP:ReadPipe

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000E00C0] |
| 1 | Channel |
| 2 | Peer |
| 3 | u16, Size |

0x100 byte after the Request header

| Index Word | Description |
|---|---|
| 0 | (Size << 14) \| 0x2 |
| 1 | Buffer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# See Also
* DSP:ReadPipeIfPossible


## DSP:ReadPipeIfPossible

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001000c0] |
| 1 | Channel (0 - 7 0:Debug from DSP 1:P-DMA 2:audio 3:binary 4-7: free ?) |
| 2 | Peer (0 = from DSP, 1 = from ARM) |
| 3 | u16, Size |

0x100 byte after the Request header

| Index Word | Description |
|---|---|
| 0 | (Size << 14) \| 0x2 |
| 1 | Buffer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u16, Actual read size |

# Channels

# Channel 2 (Audio)

Channel 2 returns the DSP DRAM addresses of structures located in the DSP Memory Region. DSP:ConvertProcessAddressFromDspDram can be used to convert these addresses into virtual memory addresses. The list of addresses and the length of the list vary depending on DSP firmware version.

# Channel 3 (Binary)

The purpose of channel 3 is unknown. The behaviour of this pipe varies depending on DSP firmware version. Observed behaviours include:

* doing nothing.
* echoing what is returned to it.
* long strings of zeros.


## DSP:RecvData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00010040] |
| 1 | Register number |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u16, Register value |


## DSP:RecvDataIsReady

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00020040] |
| 1 | Register number |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Reply Register Update Flag (0 = not ready, 1 = ready) |


## DSP:RegisterInterruptEvents

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00150082] |
| 1 | Interrupt |
| 2 | Channel |
| 3 | 0x0 |
| 4 | Event handle (0 = unregister the event that was previous registered) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00150040] |
| 1 | Result code |

# Description
Application should unregister the event by setting handle to zero. If the session was closed before the event was unregistered, it will cause a handle leak in DSP process.

DSP can hold up to 6 concurrent registrations. More than that will cause registration to fail.

Interrupts with interupt=2 are related to pipes. The channel argument is the same as the pipe channel argument. The interrupt is signalled when data is available on the related pipe or when a related event occurs.


## DSP:SendData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00030080] |
| 1 | Register number |
| 2 | Value |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## DSP:SendDataIsEmpty

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00040040] |
| 1 | Register number |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Command Register Read Flag (0 = not empty, 1 = empty) |


## DSP:SetSemaphore

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00070040] |
| 1 | u16, Semaphore value |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## DSP:SetSemaphoreMask

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00170040] |
| 1 | Mask(halfword) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |


## DSP:UnloadComponent

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00120000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## DSP:WriteProcessPipe

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000D0082] |
| 1 | Channel |
| 2 | Size |
| 3 | (Size << 14) \| 0x402 |
| 4 | Buffer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Usage Notes

One should call DSP:SetSemaphore with an argument of `0x4000`, then wait on the related interrupt event.

# enum Channel

| Channel | Id |
|---|---|
| DEBUG | 0 |
| DMA | 1 |
| AUDIO | 2 |
| BINARY | 3 |

# Buffer
When Channel == AUDIO,

| Offset | Size | Description |
|---|---|---|
| 0x0 | 2 | Unknown |
| 0x2 | 2 | Change DSP state |

When Channel == BINARY,

| Offset | Size | Description |
|---|---|---|
| 0x0 | 2 | Codec enum |
| 0x2 | 2 | Codec Command |
| 0x4 | 4 | Result (0 = Success; 1 = Failed) |
| 0x8 | 24 | Command Args |

## Command Args


## DSP:WriteReg0x10

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00070040] |
| 1 | towrite (hword) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |
