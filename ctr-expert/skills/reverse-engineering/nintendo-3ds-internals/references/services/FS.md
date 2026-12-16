# FS — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 135 command pages, 50702 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## Aliases / redirects

- FS:FormatThisUserSaveData → FS:Obsoleted 2 0 FormatThisUserSaveData
- FS:GetMovableSedHashedKeyYRandomData → FS:StartDeviceMoveAsSource


## FS:AbnegateAccessRight

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08400040] |
| 1 | Access Right (should be < 0x38) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FS:AddSeed

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x087A0180] |
| 1-2 | u64, Title ID |
| 3-6 | Seed |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Adds an entry to the seed DB for the specified title.


## FS:AddTitleTag

# Request

  Header: Cmd=0x880, Param=34, Xlat=0
- [2 words] u64, Title ID
- [32 words] TitleTag structure

# Response

  Header: Cmd=0x880, Param=1, Xlat=0
- Result code

# Description
Adds a title tag for the specified Title ID.


## FS:BeginSaveDataMove

# Request

  Header: Cmd=0x86D, Param=2, Xlat=0
- [2 words] u64, Title ID

# Response

  Header: Cmd=0x86D, Param=2, Xlat=0
- Result code
- u32, Save data move "key"

# Description
Used by the Save Data Transfer Tool. Initializes internal FS state by generating 20 random bytes of data, where the first 16 are used as the encryption IV for save data transfers. The remaining 4 bytes are returned as a "key". Save Data Transfer Tool uses the "key" to open the save data for the title it's processing (FS Title Access, access type "save data transfer").


## FS:CardNorDirectCommand

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08250040] |
| 1 | u8 commandID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This writes the specified command to SPICARD, without any parameters. This doesn't read/write any SPICARD regs after writing the command to SPICARD-FIFO.


## FS:CardNorDirectCommandWithAddress

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08260080] |
| 1 | u8 commandID |
| 2 | u32 address |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is similar to FS:CardNorDirectCommand, except this writes the specified address to SPICARD-FIFO(after converting it), after writing the cmdID.


## FS:CardNorDirectCpuWriteWithoutVerify

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x082C0082] |
| 1 | u32 address |
| 2 | u32 Size |
| 3 | (Size<<6) \| 0xA |
| 4 | Input buffer ptr |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FS:CardNorDirectRead

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08270082] |
| 1 | u8 commandID |
| 2 | u32 Size |
| 3 | (Size<<6) \| 0xC |
| 4 | Output buffer ptr |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is about the same as FS:CardNorDirectCommand(one of the values used with this code is loaded from Process9 state instead of using value 0), except this also writes the specified amount of data from SPICARD-FIFO to the output buffer.


## FS:CardNorDirectRead 4xIO

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x082B00C2] |
| 1 | u8 commandID |
| 2 | u32 address |
| 3 | u32 Size |
| 4 | (Size<<6) \| 0xC |
| 5 | Output buffer ptr |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is exactly the same as FS:CardNorDirectReadWithAddress, except this calls the function for that with one of the u8 parameters set to value 1, instead of loading the data for that parameter from Process9 state.


## FS:CardNorDirectReadWithAddress

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x082800C2] |
| 1 | u8 commandID |
| 2 | u32 address |
| 3 | u32 Size |
| 4 | (Size<<6) \| 0xC |
| 5 | Output buffer ptr |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is about the same as FS:CardNorDirectCommandWithAddress(one of the values used with this code is loaded from Process9 state instead of using value 0), except this also writes the specified amount of data from SPICARD-FIFO to the output buffer.


## FS:CardNorDirectSectorEraseWithoutVerify

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x082D0040] |
| 1 | u32 address |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This erases the specified sector.


## FS:CardNorDirectWrite

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08290082] |
| 1 | u8 commandID |
| 2 | u32 Size |
| 3 | (Size<<6) \| 0xA |
| 4 | Input buffer ptr |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is the same as FS:CardNorDirectRead, except this writes data to SPICARD-FIFO after writing the cmd-data instead of reading from FIFO.


## FS:CardNorDirectWriteWithAddress

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x082A00C2] |
| 1 | u8 commandID |
| 2 | u32 address |
| 3 | u32 Size |
| 4 | (Size<<6) \| 0xA |
| 5 | Input buffer ptr |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is the same as FS:CardNorDirectReadWithAddress, except this writes data to SPICARD-FIFO after writing the cmd-data instead of reading from FIFO.


## FS:CardSlotGetCardIFPowerStatus

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08240000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8 Status (0 = off, 1 = on) |


## FS:CardSlotIsInserted

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08210000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8 No card inserted = 0, otherwise 1 |


## FS:CardSlotPowerOff

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08230000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8 Status |


## FS:CardSlotPowerOn

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08220000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8 Status |


## FS:CheckArchive

# Request

  Header: Cmd=0x870, Param=3, Xlat=2
- u32, Archive ID
- Path Type
- u32, Path size
- static buffer descriptor (id 0) + pointer word: Input path data buffer

# Response

  Header: Cmd=0x870, Param=1, Xlat=0
- Result code

# Description
Internally calls FS:OpenArchive with the given archive path, then closes it. Thus, the result code can be used to check if a given archive is accessible or not.

No archive handle is created as a result of this command.


## FS:CheckAuthorityToAccessExtSaveData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x083D0100] |
| 1 | Media Type |
| 2-3 | u64, Save ID |
| 4 | Process ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8, 0 = no access, 1 = has access |


## FS:CheckTitleSeed

# Request

  Header: Cmd=0x885, Param=3, Xlat=0
- Media Type of title
- [2 words] u64, Title ID

# Response

  Header: Cmd=0x885, Param=1, Xlat=0
- Result code

# Description
Validates the installed seed for the given title, comparing the result to the check value in the NCCH Header. If this command succeeds (returns 0), the installed seed is valid.


## FS:CheckUpdatedDat

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x088600C0] |
| 1 | u8 mediatype |
| 2-3 | u64 titleID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Output bool |

# Description
At the start this clears the output to 0. If this is all successful, it then writes value 1 to the output.

This opens archive 0x2345678A, with the input params being used with the lowpath. Then the title savedata is mounted. Then UTF-16 lowpath "/updated.dat" is used with some FS operation with the savedata (presumably to check whether the file exists).

The mere presence of an empty updated.dat is sufficient to prevent the launch of the two public pre-Amiibo versions.


## FS:ClearNandLog

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08200000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FS:ClearSdmcLog

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x081F0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FS:CloseArchive

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x080E0080] |
| 1-2 | u64, Archive Handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FS:Control

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x040100C4] |
| 1 | Action |
| 2 | Input Size |
| 3 | Output Size |
| 4 | (inputSize << 4) \| 0xA |
| 5 | void* Input |
| 6 | (outputSize << 4) \| 0xC |
| 7 | void* Output |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This allows performing extra actions on the filesystem.

# Action

| Value | Description | Input | Output |
|---|---|---|---|
| 0 | ? | ? | ? |


## FS:ControlArchive

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x080D0144] |
| 1-2 | u64, Archive Handle |
| 3 | Action |
| 4 | Input Size |
| 5 | Output Size |
| 6 | (inputSize << 4) \| 0xA |
| 7 | void* Input |
| 8 | (outputSize << 4) \| 0xC |
| 9 | void* Output |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This allows performing extra actions on archives.

# Action

| Value | Description | Input | Output |
|---|---|---|---|
| 0 | Commits save data changes. | None | None |
| 1 | Retrieves a file's last-modified timestamp. | u16*, UTF-16 Path | u64, Time Stamp |
| 30877 | Calls FSPXI command 0x00560102 | 12 bytes | 16 bytes |


## FS:ControlSecureSave

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x086700C4] |
| 1 | Action |
| 2 | Input Size |
| 3 | Output Size |
| 4 | (inputSize << 4) \| 0xA |
| 5 | void* Input |
| 6 | (outputSize << 4) \| 0xC |
| 7 | void* Output |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This allows performing extra actions on secure saves.

# Action

| Value | Description | Input | Output |
|---|---|---|---|
| 0 | Deletes a save's secure value. | u64, ((SecureValueSlot << 32) \| (TitleUniqueId << 8) \| TitleVariation) | u8, Value Existed |
| 1 | Formats a save. | None | None |


## FS:CreateDirectory

# Request

  Header: Cmd=0x0809, Param=6, Xlat=2
- Transaction (usually 0)
- [2 words] u64, Archive Handle
- Path Type
- Path Size (including null-terminator)
- Attributes (usually 0)
- static buffer descriptor (id 0) + pointer word: Path Data Pointer

# Response

  Header: Cmd=0x0809, Param=1, Xlat=0
- Result code


## FS:CreateExtSaveData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08510242] |
| 1-4 | ExtSaveDataInfo |
| 5 | Number of Directories |
| 6 | Number of Files |
| 7-8 | u64, Size Limit (default = -1) |
| 9 | SMDH Size |
| 10 | (SMDH Size << 4) \| 0xA |
| 11 | SMDH Data Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This creates the ExtSaveData with the specified saveid in the specified media type. It stores the SMDH as "icon" in the root of the created directory. For more information see Extdata#VSXE_Filesystem_structure


## FS:CreateFile

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08080202] |
| 1 | Transaction (usually 0) |
| 2-3 | u64, Archive Handle |
| 4 | Path Type |
| 5 | Path Size |
| 6 | Attributes |
| 7-8 | u64, Bytes to fill with zeroes in the file |
| 9 | (PathSize << 14) \| 2 |
| 10 | Path Data Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Errors

| Result code | Description |
|---|---|
| 0 | Returned on success. |
| 0x82044BE | There is already a file or directory in the requested location. |
| 0x86044D2 | The created file is too large. |


## FS:CreateSeed

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08440000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FS:CreateSystemSaveData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08560240] |
| 1-2 | SystemSaveDataInfo |
| 3 | Total Size |
| 4 | Block Size (usually 0x1000) |
| 5 | Number of Directories |
| 6 | Number of Files |
| 7 | Directory Bucket Count |
| 8 | File Bucket Count |
| 9 | u8, 0 = don't duplicate data, 1 = duplicate data |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Creates system save data.

See here for an example of how bucket counts should be calculated.


## FS:DeleteAllExtSaveDataOnNand

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08420040] |
| 1 | Transaction (usually 0) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FS:DeleteDirectory

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08060142] |
| 1 | Transaction (usually 0) |
| 2-3 | u64, Archive Handle |
| 4 | Path Type |
| 5 | Path Size |
| 6 | (PathSize << 14) \| 0x2 |
| 7 | Path Data Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FS:DeleteDirectoryRecursively

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08070142] |
| 1 | Transaction (usually 0) |
| 2-3 | u64, Archive Handle |
| 4 | Path Type |
| 5 | Path Size |
| 6 | (PathSize << 14) \| 0x2 |
| 7 | Path Data Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FS:DeleteExtSaveData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08520100] |
| 1-4 | ExtSaveDataInfo |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FS:DeleteFile

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08040142] |
| 1 | Transaction (usually 0) |
| 2-3 | u64, Archive Handle |
| 4 | Path Type |
| 5 | Path Size |
| 6 | (PathSize << 14) \| 2 |
| 7 | Path Data Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FS:DeleteSdmcRoot

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08410000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This deletes the "/Nintendo 3DS//" directory from SD card.


## FS:DeleteSeed

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x087C0080] |
| 1-2 | u64, Title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Deletes the seed from the seed DB for the specified title. If the seed does not exist, it returns 0xC8804464


## FS:DeleteSystemSaveData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08570080] |
| 1-2 | System Save Data Info |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FS:DeleteTitleTag

# Request

  Header: Cmd=0x882, Param=2, Xlat=0
- [2 words] u64, Title ID

# Response

  Header: Cmd=0x882, Param=1, Xlat=0
- Result code

# Description
Deletes the title tag for the specified title ID.


## FS:Dummy1

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000100C6] |
| 1 | Buffer1 Size |
| 2 | Buffer2 Size |
| 3 | Buffer3 Size |
| 4 | (buffer1Size << 14) \| 0x2 |
| 5 | void* Buffer1 |
| 6 | (buffer2Size << 14) \| 0x402 |
| 7 | void* Buffer2 |
| 8 | (buffer3Size << 14) \| 0x802 |
| 9 | void* Buffer3 |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This command does nothing. If all three buffers are of size 0, this will return 0xE0C046F8, otherwise it will return 0xD9001830.


## FS:EnumerateExtSaveData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x8550102] |
| 1 | Output ID Buffer Size |
| 2 | Media Type |
| 3 | ID Entry Size (usually 4 or 8) |
| 4 | u8, 0 = Non-Shared, 1 = Shared |
| 5 | (outputBufferSize << 4) \| 0xC |
| 6 | Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Written ID Count |


## FS:EnumerateSystemSaveData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08600042] |
| 1 | Output Buffer Size |
| 2 | (Size << 4) \| 0xC |
| 3 | Output Buffer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Total Save IDs written to the output buffer. |

# Description
This is a wrapper for FSPXI:EnumerateSystemSaveData.


## FS:ExportIntegrityVerificationSeed

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x084A0002] |
| 1 | (0x130 << 4) \| 0xC |
| 2 | Output Integrity Verification Seed Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This encrypts nand/private/movable.sed to the output buffer, and writes the AES-CBC MAC to the output buffer as well.


## FS:FormatSaveData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x084C0242] |
| 1 | Archive ID. This must be either 0x4 (SaveData) or 0x567890B2, otherwise error 0xE0E046BE is returned. |
| 2 | Path Type |
| 3 | Path Size |
| 4 | Size of a block. Only 0x200 and 0x1000 are accepted it seems. The value of this word is hard-coded to 0x200 in official titles it appears. |
| 5 | Number of Directories |
| 6 | Max number of Files |
| 7 | Directory Bucket Count |
| 8 | File Bucket Count |
| 9 | u8, 0 = don't duplicate data, 1 = duplicate data |
| 10 | (PathSize << 14) \| 2 |
| 11 | Path Data Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This clears the SaveData archive for the specified game, if the LowPath.Type is Empty then this will clear the SaveData for the current game. The target SaveData to format is determined by a Binary path, a game needs an exheader permission set in order to format the SaveData of another program.

See here for an example of how bucket counts should be calculated.


## FS:GetArchivePriority

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x085B0080] |
| 1-2 | u64, Archive Handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Priority |


## FS:GetArchiveResource

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08490040] |
| 1 | System Media Type |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-5 | Archive Resource |


## FS:GetCardType

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08130000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8 CTR card = 0, TWL card = 1 |

# Description
This returns the type of the inserted cartridge. If no cartridge is inserted it seems to return the type of the previously inserted cartridge.


## FS:GetExtDataBlockSize

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08540100] |
| 1-4 | ExtSaveDataInfo |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-3 | u64, Total Blocks |
| 4-5 | u64, Remaining Blocks |
| 6 | Block Size |


## FS:GetFormatInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x084500C2] |
| 1 | Archive ID |
| 2 | Path Type |
| 3 | Path Size |
| 4 | (PathSize << 14) \| 2 |
| 5 | Path Data Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Total Size |
| 3 | Number of Directories |
| 4 | Number of Files |
| 5 | u8, 0 = don't duplicate data, 1 = duplicate data |


## FS:GetFreeBytes

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08120080] |
| 1-2 | u64, Archive Handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-3 | u64, Free Bytes |


## FS:GetLegacyBannerData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x083C00C2] |
| 1 | Media Type |
| 2-3 | u64, Program ID |
| 4 | (0x23C0 << 4) \| 0xC |
| 5 | Output Pointer (size 0x23C0) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FS:GetLegacyRomHeader

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x083B00C2] |
| 1 | Media Type |
| 2-3 | u64, Program ID |
| 4 | (0x3B4 << 4) \| 0xC |
| 5 | Output Pointer (size 0x3B4) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FS:GetLegacyRomHeader2

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08460102] |
| 1 | Output Size |
| 2 | Media Type |
| 3-4 | u64, Program ID |
| 5 | (OutputSize << 4) \| 0xC |
| 6 | Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FS:GetLegacySubBannerData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x084D0102] |
| 1 | Output Size |
| 2 | Media Type |
| 3-4 | u64, Program ID |
| 4 | (OutputSize << 4) \| 0xC |
| 5 | Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FS:GetMediaType

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08680000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Media Type |

# Description
This loads the u8 mediatype for the current application from already initialized state, this u8 was originally loaded from the same data used by GetProgramLaunchInfo. This then writes the u8 to response-word[2]. This is used with Anti Savegame Restore.


## FS:GetNandArchiveResource

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08150000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-5 | Archive Resource |

# Description
This is an interface for FSPXI:GetNandArchiveResource.


## FS:GetNandCid

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x081A0042] |
| 1 | Buffer Length (should be 0x10) |
| 2 | (bufferLength << 4) \| 0xC |
| 3 | void* Buffer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FS:GetNandLog

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x081E0042] |
| 1 | Buffer Length |
| 2 | (bufferLength << 4) \| 0xC |
| 3 | void* Buffer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FS:GetNandSpeedInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x081C0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Speed Info |


## FS:GetNumSeeds

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x087D0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of seeds |

# Description
Gets the amount of seeds from the seed DB.


## FS:GetNumTitleTags

# Request

  Header: Cmd=0x883, Param=0, Xlat=0

# Response

  Header: Cmd=0x883, Param=2, Xlat=0
- Result code
- u32, number of title tags

# Description
Returns the number of title tags in the database.


## FS:GetOtherSaveDataSecureValue

# Request

  Header: Cmd=0x86C, Param=3, Xlat=2
- u8, Media Type
- u32, Unique ID
- u32, Entry count
- mapped buffer descriptor ( bytes) + pointer word: Output SecureValueEntry buffer pointer

# Response

  Header: Cmd=0x086C, Param=2, Xlat=2
- Result code
- u32, Number of read entries
- mapped buffer descriptor ( bytes) + pointer word: Output SecureValueEntry buffer pointer

# Description
Queries the secure value(s) of another title.

This command will, by default, read from the secure value section of the DISA save image's header.

However, it is possible to force this command to read from the Anti Savegame Restore save data by specifying media type 100 (the meaning of this media type is unknown and is not used elsewhere in FS).


## FS:GetPriority

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08630000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |
| 2 | Priority |


## FS:GetProductInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x082E0040] |
| 1 | u32 processID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-6 | Product Info |

# Description
This is an interface for FSPXI:GetProductInfo.


## FS:GetProgramLaunchInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x082F0040] |
| 1 | Process ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-5 | Program Info |

# Description
This returns the Program Info for the specified process, which was registered via fs:REG.


## FS:GetSaveArchiveSecureValue

# Request

  Header: Cmd=0x876, Param=3, Xlat=0
- [2 words] u64, Save data Archive handle
- u32, Secure Value Slot

# Response

  Header: Cmd=0x876, Param=5, Xlat=0
- Result code
- bool, secure value found
- bool, corresponding save archive is from a gamecart (set regardless of whether or not the secure value was found)
- [2 words] u64, Secure value

# Description
This command is identical to FS:GetOtherSaveDataSecureValue, but instead of specifying the title ID and mediatype manually, these parameters are retrieved through the given save data archive handle using internal state data.


## FS:GetSaveDataSecureValue

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x086600C0] |
| 1 | Secure Value Slot |
| 2 | Title Unique ID (0 = current) |
| 3 | u8, Title Variation (0 = current) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8, 0 = doesn't exist, 1 = exists |
| 3-4 | u64, Value |

# Description
Gets the secure value for a specific title (or current title) in the specified slot. This command will read from the Anti Savegame Restore save data.

If appropriate FS permissions are not set in the caller processes' exheader, this command will only run if the save data ID for the specified title is present in the exheader.


## FS:GetSdmcArchiveResource

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08140000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-5 | Archive Resource |

# Description
This is an interface for FSPXI:GetSdmcArchiveResource.


## FS:GetSdmcCid

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08190042] |
| 1 | Buffer Length (should be 0x10) |
| 2 | (bufferLength << 4) \| 0xC |
| 3 | void* Buffer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FS:GetSdmcCtrRootPath

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08480042] |
| 1 | Size of output buffer in wide-characters |
| 2 | (bytesize << 4) \| 0xC |
| 3 | Output wchar buffer pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This retrieves the /Nintendo 3DS// path.


## FS:GetSdmcFatfsError

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08160000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Fatfs Error |


## FS:GetSdmcLog

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x081D0042] |
| 1 | Buffer Length |
| 2 | (bufferLength << 4) \| 0xC |
| 3 | void* Buffer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FS:GetSdmcSpeedInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x081B0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Speed Info |


## FS:GetSeed

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x087B0080] |
| 1-2 | u64, Title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-5 | Seed value |

# Description
Gets the seed from the seed DB for the specified title. If the seed does not exist, it returns 0xC8804464


## FS:GetSpecialContentIndex

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x083A0100] |
| 1 | Media Type |
| 2-3 | u64, Program ID |
| 4 | Special Content Type |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u16, Special Content Index |

# Description
Locates the given content type in the specified title.

When the title is on a gamecart, the returned content index is an NCSD Partition Index.

When the title is on the SD Card or the NAND, the returned content index is the TMD content index of the content.


## FS:GetSpecialFileSize

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08500040] |
| 1 | Must be 0x0. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-3 | u64, File Size |


## FS:GetThisSaveDataSecureValue

# Request

  Header: Cmd=0x86F, Param=1, Xlat=0
- u32, Secure Value Slot

# Response

  Header: Cmd=0x86F, Param=5, Xlat=0
- Result code
- bool, whether or not the secure value was found
- bool, whether or not the title is from a gamecart (regardless of whether or not the secure value was found)
- [2 words] u64, Secure value

# Description
Gets the secure value of the title corresponding to the current session.

If the caller process is on a game card, the secure value is read from the DISA save image's header.
Otherwise, the secure value is read from the Anti Savegame Restore save data.


## FS:GetTitleTag

# Request

  Header: Cmd=0x881, Param=2, Xlat=0
- [2 words] u64, Title ID

# Response

  Header: Cmd=0x881, Param=33, Xlat=0
- Result code
- [32 words] TitleTag structure

# Description
Gets the title tag for the specified title ID.


## FS:ImportIntegrityVerificationSeed

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x084B0002] |
| 1 | (0x130 << 4) \| 0xA |
| 2 | Input Integrity Verification Seed Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This decrypts the input SEED and verifies it with the input AES-CBC MAC, verifies the RSA-signature, then writes the data to nand/private/movable.sed.


## FS:Initialize

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08010002] |
| 1 | Must be value 32 (ProcessId Header) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FS:InitializeCtrFileSystem

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08430000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is abstraction for FSPXI:InitializeCtrFilesystem.


## FS:InitializeWithSdkVersion

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08610042] |
| 1 | Version |
| 2 | Must be value 32 (ProcessId Header) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FS:IsSdmcDetected

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08170000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8, Whether SD is detected |


## FS:IsSdmcWritable

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08180000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8, Whether SD is writable |


## FS:ListSeeds

# Request

  Header: Cmd=0x87E, Param=1, Xlat=2
- u32, Number of Title IDs to retrieve
- mapped buffer descriptor ( bytes) + pointer word: Output u64 Title IDs buffer pointer

# Response

  Header: Cmd=0x87E, Param=2, Xlat=2
- Result code
- u32, Number of retrieved Title IDs
- mapped buffer descriptor ( bytes) + pointer word: Output u64 Title IDs buffer pointer

# Description
Retrieves a list of Title IDs that have seeds.


## FS:ListTitleTags

# Request

  Header: Cmd=0x884, Param=1, Xlat=2
- u32, Number of Title IDs to retrieve
- mapped buffer descriptor ( bytes) + pointer word: Output u64 Title IDs buffer pointer

# Response

  Header: Cmd=0x884, Param=2, Xlat=2
- Result code
- u32, Number of read Title IDs
- mapped buffer descriptor ( bytes) + pointer word: Output u64 Title IDs buffer pointer

# Description
Retrieves a list of title IDs that have title tags.


## FS:Obsoleted 2 0 FormatCtrCardUserSaveData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08470180] |
| 1 | Size in Blocks (1 block = 512 bytes) |
| 2 | Number of Directories |
| 3 | Number of Files |
| 4 | Directory Bucket Count |
| 5 | File Bucket Count |
| 6 | u8, 0 = don't duplicate data, 1 = duplicate data |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This has been obsoleted. Prefer FS:FormatSaveData.


## FS:Obsoleted 2 0 FormatThisUserSaveData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x080F0180] |
| 1 | Size of a block. Only 0x200 and 0x1000 are accepted it seems. |
| 2 | Number of Directories |
| 3 | Number of Files |
| 4 | Directory Bucket Count |
| 5 | File Bucket Count |
| 6 | u8, 0 = don't duplicate data, 1 = duplicate data |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This has been obsoleted. Prefer FS:FormatSaveData.


## FS:Obsoleted 3 0 CreateExtSaveData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08300182] |
| 1 | Media Type |
| 2-3 | u64, Save ID |
| 4 | SMDH Size |
| 5 | Number of directories |
| 6 | Number of files |
| 7 | (SMDH Size << 4) \| 0xA |
| 8 | SMDH Data Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This has been obsoleted. It now wraps around the new FS:CreateExtSaveData.


## FS:Obsoleted 3 0 CreateSharedExtSaveData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08310180] |
| 1 | Media Type |
| 2-3 | u64, Save ID |
| 4 | Number of Directories |
| 5 | Number of Files |
| 6 | Size Limit |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This has been obsoleted. It now wraps around the new FS:CreateExtSaveData.


## FS:Obsoleted 3 0 CreateSystemSaveData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08100200] |
| 1 | Save ID |
| 2 | Total Size |
| 3 | Block Size (usually 0x1000) |
| 4 | Number of Directories |
| 5 | Number of Files |
| 6 | Directory Bucket Count |
| 7 | File Bucket Count |
| 8 | u8, 0 = don't duplicate data, 1 = duplicate data |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This has been obsoleted. It has been replaced with the new FS:CreateSystemSaveData.


