# MVDSTD — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 11 command pages, 10893 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## Aliases / redirects

- MVDSTD:CalculateVideoOutBufSize → MVDSTD:CalculateWorkBufSize
- MVDSTD:DecodeFrame → MVDSTD:ProcessNALUnit


## MVDSTD:CalculateImageSize

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000400C0] |
| 1 | u32 type |
| 2 | u32 width |
| 3 | u32 height |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |
| 2 | u32 output size. |

# Types

| Value | Pixel_size |
|---|---|
| 2 or 6 | 2 |
| 0x1006 | 4 |

If any other input value is used that's not listed above, MVD-sysmodule will run svcBreak.

# Description
This calculates the byte-size of an image buffer. Size = width*height*pixel_size(due to this the input width and height are interchangeable). See above for pixel_size. If the input width is higher than 1920, 1920 is used internally instead(likewise for height).


## MVDSTD:CalculateWorkBufSize

# Request

| Index Word | Description |
|---|---|
| 00 | Header code [0x00030300] |
| 01-03 | CalculateWorkBufSizeConfig |
| 04-10 | ??????????????? |
| 11 | u32 Video width |
| 12 | u32 Video height |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |

# Description
# CalculateWorkBufSizeConfig

| Offset | Description |
|---|---|
| 0x00 | Unused |
| 0x01-0x04 | CalculateWorkBufWithLevel |
| 0x05-0x06 | CalculateWorkBufWithNumOfRefFramesA |
| 0x07-0x08 | CalculateWorkBufWithNumOfRefFramesB |
| 0x09-0x11 | Unused |

## CalculateWorkBufWithLevel

| Offset | Description |
|---|---|
| 0x00 | bool Enable calculation |
| 0x01 | u8 Flag |
| 0x02 | bool Double size |
| 0x03 | u8 H.264 level |

### Flag

| Bit | Description |
|---|---|
| 0x00 | FLAG_NONE |
| 0x01 | FLAG_ENABLE_CALCULATION |
| 0x02 | FLAG_ENABLE_EXTRA_OP (see below) |
| 0x04 | FLAG_UNK |

### H.264 level

| Index | Description |
|---|---|
| 0x00 | Level 1.0 |
| 0x01 | Level 1.0b |
| 0x02 | Level 1.1 |
| 0x03 | Level 1.2 |
| 0x04 | Level 1.3 |
| 0x05 | Level 2.0 |
| 0x06 | Level 2.1 |
| 0x07 | Level 2.2 |
| 0x08 | Level 3.0 |
| 0x09 | Level 3.1 |
| 0x0A | Level 3.2 |
| 0x0B | Level 4.0 |
| 0x0C | Level 4.1 |
| 0x0D | Level 4.2 |
| 0x0E | Level 5.0 |
| 0x0F | Level 5.1 |
| 0x10 | Level 5.2 |

This will calculate maximum possible buffer size (==buffer size that may be needed to decode video) based on H.264 level and resolution, so any videos that are compliant with H.264 specs should be decoded with this buffer size it seems there is some buffer overflow (some hundreds bytes according to test) when maximum number of reference frames are used, so adding some extra bytes (maybe around 4096Bytes is enough) is safer.

Calculation procedures are :
* Calculate max_reference_frames based on H.264 level and resolution, 0x10 is used if max_reference_frames is greater than 0x10.
* Calculate frame_size based on resolution.
* Multiply frame_size and (max_reference_frames + 1) to get temp_buffer_size
* If FLAG_ENABLE_EXTRA_OP is set, temp_buffer_size += (temp_buffer_size / 6)
* If double size (offset 0x02) is set, temp_buffer_size *= 2
* Finally, temp_buffer_size += 0xFC8

To perform calculation, enable calculation (ofset 0x00) and flag (offset 0x01) must be non-zero, otherwise 0 is returned.

If resolution is too high for given H.264 level, 0 is returned.

Attempting to use more than 0x10 for H.264 level (offset 0x03) will likely cause out-of-bound access.

## CalculateWorkBufWithNumOfRefFramesA/B

| Offset | Description |
|---|---|
| 0x00 | bool Enable calculation |
| 0x01 | u8 Number of reference frames |

This will calculate buffer size based on resolution and number of reference frames.

Calculation procedures are :
* Calculate frame_size based on resolution.
* Multiply frame_size and number_of_reference_frames to get temp_buffer_size
* Finally, for CalculateWorkBufWithNumOfRefFramesA, temp_buffer_size += 0x10800
* Finally, for CalculateWorkBufWithNumOfRefFramesB, temp_buffer_size += 0x858

To perform calculation, enable calculation (ofset 0x00) must be non-zero, otherwise 0 is returned.

If number of reference frames (offset 0x01) is less than 0x02, 0x02 is used internally, if it's greater than 0x10, 0x10 is used internally.

----

It is possible to enable more than 1 calculation methods simultaneously, in that case the largest buffer size among them is returned.

SKATER uses

cmd.CalculateWorkBufWithLevel.enable = 0x01;
cmd.CalculateWorkBufWithLevel.flag = 0x07; //(FLAG_ENABLE_CALCULATION | FLAG_ENABLE_EXTRA_OP | FLAG_UNK).
cmd.CalculateWorkBufWithLevel.doubleSize = 0x00;
cmd.CalculateWorkBufWithLevel.level = 0x0A; //Level 3.2.
cmd.CalculateWorkBufWithNumOfRefFramesA.enable = 0x00;
cmd.CalculateWorkBufWithNumOfRefFramesA.numOfReferenceFrames = 0x00;
cmd.CalculateWorkBufWithNumOfRefFramesB.enable = 0x00;
cmd.CalculateWorkBufWithNumOfRefFramesB.numOfReferenceFrames = 0x00;
cmd.width = 854; //Regardless of input video, 854 is always used.
cmd.height = 480; //Regardless of input video, 480 is always used.

