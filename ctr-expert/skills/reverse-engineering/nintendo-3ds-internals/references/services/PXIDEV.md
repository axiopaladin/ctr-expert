# PXIDEV — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 7 command pages, 4609 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## Aliases / redirects

- PXIDEV:ReadCTRCARD → PXIDEV:ReadCTRCARD Cmd40


## PXIDEV:GetCardDevice

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000F0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Card Device |

# Description
This reads the 0x200-byte NCSD header from the game card. Then the value at 0x18B within the NCSD header (PartitionFlags[3]) is copied to cmdreply[2].


## PXIDEV:ReadCTRCARD Cmd40

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000101C2] |
| 1 | Buffer Size |
| 2 | Sector Count |
| 3 | u8, SectorSize |
| 4-7 | Command |
| 8 | (Size << 8) \| 0x4 |
| 9 | Buffer Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Reads from CTRCARD. The command written to the CTRCARD_CMD register is the same as provided, except the highest byte is changed to 0x40.


## PXIDEV:ReadCTRCARD Cmd42

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00030102] |
| 1 | Buffer Size |
| 2 | Sector Offset |
| 3 | Sector Count |
| 4 | u8, SectorSize |
| 5 | (Size << 8) \| 0x4 |
| 6 | Buffer Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Reads from CTRCARD at an offset. The 32-bit words of the command written to the CTRCARD_CMD register are "0x42000000 | (SectorOffset >> 23), SectorOffset << 9, 0, 0"


## PXIDEV:SPIMultiWriteRead

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000D0688] |
| 1-2 | Header |
| 3 | Header Size |
| 4 | Header TransferOption |
| 5-6 | Header WaitOperation |
| 7 | Write Buffer 1 Size |
| 8 | Write Buffer 1 TransferOption |
| 9-10 | Write Buffer 1 WaitOperation |
| 11 | Read Buffer 1 Size |
| 12 | Read Buffer 1 TransferOption |
| 13-14 | Read Buffer 1 WaitOperation |
| 15 | Write Buffer 2 Size |
| 16 | Write Buffer 2 TransferOption |
| 17-18 | Write Buffer 2 WaitOperation |
| 19 | Read Buffer 2 Size |
| 20 | Read Buffer 2 TransferOption |
| 21-22 | Read Buffer 2 WaitOperation |
| 23-24 | Footer |
| 25 | Footer Size |
| 26 | Footer TransferOption |
| 27 | (WriteBuffer1Size << 8) \| 0x6 |
| 28 | Write Buffer 1 Pointer |
| 29 | (WriteBuffer2Size << 8) \| 0x16 |
| 30 | Write Buffer 2 Pointer |
| 31 | (ReadBuffer1Size << 8) \| 0x24 |
| 32 | Read Buffer 1 Pointer |
| 33 | (ReadBuffer2Size << 8) \| 0x34 |
| 34 | Read Buffer 2 Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Writes the header to the CARDSPI FIFO, writes the first write buffer, reads the response to the first read buffer, writes the second write buffer, reads the response to the second read buffer, and writes the footer. To use this, the ARM9 Access Control bit for SPICARD must be set in one of the currently running ARM11 processes.

If the header, footer, or any of the buffers have a size of 0, their respective operation will be skipped.


## PXIDEV:SPIWriteRead

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000E0284] |
| 1-2 | Initial WaitOperation |
| 3 | Write Buffer Size |
| 4 | Write Buffer TransferOption |
| 5-6 | Write Buffer WaitOperation |
| 7 | Read Buffer Size |
| 8 | Read Buffer TransferOption |
| 9-10 | Read Buffer WaitOperation |
| 11 | (WriteBufferSize << 8) \| 0x6 |
| 12 | Write Buffer Pointer |
| 13 | (ReadBufferSize << 8) \| 0x24 |
| 14 | Read Buffer Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Bytes Read |

# Description
Writes data to the CARDSPI FIFO and reads the response. To use this, the ARM9 Access Control bit for SPICARD must be set in one of the currently running ARM11 processes.

If any of the buffers have a size of 0, their respective operation will be skipped.


## PXIDEV:WriteCTRCARD Cmd41

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000201C2] |
| 1 | Buffer Size |
| 2 | Sector Count |
| 3 | u8, SectorSize |
| 4-7 | Command |
| 8 | (Size << 8) \| 0x6 |
| 9 | Buffer Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Writes to CTRCARD. The command written to the CTRCARD_CMD register is the same as provided, except the highest byte is changed to 0x41.


## PXIDEV:WriteCTRCARD Cmd44

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00030102] |
| 1 | Buffer Size |
| 2 | Sector Offset |
| 3 | Sector Count |
| 4 | u8, SectorSize |
| 5 | (Size << 8) \| 0x6 |
| 6 | Buffer Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Writes to CTRCARD at an offset. The 32-bit words of the command written to the CTRCARD_CMD register are "0x44000000 | (SectorOffset >> 23), (SectorOffset << 9) | SectorSize, 0, 0"