## FS:Obsoleted 3 0 DeleteExtSaveData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08350080] |
| 1 | Media Type |
| 2 | Save ID Low |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This has been obsoleted. It now wraps around the new FS:DeleteExtSaveData. The Save ID High value is fixed to 0x00000000 (normal).


## FS:Obsoleted 3 0 DeleteSharedExtSaveData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08360080] |
| 1 | Media Type |
| 2 | Save ID Low |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This has been obsoleted. It now wraps around the new FS:DeleteExtSaveData. The Save ID High value is fixed to 0x00048000 (shared).


## FS:Obsoleted 3 0 DeleteSystemSaveData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08110040] |
| 1 | Save ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This has been obsoleted. It has been replaced with the new FS:DeleteSystemSaveData.


## FS:Obsoleted 3 0 EnumerateExtSaveData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08330082] |
| 1 | Output ID Count (size / 8) |
| 2 | Media Type |
| 3 | (outputBytes << 4) \| 0xC |
| 4 | Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Written ID Count |

# Description
This has been obsoleted. It now wraps around the new FS:EnumerateExtSaveData.


## FS:Obsoleted 3 0 EnumerateSharedExtSaveData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08340082] |
| 1 | Output ID Count (size / 4) |
| 2 | Media Type |
| 3 | (outputBytes << 4) \| 0xC |
| 4 | Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Written ID Count |

# Description
This has been obsoleted. It now wraps around the new FS:EnumerateExtSaveData.


## FS:Obsoleted 3 0 GetExtDataBlockSize

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x083F00C0] |
| 1 | Media Type |
| 2-3 | u64, Save ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-3 | u64, Total Blocks |
| 4-5 | u64, Remaining Blocks |
| 6 | Block Size |

# Description
This has been obsoleted. It now wraps around the new FS:GetExtDataBlockSize.


## FS:Obsoleted 3 0 ReadExtSaveDataIcon

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08320102] |
| 1 | Media Type |
| 2-3 | u64, Save ID |
| 4 | SMDH size |
| 5 | (SMDH size<<4) \| 12 |
| 6 | SMDH Data Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |
| 2 | Total read data |


## FS:Obsoleted 4 0 GetNandEraseCount

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08690000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | ? |
| 3 | ? |
| 4 | ? |
| 5 | ? |

# Description
This command is stubbed and returns error 0xE0C046F8. It is unknown what its response values meant.


## FS:Obsoleted 4 0 GetNandInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08640000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | ? |
| 3 | ? |
| 4 | ? |
| 5 | ? |
| 6 | ? |
| 7 | ? |
| 8 | ? |

# Description
This command is stubbed and returns error 0xE0C046F8. It is unknown what its response values meant.


## FS:OpenArchive

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x080C00C2] |
| 1 | Archive ID |
| 2 | Path Type |
| 3 | Path Size (including null-terminator) |
| 4 | (PathSize << 14) \| 2 |
| 5 | Path Data Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-3 | u64, Archive Handle |


## FS:OpenDirectory

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x080B0102] |
| 1-2 | u64, Archive Handle |
| 3 | Path Type |
| 4 | Path Size |
| 5 | (PathSize << 14) \| 2 |
| 6 | Path Data Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 3 | Directory Handle |


## FS:OpenFile

# Request

  Header: Cmd=0x0802, Param=7, Xlat=2
- Transaction (usually 0)
- [2 words] u64, Archive Handle
- Path Type
- Path Size (including null-terminator)
- Open Flags
- Attributes (usually 0)
- static buffer descriptor (id 0) + pointer word: Path Data Pointer

# Response

  Header: Cmd=0x0802, Param=1, Xlat=2
- Result code
- handle descriptor for moving 1 handle(s)
- File client session handle


## FS:OpenFileDirectly

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08030204] |
| 1 | Transaction (usually 0) |
| 2 | Archive ID |
| 3 | Archive Path Type |
| 4 | Archive Path Size (including null-terminator) |
| 5 | File Path Type |
| 6 | File Path Size (including null-terminator) |
| 7 | Open Flags |
| 8 | Attributes (usually 0) |
| 9 | (ArchivePathSize << 14) \| 0x802 |
| 10 | Archive Path Data Pointer |
| 11 | (FilePathSize << 14) \| 2 |
| 12 | File Path Data Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | N/A |
| 3 | File client session handle |


## FS:QueryTotalQuotaSize

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x083E00C2] |
| 1 | Number of Directories |
| 2 | Number of Files |
| 3 | File Size Count |
| 4 | ((FileSizeCount * 8) << 4) \| 0xA |
| 5 | File Size Buffer Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-3 | u64, Total Quota Size |

# Description
This calculates the total size of save data given its formatting details and file sizes.


## FS:ReadExtSaveDataIcon

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08530142] |
| 1-4 | ExtSaveDataInfo |
| 5 | SMDH Size |
| 6 | (SMDH Size << 4) \| 0xC |
| 7 | SMDH Data Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Total Read Data |