and result is 9438920Bytes (0x9006C8), aka MVD_DEFAULT_WORKBUF_SIZE.

This doesn't write to MVD state / registers at all.


## MVDSTD:ControlFrameRendering

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00090042] |
| 1 | s8 type(bool): 0 = start, non-zero = stop. |
| 6 | Value 0x0 |
| 7 | KProcess handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |
| 2-17 | Output state |

# Description
This starts/stops rendering to the final output frame buffer specified via the config. The latter is only used when running MVDSTD shutdown.

This seems to return the MVD OK status value once finished(this returns the Busy value otherwise).

This is only used for H.264, not color-conversion.


## MVDSTD:GetConfig

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001D0042] |
| 1 | Size, normally 0x11C. |
| 2 | (Size<<4) \| 12 |
| 3 | Output config data ptr |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |

# Description
For this command, MVD module DMAs 0x11C-bytes from a MVD state structure to the above output buffer.


## MVDSTD:GetStatus

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000A0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |
| 2-17 | Output struct |

# Description
This verifies some state, then loads the MVD status structure.


## MVDSTD:Initialize

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00010082] |
| 1 | Buffer address |
| 2 | Buffer size, for H.264 this is normally from MVDSTD:CalculateWorkBufSize. For "MJPEG", this is value 1. |
| 3 | Value 0x0 |
| 4 | KProcess handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |

# Description
This does MVDSTD initialization. The specified buffer is the H.264 work-buffer, for "MJPEG" the size is 0x1 since it's not used for that. The user process doesn't use the data stored in this work-buffer at all. The address(+size) must be within the 0x30000000 LINEAR-memory area.


## MVDSTD:OverrideOutputBuffers

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00210100] |
| 1 | cur_outaddr0, linearmem vaddr. |
| 2 | cur_outaddr1, linearmem vaddr. |
| 3 | new_outaddr0, linearmem vaddr. |
| 4 | new_outaddr1, linearmem vaddr. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |

# Description
This can only be used when MVDSTD:SetupOutputBuffers was previously used.

If a certain state flag is zero, this first writes a 0x10-byte entry into the global table used by MVDSTD:SetupOutputBuffers with entry_index=total_entries, then that flag is set.

This verifies that cur_outaddrX(converted to physaddr) matches the state data for entry0 which originated from MVDSTD:SetupOutputBuffers. Then those two addrs in state are overwritten with new_outaddrX(converted to physaddr).


## MVDSTD:ProcessNALUnit

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00080142] |
| 1 | Virtual addr for the input buffer. |
| 2 | Physical addr, normally the above vaddr converted to physaddr. |
| 3 | Buffer byte-size. |
| 4 | Sequence-number / ID. The range normally used for this is 0x0..0x12. This value starts at 0x0, after value 0x12 is used the value that would be used for the next one is reset to zero. |
| 5 | bool flag. |
| 6 | Value 0x0 |
| 7 | KProcess handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |
| 2 | End-address of the processed NAL-unit(internal MVD heap vaddr). |
| 3 | End-address of the processed NAL-unit(physaddr following the input physaddr). |
| 4 | Total remaining unprocessed input data, if any. Buffer_end_pos=bufsize-<this value>. |

# Flag
SKATER is only known to use 0x0 here. Patching code so that the value used by MVD here is always 1, breaks video playback under SKATER(or at least in some cases).

When non-zero this will return 0x17007 for nal_unit_type 1, "Coded slice of a non-IDR picture". However the output remaining_size is set to zero. When this flag is used and the user-process doesn't abort on this retval, the end result is a video-decoding speed-up(same speed-up as with skipping using those NAL-units with this command, minus the errors thrown near the start of video decoding).

# Description
This processes the specified NAL-unit. This seems to always start with the 3-byte NAL prefix(00 00 01). Following that is the actual NAL-unit.

This is only used for H.264, not color-conversion.


## MVDSTD:SetConfig

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001E0044] |
| 1 | Size, normally 0x11C. |
| 2 | Value 0x0 |
| 3 | KProcess handle |
| 4 | (Size<<4) \| 10 |
| 5 | Input data ptr (see here) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |


## MVDSTD:SetupOutputBuffers

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001F0902] |
| 1-35 | 0x8C-byte input structure. |
| 36 | Size of each buffer. |
| 37 | Value 0x0 |
| 38 | KProcess handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |

# Input Structure

| Offset | Size | Description |
|---|---|---|
| 0x0 | 0x4 | Total entries that are actually used below. |
| 0x4 | 0x88 | 17 0x8-byte entries. |

# Entry Structure

| Offset | Size | Description |
|---|---|---|
| 0x0 | 0x4 | Linearmem vaddr output buffer, equivalent to config+0x64. This must be non-zero. |
| 0x4 | 0x4 | Linearmem vaddr additional output buffer, equivalent to config+0x68. This can be zero when not used. |

# Description
This command isn't used by SKATER.

This loads the input structure into state, the vaddrs are also converted to physaddrs. It appears using this command multiple times will replace the entry-list in state with the input entry-list.

Once this command is used, each rendered frame will be written into the output buffers specified by the entry-list in state, instead of the output buffers from configuration. A separate frame is written into the buffers for each individual entry.


## MVDSTD:Shutdown

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00020000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |
