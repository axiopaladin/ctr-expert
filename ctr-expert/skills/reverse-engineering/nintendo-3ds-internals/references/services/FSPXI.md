# FSPXI — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 54 command pages, 21795 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## Aliases / redirects

- FSPXI:CardNorDirectRead4IO → FSPXI:CardNorDirectRead 4xIO
- FSPXI:GetMovableSedHashedKeyYRandomData → FSPXI:StartDeviceMoveAsSource
- FSPXI:GetSystemSaveDataList → FSPXI:EnumerateSystemSaveData
- FSPXI:InitializeCtrFileSystem → FSPXI:InitializeCtrFilesystem
- FSPXI:ReadFileWrapper → FSPXI:ReadFileSHA256


## FSPXI:CalcSavegameMAC

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000C0104] |
| 1 | File handle lower word |
| 2 | File handle upper word |
| 3 | Output MAC buffer size |
| 4 | Input buffer size |
| 5 | (inputbuf_size<<8) \| 6 |
| 6 | Input buffer pointer |
| 7 | \| (macbuf_size<<8) \| 0x14 |
| 8 | MAC output buffer pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Usage
Used to calculate CMACs as stored in in DISA/DIFF files. The file handle that is passed in determines the type of CMAC to calculate. The input buffer data is used as the input data for the CMAC type chosen, and, in the case of stacked CMAC types (CTR-SIGN or CTR-NOR0), the stacking is applied properly on top of the inner CMAC types.


## FSPXI:CalculateFileHashSHA256

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00090142] |
| 1 | File handle lower word |
| 2 | File handle upper word |
| 3 | Size |
| 4 | (size << 8) \| 4 |
| 5 | Output buffer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | 4 |


## FSPXI:CardNorDirectCommand

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002A0040] |
| 1 | u8 commandID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |

# Description
This writes the specified command to SPICARD, without any parameters. This doesn't read/write any SPICARD regs after writing the command to SPICARD-FIFO.


## FSPXI:CardNorDirectCommandWithAddress

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002B0080] |
| 1 | u8 commandID |
| 2 | u32 address |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |

# Description
This is similar to FSPXI:CardNorDirectCommand, except this writes the specified address to SPICARD-FIFO(after converting it), after writing the cmdID.


## FSPXI:CardNorDirectRead

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002C0082] |
| 1 | u8 commandID |
| 2 | u32 Size |
| 3 | (Size<<8) \| 4 |
| 4 | Output buffer ptr |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |

# Description
This is about the same as FSPXI:CardNorDirectCommand(one of the values used with this code is loaded from Process9 state instead of using value 0), except this also writes the specified amount of data from SPICARD-FIFO to the output buffer.


## FSPXI:CardNorDirectRead 4xIO

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x003000C2] |
| 1 | u8 commandID |
| 2 | u32 address |
| 3 | u32 Size |
| 4 | (Size<<8) \| 4 |
| 5 | Output buffer ptr |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |

# Description
This is exactly the same as FSPXI:CardNorDirectReadWithAddress, except this calls the function for that with one of the u8 parameters set to value 1, instead of loading the data for that parameter from Process9 state.


## FSPXI:CardNorDirectReadWithAddress

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002D00C2] |
| 1 | u8 commandID |
| 2 | u32 address |
| 3 | u32 Size |
| 4 | (Size<<8) \| 4 |
| 5 | Output buffer ptr |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |

# Description
This is about the same as FSPXI:CardNorDirectCommandWithAddress(one of the values used with this code is loaded from Process9 state instead of using value 0), except this also writes the specified amount of data from SPICARD-FIFO to the output buffer.


## FSPXI:CardNorDirectSectorEraseWithoutVerify

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00320040] |
| 1 | u32 address |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |

# Description
This erases the specified sector.


## FSPXI:CardNorDirectWrite

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002E0082] |
| 1 | u8 commandID |
| 2 | u32 Size |
| 3 | (Size<<8) \| |
| 4 | Input buffer ptr |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |

# Description
This is the same as FSPXI:CardNorDirectRead, except this writes data to SPICARD-FIFO after writing the cmd-data instead of reading from FIFO.


## FSPXI:CardNorDirectWriteWithAddress

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002F00C2] |
| 1 | u8 commandID |
| 2 | u32 address |
| 3 | u32 Size |
| 4 | (Size<<8) \| 4 |
| 5 | Input buffer ptr |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |

# Description
This is the same as FSPXI:CardNorDirectReadWithAddress, except this writes data to SPICARD-FIFO after writing the cmd-data instead of reading from FIFO.


## FSPXI:CloseArchive

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00160080] |
| 1 | Archive handle lower word |
| 2 | Archive handle upper word |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FSPXI:CloseDirectory

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00110080] |
| 1 | Directory handle lower word |
| 2 | Directory handle upper word |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FSPXI:CloseFile

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000F0080] |
| 1 | File handle lower word |
| 2 | File handle upper word |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FSPXI:CommitSaveData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001500C0] |
| 1 | Archive handle lower word |
| 2 | Archive handle upper word |
| 3 | ID sent from FS:ControlArchive |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# ID
This command is the default called by FS:ControlArchive. Except for 1 (retrieve file last modified time) and 0x789D (unknown), this may handle other archive actions


## FSPXI:CreateDirectory

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00060182] |
| 1 | Transaction (usually 0) |
| 2 | Archive handle lower word |
| 3 | Archive handle upper word |
| 4 | LowPath.Type |
| 5 | LowPath.Size |
| 6 | Attributes |
| 7 | (LowPath.Size<<8) \| 6 |
| 8 | LowPath.Data pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FSPXI:CreateFile

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00050202] |
| 1 | Transaction (usually 0) |
| 2 | Archive handle lower word |
| 3 | Archive handle upper word |
| 4 | LowPath.Type |
| 5 | LowPath.Size |
| 6 | Attributes |
| 7 | File size lower word |
| 8 | File size upper word |
| 9 | (LowPath.Size<<8) \| 6 |
| 10 | LowPath.Data pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FSPXI:DeleteDirectory

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00040142] |
| 1 | Transaction (usually 0) |
| 2 | Archive handle lower word |
| 3 | Archive handle upper word |
| 4 | LowPath.Type |
| 5 | LowPath.Size |
| 6 | (LowPath.Size<<8) \| 6 |
| 7 | LowPath.Data pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FSPXI:DeleteFile

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00020142] |
| 1 | Transaction (usually 0) |
| 2 | Archive handle lower word |
| 3 | Archive handle upper word |
| 4 | LowPath.Type |
| 5 | LowPath.Size |
| 6 | (LowPath.Size<<8) \| 6 |
| 7 | LowPath.Data pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FSPXI:DeleteSdmcRoot

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x003F0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This deletes the "/Nintendo 3DS//" directory from SD card.


## FSPXI:EnumerateSystemSaveData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00520042] |
| 1 | Max buffer size |
| 2 | (Size<< 8) \| 4 |
| 3 | Output buffer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Total savedata IDs written to the output buffer. |
| 3 | Value 0x4 |

# Description
This writes a list of u64 savedata IDs for all System_SaveData in NAND, to the output buffer.


## FSPXI:ExportIntegrityVerificationSeed

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00440002] |
| 1 | Always 0x00013004, for 0x130 size: (size<<8) \| 4 |
| 2 | Output IntegrityVerificationSeed pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This encrypts nand/private/movable.sed to the output buffer, and writes the AES-CBC MAC to the output buffer as well.


## FSPXI:GenerateRandomBytes

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x004800C2] |
| 1 | Buffer size |
| 2 | (Buffer size << 8) \| 4 |
| 3 | Buffer pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This command generates random bytes and stores them in the specified output pointer with the specified size.

Used in FS11 to generate the 8-byte unique identifier in DIFF headers.


## FSPXI:GetCardType

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00180000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8 CTR card = 0, TWL card = 1 |

# Card Type
There is a third return path that returns 2. The meaning of this return type is currently unknown


## FSPXI:GetFileLastModified

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x004800C2] |
| 1 | Archive handle lower word |
| 2 | Archive handle upper word |
| 3 | Path size |
| 4 | (Path size << 9) \| 6 |
| 5 | u16 *, UTF-16 path data |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-3 | u64, File last modified timestamp |


## FSPXI:GetFileSize

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000D0080] |
| 1 | File handle lower word |
| 2 | File handle upper word |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | File size lower word |
| 3 | File size upper word |


## FSPXI:GetLegacyBannerData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x003C0102] |
| 1 | u8 media type |
| 2-3 | u64 program ID |
| 4 | u8 unknown |
| 5 | 0x23C004 for (banner size<<8) \| 4 |
| 6 | Output buffer ptr |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |

# Parameter 4
Effect is unknown. FS always calls this with either 0 or 1


## FSPXI:GetNandArchiveResource

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001A0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |
| 2-5 | The format for this is the same as the FSPXI:GetSdmcArchiveResource output. |

# Description
This is the same as FSPXI:GetSdmcArchiveResource, except this is for the CTRNAND-FS FAT partition.


## FSPXI:GetNandCid

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001F0042] |
| 1 | Output CID size (always 0x10) |
| 2 | Always 0x00001004, for 0x10 size: (size<<8) \| 4 |
| 3 | Output 0x10-byte CID pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FSPXI:GetNandSpeedInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00210000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Speed info |


## FSPXI:GetProductInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x082E0040] |
| 1 | Archive handle lower word |
| 2 | Archive handle upper word |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-6 | Product Info |

# Description
Reads the product info from an open NCCH content archive


## FSPXI:GetSdmcArchiveResource

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00190000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |
| 2 | Sector byte-size |
| 3 | Cluster byte-size |
| 4 | Partition capacity in clusters |
| 5 | Available free space in clusters |

This returns info for the SD card FAT partition.


## FSPXI:GetSdmcCid

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001E0042] |
| 1 | Output CID size (always 0x10) |
| 2 | Always 0x00001004, for 0x10 size: (size<<8) \| 4 |
| 3 | Output 0x10-byte CID pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
The CID retrieved by this is the same as the ID1 in the sdmc/Nintendo 3DS// directory.


## FSPXI:GetSdmcCtrRootPath

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00430042] |
| 1 | Size of output buffer in wide-characters |
| 2 | (bytesize<<8) \| 4 |
| 3 | Output wchar buffer pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This retrieves the /Nintendo 3DS// path.


## FSPXI:GetSdmcFatFsError

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001B0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | FatFS error |


## FSPXI:GetSdmcSpeedInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00200000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Speed info |


## FSPXI:HasDirectory

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00140102] |
| 1 | Archive handle lower word |
| 2 | Archive handle upper word |
| 3 | Path type |
| 4 | Path size |
| 5 | (Path size << 8) \| 6 |
| 6 | Path data pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8, has directory |

# Description
Checks whether or not a directory exists in the given archive. The output u8 is set to 1 if the directory exists, and to 0 if the directory does not exist.


## FSPXI:HasFile

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00130102] |
| 1 | Archive handle lower word |
| 2 | Archive handle upper word |
| 3 | Path type |
| 4 | Path size |
| 5 | (Path size << 8) \| 6 |
| 6 | Path data pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8, has file |

# Description
Checks whether or not a file exists in the given archive. The output u8 is set to 1 if the file exists, and to 0 if the file does not exist.


## FSPXI:ImportIntegrityVerificationSeed

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00450002] |
| 1 | Always 0x00013006, for 0x130 size: (size<<8) \| 6 |
| 2 | Input IntegrityVerificationSeed pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# IntegrityVerificationSeed

| Offset | Size | Description |
|---|---|---|
| 0x0 | 0x10 | AES-CBC MAC over a SHA256 hash, which hashes the first 0x110-bytes of the cleartext SEED. |
| 0x10 | 0x120 | The nand/private/movable.sed, encrypted with AES-CBC using the above MAC for the counter. |

# Description
This decrypts the input SEED and verifies it with the input AES-CBC MAC, verifies the RSA-signature, then writes the data to nand/private/movable.sed.


## FSPXI:InitializeCtrFilesystem

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00410000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00410040] |
| 1 | Result code |


## FSPXI:IsSdmcDetected

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001C0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | bool detected |


## FSPXI:IsSdmcWritable

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001D0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | bool writable |


## FSPXI:OpenArchive

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001200C2] |
| 1 | Archive idcode |
| 2 | LowPath.Type |
| 3 | LowPath.Size |
| 4 | (LowPath.Size<<8) \| 4 |
| 5 | LowPath.Data pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Archive handle lower word |
| 3 | Archive handle upper word |


## FSPXI:OpenDirectory

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000101C2] |
| 1 | Transaction (usually 0) |
| 2 | Archive handle lower word |
| 3 | Archive handle upper word |
| 4 | LowPath.Type |
| 5 | LowPath.Size |
| 6 | (LowPath.Size<<8) \| 6 |
| 7 | LowPath.Data pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Directory handle lower word |
| 3 | Directory handle upper word |
| 4 | 4 |


## FSPXI:OpenFile

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000101C2] |
| 1 | Transaction (usually 0) |
| 2 | Archive handle lower word |
| 3 | Archive handle upper word |
| 4 | LowPath.Type |
| 5 | LowPath.Size |
| 6 | Open flags (see FS:OpenFile#OpenFlags) |
| 7 | Attributes (usually 0) |
| 8 | (LowPath.Size<<8) \| 6 |
| 9 | LowPath.Data pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | File handle lower word |
| 3 | File handle upper word |
| 4 | 4 |


## FSPXI:ReadDirectory

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001000C2] |
| 1 | Directory handle lower word |
| 2 | Directory handle upper word |
| 3 | Entry Count |
| 4 | ((EntryCount * 0x228) << 8) \| 4 |
| 5 | Entry Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Actual Entry Count |


## FSPXI:ReadFile

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00090142] |
| 1 | File handle lower word |
| 2 | File handle upper word |
| 3 | Offset lower word |
| 4 | Offset upper word |
| 5 | Size |
| 6 | (size << 8) \| 4 |
| 7 | Output buffer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Size read |
| 3 | 4 |


## FSPXI:ReadFileSHA256

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x004D01C4] |
| 1 | File handle lower word |
| 2 | File handle upper word |
| 3 | Offset lower word |
| 4 | Offset upper word |
| 5 | Size of read buffer |
| 6 | Alignment size (always 0x00001000) |
| 7 | Size of hashtable |
| 8 | (size of hashtable << 8) \| 6 |
| 9 | Pointer to hashtable |
| 10 | (size of read buffer << 8) \| 0x14 |
| 11 | Pointer to read buffer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Size read |
| 3 | 4 |

The data read are stored in the read buffer. For each 0x1000-byte block read, a SHA256 hash of the block is stored in the hashtable.

It is unknown how hashing behaves if the read offset/size are not aligned to a 0x1000-byte boundary.


## FSPXI:RenameDirectory

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00070244] |
| 1 | Transaction (usually 0) |
| 2 | Source archive lower word |
| 3 | Source archive upper word |
| 4 | SourcePath.Type |
| 5 | SourcePath.Size |
| 6 | Destination archive lower word |
| 7 | Destination archive upper word |
| 8 | DestinationPath.Type |
| 9 | DestinationPath.Size |
| 10 | (SourcePath.Size<<8) \| 6 |
| 11 | SourcePath.Data pointer |
| 12 | (DestinationPath.Size<<8) \| 6 |
| 13 | DestinationPath.Data pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FSPXI:RenameFile

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00030244] |
| 1 | Transaction (usually 0) |
| 2 | Source archive lower word |
| 3 | Source archive upper word |
| 4 | SourcePath.Type |
| 5 | SourcePath.Size |
| 6 | Destination archive lower word |
| 7 | Destination archive upper word |
| 8 | DestinationPath.Type |
| 9 | DestinationPath.Size |
| 10 | (SourcePath.Size<<8) \| 6 |
| 11 | SourcePath.Data pointer |
| 12 | (DestinationPath.Size<<8) \| 6 |
| 13 | DestinationPath.Data pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FSPXI:SendInitializeInfoTo9

# Request

  Header: Cmd=0x0036, Param=1, Xlat=0
- RUNNING_HW

# Response

  Header: Cmd=0x0036, Param=1, Xlat=0
- Result code

# Description
Initializes internal state (related to gamecard slot hardware?) in Process9 according to the given hardware type.


## FSPXI:SetFileSize

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000E0100] |
| 1 | Size lower word |
| 2 | Size upper word |
| 3 | File handle lower word |
| 4 | File handle upper word |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## FSPXI:StartDeviceMoveAsSource

# Request

| Index Word | Description |
|---|---|
| 0 | Header code, starting with 3.0.0-5: [0x004B0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-5 | This is from the stored 0x10-byte movable.sed keyY hash. |
| 6-9 | This is 0x10-bytes of random data. |

# Description
An u8 state flag must be zero when using this command, otherwise error-code 0xE02046EE is returned. This state flag is then set to value 1. The stored movable.sed keyY hash is then loaded, then 0x10-bytes of data is randomly generated.

The random data is used during system transfers for encrypting raw System Save Data archives (and probably more). See System Transfer for details.


## FSPXI:WriteFile

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000B0182] |
| 1 | File handle lower word |
| 2 | File handle upper word |
| 3 | Offset lower word |
| 4 | Offset upper word |
| 5 | Size |
| 6 | Flush flags |
| 7 | (Size << 8) \| 6 |
| 8 | Input buffer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Size written |
| 3 | 4 |


## FSPXI:WriteFileSHA256

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x004E0204] |
| 1 | File handle lower word |
| 2 | File handle upper word |
| 3 | Offset lower word |
| 4 | Offset upper word |
| 5 | Size of write buffer |
| 6 | Alignment size (always 0x00001000) |
| 7 | Size of hashtable |
| 8 | Flush flags |
| 9 | (size of hashtable << 8) \| 6 |
| 10 | Pointer to hashtable |
| 11 | (size of write buffer << 8) \| 0x14 |
| 12 | Pointer to write buffer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Size written |
| 3 | 4 |

The data written are stored in the write buffer. For each 0x1000-byte block written, a SHA256 hash of the block is stored in the hashtable.

It is unknown how hashing behaves if the write offset/size are not aligned to a 0x1000-byte boundary.