## FS:ReadNandReport

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x086A0082] |
| 1 | Buffer Length |
| 2 | Unknown |
| 2 | (bufferLength << 4) \| 0xC |
| 3 | Buffer Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FS:ReadSpecialFile

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x084F0102] |
| 1 | Must be 0x0. |
| 2-3 | u64, File Offset |
| 4 | Size |
| 5 | (Size << 4) \| 0xC |
| 6 | Data Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Total Read Data |


## FS:RegisterSpecialTitleContent

# Request

  Header: Cmd=0x877, Param=5, Xlat=0
- u8, Media Type of title
- [2 words] u64, Title ID
- u16, Content index of title content
- u8, Special Content Type to register the content as

# Response

  Header: Cmd=0x877, Param=1, Xlat=0
- Result code

# Description
Registers a specific title's content as a special content. Up to 8 different contents can be registered this way. This overrides the special content index returned by FSPXI:GetSpecialContentIndex.


## FS:RegisterTitleContentOverlay

# Request

  Header: Cmd=0x872, Param=8, Xlat=0
- u8, Media Type of base title
- [2 words] u64, Title ID of base title
- u16, Content index of base title content
- u8, Media Type of overlay title
- [2 words] u64, Title ID of overlay title
- u16, Content index of overlay title content

# Response

  Header: Cmd=0x872, Param=1, Xlat=0
- Result code

# Description
Registers a specific content from one title to be overlayed on another title's content. This is the command used to map an update title in place of a base title on gamecarts, where the base title would be the base content (and/or manual/DLP child) on the gamecart, and the overlay title would be the update title's main content (and/or manual/DLP child) on the SD card. The content index to be mapped is not restricted, thus it is possible to map any content from the source title to any content from the overlay title.

Subsequent calls to FS that mount the base title's NCCH content are redirected to the overlay title content whenever possible.

A maximum of 4 different titles can be overlayed, with each source title supporting up to 4 of its content indices mapped to the overlay title.


## FS:RenameDirectory

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x080A0244] |
| 1 | Transaction (usually 0) |
| 2-3 | u64, Source Archive Handle |
| 4 | Source Directory Path Type |
| 5 | Source Directory Path Size |
| 6-7 | u64, Destination Archive Handle |
| 8 | Destination Directory Path Type |
| 9 | Destination Directory Path Size |
| 10 | (SourceDirectoryPathSize << 14) \| 0x402 |
| 11 | Source Directory Path Data Pointer |
| 12 | (DestinationDirectoryPathSize << 14) \| 0x802 |
| 13 | Destination Directory Path Data Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Renames or moves a directory. The file is moved from the path srcDirLowPath in archive srcArchive to destDirLowPath in destArchive. Renaming across different archives is not allowed, as listed below.

# Errors

| Result code | Description |
|---|---|
| 0 | Returned on success. |
| 0xC8804478 | When the source directory does not exist or is a file. |
| 0xC82044BE | When the destination directory already exists. |
| 0xE0C046F8 | When the source archive and destination archive are not the same. |


## FS:RenameFile

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08050244] |
| 1 | Transaction (usually 0) |
| 2-3 | u64, Source Archive Handle |
| 4 | Source File Path Type |
| 5 | Source File Path Size |
| 6-7 | u64, Destination Archive Handle |
| 8 | Destination File Path Type |
| 9 | Destination File Path Size |
| 10 | (SourceFilePathSize << 14) \| 0x402 |
| 11 | Source File Path Data |
| 12 | (DestinationFilePathSize << 14) \| 0x802 |
| 13 | Destination File Path Data |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Renames or moves a file. The file is moved from the path srcFileLowPath in archive srcArchive to destFileLowPath in destArchive. This call does not work with directories, use RenameDirectory instead.
Renaming across different archives is not allowed, as listed below.

# Errors

| Result code | Description |
|---|---|
| 0 | Returned on success. |
| 0xC8804478 | When the source file does not exist or is a directory. |
| 0xC82044BE | When the destination file already exists. |
| 0xE0C046F8 | When the source archive and destination archive are not the same. |


## FS:ResetCardCompatibilityParameter

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x085E0040] |
| 1 | Unknown |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FS:SendInitializeInfoTo9

# Request

  Header: Cmd=0x0839, Param=0, Xlat=0

# Response

  Header: Cmd=0x0839, Param=1, Xlat=0
- Result code

# Description
First waits until PTM has set bit0 of address 0x1FF81086 in configuration memory, indicating that MCU_HW_INFO has been written.

Then, MCU_HW_INFO is retrieved from configuration memory and is passed into FSPXI:SendInitializeInfoTo9.


## FS:SetArchivePriority

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x085A00C0] |
| 1-2 | u64, Archive Handle |
| 3 | Priority |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FS:SetCardSpiBaudRate

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08370040] |
| 1 | Baud Rate |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FS:SetCardSpiBusMode

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08380040] |
| 1 | Bus Mode |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FS:SetCtrCardLatencyParameter

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x085C00C0] |
| 1-2 | u64, Latency (milliseconds) |
| 3 | u8, 0 = don't emulate endurance, 1 = emulate endurance |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FS:SetFsCompatibilityInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x085D01C0] |
| 1-2 | u64, Title ID |
| 3 | Media Type |
| 4 | Unknown |
| 5 | Unknown |
| 6 | Unknown |
| 7 | Unknown |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FS:SetOtherSaveDataSecureValue

# Request

  Header: Cmd=0x086B, Param=3, Xlat=2
- u8, Media Type
- u32, Unique ID
- u32, Entry count
- mapped buffer descriptor ( bytes) + pointer word: Input SecureValueEntry buffer pointer

# Response

  Header: Cmd=0x086B, Param=1, Xlat=2
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Input SecureValueEntry buffer pointer

# Description
Updates or removes the secure value(s) of another title.

This command will, by default, write to the secure value section of the DISA save image's header.

However, it is possible to force this command to write to the Anti Savegame Restore save data by specifying media type 100 (the meaning of this media type is unknown and is not used elsewhere in FS).


## FS:SetPriority

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08620040] |
| 1 | Priority |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FS:SetSaveArchiveSecureValue

# Request

  Header: Cmd=0x875, Param=5, Xlat=0
- [2 words] u64, Save data Archive handle
- u32, Secure Value Slot
- [2 words] u64, Secure value

# Response

  Header: Cmd=0x875, Param=1, Xlat=0
- Result code

# Description
This command is identical to FS:SetOtherSaveDataSecureValue, but instead of specifying the title ID and mediatype manually, these parameters are retrieved through the given save data archive handle using internal state data.


## FS:SetSaveDataSecureValue

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08650140] |
| 1-2 | u64, Value |
| 3 | Secure Value Slot |
| 4 | Title Unique ID (0 = current) |
| 5 | u8, Title Variation (0 = current) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Sets the secure value for a specified title (or the current title) in the specified slot. This command will write to the Anti Savegame Restore save data.

If appropriate FS permissions are not set in the caller processes' exheader, this command will only run if the save data ID for the specified title is present in the exheader.


## FS:SetThisSaveDataSecureValue

# Request

  Header: Cmd=0x86E, Param=3, Xlat=0
- u32, Secure Value Slot
- [2 words] u64, value

# Response

  Header: Cmd=0x86E, Param=1, Xlat=0
- Result code

# Description
Sets the secure value of the title corresponding to the current session.

If the caller process is on a game card, the secure value is written to the DISA save image's header.
Otherwise, the secure value is written to the Anti Savegame Restore save data.


## FS:StartDeviceMoveAsDestination

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08590240] |
| 1-8 | Device Move Context |
| 9 | u8, 0 = don't clear, 1 = clear |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FS:StartDeviceMoveAsSource

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08580000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-9 | Device Move Context |


## FS:SwitchCleanupInvalidSaveData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x085F0040] |
| 1 | u8, 0 = disable, 1 = enable |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FS:TitleContentHasSeed

# Request

  Header: Cmd=0x87F, Param=4, Xlat=0
- u8, Media Type
- [2 words] u64, Title ID
- u8, Content type (0: base content, 1: instruction manual)

# Response

  Header: Cmd=0x87F, Param=2, Xlat=0
- Result code
- bool, specified content has seed crypto

# Description
Returns whether or not the specified title's content requires a seed to function.


## FS:TransferSaveDataCMAC

# Request

  Header: Cmd=0x871, Param=5, Xlat=0
- [2 words] u64, Title ID
- u8, Source Media Type
- u8, Destination Media Type
- bool, clear source CMAC

# Response

  Header: Cmd=0x871, Param=1, Xlat=0
- Result code

# Description
Used by the Save Data Transfer Tool. Because the savegame CMAC header differs from one mediatype to another, this command is used after transferring the data to recalculate the header, restoring the CMAC's validity on the new media type. If clear source CMAC is set to true, the CMAC header of the savegame on the source media is cleared (set to all zeros) as well.


## FS:UnregisterAllTitleContentOverlays

# Request

  Header: Cmd=0x874, Param=0, Xlat=0

# Response

  Header: Cmd=0x874, Param=1, Xlat=0
- Result code

# Description
Unregisters all title content overlays previously registered using FS:RegisterTitleContentOverlay.


## FS:UnregisterSpecialTitleContent

# Request

  Header: Cmd=0x878, Param=4, Xlat=0
- u8, Media Type of title
- [2 words] u64, Title ID
- u16, Content index of title content registered as special content
- u8, Special Content Type the content was previously registered as

# Response

  Header: Cmd=0x878, Param=1, Xlat=0
- Result code

# Description
Unregisters a specific title's content previously registered as a special content using FS:RegisterSpecialTitleContent.


## FS:UnregisterTitleContentOverlay

# Request

  Header: Cmd=0x873, Param=4, Xlat=0
- u8, Media Type of base title
- [2 words] u64, Title ID of base title
- u16, Content index of base title content

# Response

  Header: Cmd=0x873, Param=1, Xlat=0
- Result code

# Description
Unregisters one of the overlay contents registered using FS:RegisterTitleContentOverlay for the specified base title.


## FS:UpdateSha256Context

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x084E0342] |
| 1-8 | Input Hash. Not used at all. |
| 9 | Input Data Size |
| 10 | u32 Flag, must be zero. |
| 11 | u32 Flag, must be zero. |
| 12 | s8 Flag, must be zero. |
| 13 | s8 Flag, must be non-zero. |
| 14 | (Size << 4) \| 0xA |
| 15 | Input Data Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-9 | Output SHA-256 Hash |

# Description
This calculates a SHA-256 hash using the ARM11 hash engine.

None of the input flags are used at all after validation(error 0xf9604784 is returned on validation failure).
