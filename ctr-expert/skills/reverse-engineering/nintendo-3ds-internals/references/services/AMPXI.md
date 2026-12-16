# AMPXI — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 91 command pages, 37758 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## Aliases / redirects

- AMPXI:CompareDSiWareMovableSedHash → AMPXI:ValidateDSiWareMovableSedHash
- AMPXI:FinalizePendingTitles → AMPXI:DoCleanup
- AMPXI:FinishInstallToMedia → AMPXI:FinalizePendingTitles
- AMPXI:GetTitleStatusInfo → AMPXI:GetPendingTitleInfo
- AMPXI:GetTitleTemporaryInfo → AMPXI:GetTitleStatusInfo
- AMPXI:InstallTitleSetContentIndices → AMPXI:CreateImportContentContexts
- AMPXI:InstallTitlesFinish → AMPXI:CommitImportPrograms
- AMPXI:InstallTmd → AMPXI:InstallTmdWrite
- AMPXI:ValidateDSiWareMovableSedMAC → AMPXI:ValidateDSiWareSectionMAC
- AMPXI:WriteTmd → AMPXI:installTmd


## AMPXI:BeginInstallDSiWareExport

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x004E00C0] |
| 1-2 | u64, Title ID |
| 3 | u8, DSiWare Export Type |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x004E0040] |
| 1 | Result code |

# Description
This is used by AM:ImportTwlBackup, before any content sections are installed.

First, this checks the export type. If it isn't 5 or 11, this returns 0xE0C08028.

Then, this checks whether or not any ticket is installed for the DSiWare title to be imported. If none are found, this returns 0xD8A083FA.

After that, if the title being imported is already installed, it is deleted by using AMPXI:DeleteTitle.

Eventually, this ends up calling the internal equivalent of AMPXI:InstallTitleBegin.


## AMPXI:CheckContentRights

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x005600C0] |
| 1 | u64, Title ID |
| 2 | u16, Content Index |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | bool, Has Content Rights |


## AMPXI:CommitImportPrograms

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002A00C2] |
| 1 | MediaType |
| 2 | Title count |
| 3 | u8, Database (0 = title.db, 1 = tmp*.db) |
| 4 | (TitleCount * 8) << 8 \| 0x6 |
| 5 | Title IDs pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x002A0040] |
| 1 | Result code |


## AMPXI:CreateImportContentContexts

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00570042] |
| 1 | Content Index Count |
| 2 | ((Content Index Count * 2) << 8) \| 0x6 |
| 3 | u16*, Content Indices Input Buffer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## AMPXI:DecryptDSiWareData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00450108] |
| 1 | Input buffer size |
| 2 | Output buffer size |
| 3 | IV size (0x10) |
| 4 | (u8) DSiWare section index |
| 5 | (Input buffer size << 8) \| 0x6 |
| 6 | Input buffer pointer |
| 7 | (IV size << 8) \| 0x16 |
| 8 | Input IV buffer pointer |
| 9 | (Output buffer size << 8) \| 0x24 |
| 10 | Output buffer pointer |
| 11 | (IV size << 8) \| 0x34 |
| 12 | Output IV buffer pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00450041] |
| 1 | Result code |

# Description
This is used during AM:ImportTwlBackup.

The input IV is gotten from the block metadata at the end of each section.

This command will decrypt the input buffer using the given IV, size and DSiWare section index, and outputs the resulting IV after the decryption to be reused with this command to decrypt all data until the entire section has been read.


## AMPXI:DeleteAllExpiredUserPrograms

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00520040] |
| 1 | Media Type |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Deletes all non-system titles (whether CTR or TWL) for which there are currently no tickets installed.


## AMPXI:DeleteAllTemporaryPrograms

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00410000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Deletes all titles in nand:/dbs/tmp_t.db.


## AMPXI:DeleteAllTwlUserPrograms

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00510000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## AMPXI:DeleteContents

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x005E0102] |
| 1 | MediaType |
| 2-3 | u64, Title ID |
| 4 | Content count |
| 5 | (ContentCount * 2) << 8 \| 0x6 |
| 6 | Content indices pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x005E0040] |
| 1 | Result code |


## AMPXI:DeleteImportContentContexts

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00240102] |
| 1 | Import Content Context Count |
| 2 | Media Type |
| 3-4 | u64, Title ID |
| 5 | ((Import Content Context Count * 2) << 8) \| 0x6 |
| 6 | Import Content Context Indices Input Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## AMPXI:DeletePendingTitle

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002000C0] |
| 1 | MediaType |
| 2-3 | u64, Title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00200040] |
| 1 | Result code |


## AMPXI:DeletePendingTitles

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00070080] |
| 1 | MediaType |
| 2 | Flags (bit0 = non-system titles, bit1 = system titles) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00070040] |
| 1 | Result code |


## AMPXI:DeleteTicket

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000D0080] |
| 1-2 | u64, Title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x000D0040] |
| 1 | Result code |


## AMPXI:DeleteTicketId

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x004B0100] |
| 1-2 | u64, Ticket Title ID |
| 3-4 | u64, Ticket ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is similar to AMPXI:DeleteTicket except that this variant targets a specific ticket ID, rather than all tickets.


## AMPXI:DeleteTitle

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000400C0] |
| 1 | MediaType |
| 2-3 | u64, Title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00040040] |
| 1 | Result code |

# Description
This deletes the directory under /title for the specified title. Nothing under /dbs is deleted for the the title, except for the data stored in import.db for the title possibly.


## AMPXI:DoCleanup

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00400040] |
| 1 | MediaType |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00400040] |
| 1 | Result code |

# Description
Used by AM:DoCleanup.

This command checks the import.db on the specified media. All titles in the import.db that are not marked as pending (i.e. fully installed but not transferred to title.db) are deleted using the same internal code AMPXI:DeleteTitle uses.

For NAND, in addition to the above, the first thing this command does is recursively removing all directories under nand:/data that don't match the system ID0 (that is, all directories that are not nand:/data/. This deletion step, however, is not performed if a file exists at nand:/data/disabled.


## AMPXI:ExportDSiWare

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x004D0144] |
| 1-2 | u64, TWL Title ID |
| 3 | Path size |
| 4 | Working buffer size (usually 0x20000) |
| 5 | u8, DSiWare export type |
| 6 | (PathSize << 8) \| 0x4 |
| 7 | Path pointer |
| 8 | (WorkingBufferSize << 8) \| 0x14 |
| 9 | Working buffer pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x004D0040] |
| 1 | Result code |

# Description
This is used for exporting DSiWare. The UTF-16 input path is normally in the format "sdmc:/Nintendo 3DS///Nintendo DSiWare/<TitleID-Low.bin>", however this can be arbitrary.


## AMPXI:ExportLicenseTicket

TID high value must be 0x0004000D, otherwise this will return 0xE0E0803C.
# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00610142] |
| 1 | Ticket Data Size |
| 2-3 | u64, Ticket Title ID |
| 4-5 | u64, Ticket ID |
| 6 | (Ticket Data Size << 8) \| 0x4 |
| 7 | Ticket Data Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Actual Ticket Data Size |


## AMPXI:ExportTicketWrapped

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x006D0184] |
| 1 | Crypted ticket buffer length |
| 2 | 256 |
| 3-4 | u64, Title ID |
| 5-6 | u64, Ticket ID |
| 7 | (CryptedTicketBufferLength << 8) \| 0x4 |
| 8 | Crypted ticket buffer output pointer |
| 9 | (256 << 8) \| 0x14 |
| 10 | Wrapped AES key/IV buffer (size 256) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x006D00C1] |
| 1 | Result code |
| 2 | Output crypted ticket buffer length |
| 3 | Output wrapped AES key/IV length (should be 256) |

# Description
This function gets a 32 byte buffer using the internal P9 PRNG function; first 16 bytes is used as AES-CBC key and last 16 bytes is used as IV.

Next, it searches through tickets looking for one with provided ticketID, returns 0xD8808040 if not found;

Next, it reads the ticket, 0x8000 bytes at a time, into a 0x8000-byte stack buffer, after each read that buffer is crypted using that randomly generated key/IV, then written into the first output buffer;

Finally, it encrypts the AES key/IV with RSA-2048 PKCS1; using a new public key stored in P9 .rodata; and writes the crypted output into the second output buffer.


## AMPXI:FindContentInfos

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00590104] |
| 1 | MediaType |
| 2-3 | u64, Title ID |
| 4 | Content count |
| 5 | (ContentCount * 2) << 8 \| 0x6 |
| 6 | Content indices pointer |
| 7 | (ContentCount * 24) << 8 \| 0x14 |
| 8 | Content Infos pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00590040] |
| 1 | Result code |

# Content Info
Size: 0x18


## AMPXI:FindCurrentContentInfos

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x005C0044] |
| 1 | Content Info Count |
| 2 | ((Content Info Count * 2) << 8) \| 0x6 |
| 3 | Content Info Indices Input Pointer |
| 4 | ((Content Info Count * 0x18) << 8) \| 0x14 |
| 5 | Content Infos Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x005C0041] |
| 1 | Result code |


## AMPXI:GetCTCert

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x003B0042] |
| 1 | Output size |
| 2 | (Size << 8) \| 0x4 |
| 3 | Output pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x003B0080] |
| 1 | Result code |
| 2 | Output s32. Internal pxi:am9 result code. |

# Description
This returns the CTCert 0x180-byte certificate for the current system. The size must match 0x180, otherwise Process9 executes svcBreak.


## AMPXI:GetCurrentImportContentContextList

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00260042] |
| 1 | Import Content Context Count |
| 2 | ((Import Content Context Count * 2) << 8) \| 0x4 |
| 3 | Import Content Context Indices Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of Read Import Content Context Indices |


## AMPXI:GetCurrentImportContentContexts

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00270044] |
| 1 | Import Content Context Count |
| 2 | ((Import Content Context Count * 2) << 8) \| 0x6 |
| 3 | Import Content Context Indices Input Pointer |
| 4 | ((Import Content Context Count * 0x18) << 8) \| 0x14 |
| 5 | Import Content Contexts Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## AMPXI:GetDeviceID

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x003C0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x003C00C0] |
| 1 | Result code |
| 2 | ? |
| 3 | Device ID |


## AMPXI:GetDSiWareExportSize

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x004F00C0] |
| 1-2 | u64, TWL Title ID |
| 3 | u8, DSiWare export type |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x004F0080] |
| 1 | Result code |
| 2 | Total size for the DSiWare export .bin |

# Description
This obtains the total size of the DSiWare export .bin for the specified title, using data loaded from NAND. When NATIVE_FIRM uses the input export type, the type value must be 0, 7, or 12.


## AMPXI:GetImportContentContextList

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00220102] |
| 1 | Import Content Context Count |
| 2 | Media Type |
| 3-4 | u64, Title ID |
| 5 | ((Import Content Context Count * 2) << 8) \| 0x4 |
| 6 | Import Content Context Indices Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of Read Import Content Context Indices |


## AMPXI:GetImportContentContexts

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00230104] |
| 1 | Import Content Context Count |
| 2 | Media Type |
| 3-4 | u64, Title ID |
| 5 | ((Import Content Context Count * 2) << 8) \| 0x6 |
| 6 | Import Content Context Indices Input Pointer |
| 7 | ((Import Content Context Count * 0x18) << 8) \| 0x14 |
| 8 | Import Content Contexts Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## AMPXI:GetInternalTitleLocationInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x006400C0] |
| 1 | Media Type |
| 2-3 | u64, Title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-9 | Internal Title Location Info |


## AMPXI:GetItemRights

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x006801C2] |
| 1 | Rights Size |
| 2 | Rights type, valid values range from 1 to 6, including 1 and 6) |
| 3-4 | u64, Ticket Title ID |
| 5-6 | u64, Ticket ID |
| 7 | Offset |
| 8 | (Rights Size << 8) \| 0x4 |
| 9 | Rights Output Buffer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Total number of rights records |
| 3 | Next records offset |


## AMPXI:GetNumContentInfos

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x005800C0] |
| 1 | MediaType |
| 2-3 | u64, Title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00580080] |
| 1 | Result code |
| 2 | Content count |


## AMPXI:GetNumCurrentContentInfos

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x005B0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of Content Infos |


## AMPXI:GetNumCurrentImportContentContexts

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00250000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of Current Import Content Contexts |

# Description
Returns the number of import content contexts that are active for the current title installation.


## AMPXI:GetNumExistingContentInfos

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x006A00C0] |
| 1 | Media Type |
| 2-3 | u64, Title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of Existing Content Infos |

# Description
Reads the number of existing (installed) contents for a given title from the content metadata (CMD).


## AMPXI:GetNumImportContentContexts

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002100C0] |
| 1 | Media Type |
| 2-3 | u64, Title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of Import Content Contexts |


## AMPXI:GetNumTicketIds

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00490080] |
| 1-2 | u64, Ticket Title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of Ticket IDs |


## AMPXI:GetNumTicketsOfProgram

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x005F0080] |
| 1-2 | u64, Title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x005F0080] |
| 1 | Result code |
| 2 | Number of Tickets |


## AMPXI:GetPendingTitleCount

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001D0080] |
| 1 | MediaType |
| 2 | Status mask (bit0 = include installing, bit1 = include awaiting finalization) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x001D0080] |
| 1 | Result code |
| 2 | Pending title count |

# Description
Gets the number of titles that are currently pending installation.


## AMPXI:GetPendingTitleInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001F0084] |
| 1 | Title count |
| 2 | MediaType |
| 3 | (TitleCount * 8) << 8 \| 4 |
| 4 | Title IDs input pointer |
| 5 | (TitleCount * 24) << 8 \| 0x14 |
| 6 | Title Infos output pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x001F0040] |
| 1 | Result code |

# Description
Gets information on titles that are currently pending installation.

# Title info
Each entry in the buffer is 24 bytes, some contents are currently unknown.

| Offset | Size | Description |
|---|---|---|
| 0 | 8 | Title id |
| 8 | 2 | Title version |
| 10 | 2 | Status |
| 12 | 4 | Title type |
| 16 | 8 | Unknown |

# Title status

| Status | Description |
|---|---|
| 0x0002 | Title was aborted. |
| 0x0003 | Title was saved successfully, but not installed yet. |
| 0x0802 | Title install in progress. |
| 0x0803 | Title awaiting finalization. |


## AMPXI:GetPendingTitleList

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001E00C2] |
| 1 | Title count |
| 2 | MediaType |
| 3 | Status mask (bit0 = include installing, bit1 = include awaiting finalization) |
| 3 | (TitleCount * 8) << 8 \| 4 |
| 4 | Title IDs output pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x001E0080] |
| 1 | Result code |
| 2 | Number of entries returned |

# Description
Gets a list of title IDs that are currently pending installation.


## AMPXI:GetPersonalizedTicketInfoList

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x004C0042] |
| 1 | Ticket Count |
| 2 | ((Ticket Count * 0x18) << 8) \| 0x4 |
| 3 | Ticket Infos Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of Read Ticket Infos |

# Description
Returns Ticket Info structures for user titles (excluding CTR or TWL system titles, and also DLP child titles). In addition, the ticket console ID is checked and tickets with a console ID = 0 (meaning Common ETickets, for system titles, or preinstalls) are skipped.


## AMPXI:GetTicketCount

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000E0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x000E0080] |
| 1 | Result code |
| 2 | Total ticket count |


## AMPXI:GetTicketIdList

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x004A0102] |
| 1 | Ticket ID Count |
| 2-3 | u64, Ticket Title ID |
| 4 | bool, ? |
| 5 | ((Ticket ID Count * 8) << 8) \| 0x4 |
| 6 | Ticket IDs Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of Read Ticket IDs |


## AMPXI:GetTicketLimitInfos

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00620044] |
| 1 | Ticket Count |
| 2 | ((Ticket Count * 8) << 8) \| 0x4 |
| 3 | Ticket Title IDs Input Pointer |
| 4 | ((Ticket Count * 0x10) << 8) \| 0x14 |
| 5 | Ticket Limit Infos Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## AMPXI:GetTicketList

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000F0082] |
| 1 | Title count |
| 2 | Offset |
| 3 | (TitleCount * 8) << 8 \| 0x4 |
| 4 | Title IDs pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x000F0080] |
| 1 | Result code |
| 2 | Total tickets retrieved |


## AMPXI:GetTitleCount

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00010040] |
| 1 | MediaType |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00010080] |
| 1 | Result code |
| 2 | Title count |


## AMPXI:GetTitleExtDataId

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000600C0] |
| 1 | MediaType |
| 2-3 | u64, Title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x000600C0] |
| 1 | Result code |
| 2-3 | u64, ExtData ID |


## AMPXI:GetTitleInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00030084] |
| 1 | MediaType |
| 2 | Title count |
| 3 | (TitleCount * 8) << 8 \| 6 |
| 4 | Title IDs input pointer |
| 5 | (TitleCount * 24) << 8 \| 0x14 |
| 6 | Title Infos output pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00030040] |
| 1 | Result code |

# Title info
Each entry in the buffer is 24 bytes, some contents are currently unknown.

| Offset | Size | Description |
|---|---|---|
| 0 | 8 | Title id |
| 8 | 8 | Unknown |
| 16 | 2 | Version |
| 18 | 2 | Unknown |
| 20 | 4 | Title type |


## AMPXI:GetTitleList

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00020082] |
| 1 | Title count |
| 2 | MediaType |
| 3 | (TitleCount * 8) << 8 \| 4 |
| 4 | Title IDs output pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00020080] |
| 1 | Result code |
| 2 | Number of entries returned |


## AMPXI:GetTitleProductCode

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000500C0] |
| 1 | MediaType |
| 2-3 | u64, Title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00050140] |
| 1 | Result code |
| 2-5 | Product code |


## AMPXI:GetTWLPartitionInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00540000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-9 | TWLPartitionInfo |

# TWLPartitionInfo

| Offset | Size | Description |
|---|---|---|
| 0x00 | 0x8 | u64, Total Capacity |
| 0x08 | 0x8 | u64, Total Free Space |
| 0x10 | 0x8 | u64, Titles Capacity |
| 0x18 | 0x8 | u64, Titles Free Space |


## AMPXI:GetTwlProgramListForReboot

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00500044] |
| 1 | Title Count |
| 2 | ((Title Count * 8) << 8) \| 0x4 |
| 3 | Title IDs Output Pointer |
| 4 | ((Title Count * 4) << 8) \| 0x14 |
| 5 | Content IDs Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of Read Entries |

# Description
Returns a list of TWL title IDs (0003XXXXXXXXXXXX) along with the content ID of the content with content index 0 for each of them.


## AMPXI:InitializeTitleDatabase

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00470080] |
| 1 | MediaType (must be SD) |
| 2 | u8, Overwrite (0 = don't overwrite, 1 = overwrite) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00470040] |
| 1 | Result code |

# Description
This creates the /dbs title.db and import.db images, only media type "SD" is allowed.


## AMPXI:InstallContentAbort

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001A0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x001A0040] |
| 1 | Result code |

# Description
Aborts active content import initialized by AMPXI:InstallContentBegin or resumed by AMPXI:InstallContentResume.

Cannot be resumed with AMPXI:InstallContentResume later.


## AMPXI:InstallContentBegin

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00170040] |
| 1 | Content ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00170040] |
| 1 | Result code |


## AMPXI:InstallContentFinish

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001C0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x001C0040] |
| 1 | Result code |


## AMPXI:InstallContentResume

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001B0040] |
| 1 | Content ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x001B00C0] |
| 1 | Result code |
| 2-3 | u64, Resume offset |


## AMPXI:InstallContentStop

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00190000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00190040] |
| 1 | Result code |

# Description
Stops active content import initialized by AMPXI:InstallContentBegin or resumed by AMPXI:InstallContentResume.

The import is not cancelled and can later be resumed with AMPXI:InstallContentResume.


## AMPXI:InstallContentWrite

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00180042] |
| 1 | Content chunk size |
| 2 | (ContentChunkSize << 8) \| 6 |
| 3 | Chunk data input pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00180040] |
| 1 | Result code |

# Content Chunk Data
The content chunk data is the content downloaded from the Nintendo NUS distribution server, in chunks of 16KB or less.


## AMPXI:InstallFIRM

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00080080] |
| 1-2 | u64, Title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00080040] |
| 1 | Result code |

# Description
This installs the data loaded from the specified FIRM title's NCCH ExeFS, to the NAND FIRM partitions. The titleID uniqueID must be zero, therefore only NATIVE_FIRM can be installed with this command. When the firm0 partition is not corrupted, firm1 is written first. Otherwise when firm0 is corrupted, firm0 is written first.


## AMPXI:InstallTikAbort

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000B0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x000B0040] |
| 1 | Result code |


## AMPXI:InstallTikBegin

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00090000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00090040] |
| 1 | Result code |


## AMPXI:InstallTikFinish

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000C0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x000C0040] |
| 1 | Result code |


## AMPXI:InstallTikWrite

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000A0042] |
| 1 | Size |
| 2 | (Size << 8) \| 0x6 |
| 3 | Data pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x000A0040] |
| 1 | Result code |


## AMPXI:InstallTitleAbort

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00280000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00280040] |
| 1 | Result code |

# Description
Aborts active title import initialized by AMPXI:InstallTitleBegin or resumed by AMPXI:InstallTitleResume.

Cannot be resumed with AMPXI:InstallTitleResume later.


## AMPXI:InstallTitleBegin

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00100100] |
| 1 | MediaType |
| 2-3 | u64, Title ID |
| 4 | (u8) Database type, 0 = TitleDB, 1 = TempDB |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00100040] |
| 1 | Result code |


## AMPXI:InstallTitleBeginForOverwrite

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x006C00C0] |
| 1 | MediaType |
| 2-3 | u64, Title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x006C0040] |
| 1 | Result code |


## AMPXI:InstallTitleFinish

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00290000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00290040] |
| 1 | Result code |


## AMPXI:InstallTitleResume

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001200C0] |
| 1 | MediaType |
| 2-3 | u64, Title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00120040] |
| 1 | Result code |


## AMPXI:InstallTitlesFinishFIRM

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00420142] |
| 1 | MediaType |
| 2 | Title count |
| 3-4 | FIRM Title ID |
| 5 | u8, Database (0 = title.db, 1 = tmp*.db) |
| 6 | (TitleCount * 8) << 8 \| 0x6 |
| 7 | Title IDs pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00420040] |
| 1 | Result code |


## AMPXI:InstallTitleStop

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00110000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00110040] |
| 1 | Result code |

# Description
Stops active title import initialized by AMPXI:InstallTitleBegin or resumed by AMPXI:InstallTitleResume.

The import is not cancelled and can later be resumed with AMPXI:InstallTitleResume.


## AMPXI:InstallTmdAbort

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00150000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00150040] |
| 1 | Result code |


## AMPXI:InstallTmdBegin

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00130000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00130040] |
| 1 | Result code |


## AMPXI:InstallTmdFinish

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00160040] |
| 1 | u8, ? |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00160040] |
| 1 | Result code |


## AMPXI:InstallTmdWrite

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00140042] |
| 1 | TMD size |
| 2 | (TMDSize << 8) \| 6 |
| 3 | TMD data input pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00140040] |
| 1 | Result code |


## AMPXI:IsDataTitleInUse

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x006900C0] |
| 1 | MediaType |
| 2-3 | u64, Title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00690080] |
| 1 | Result code |
| 2 | u8, In use (0 = not in use, 1 = in use) |

# Description
Returns whether or not the given title is currently opened for access at least once.


## AMPXI:IsImportDatabaseInitialized

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x003F0040] |
| 1 | Media Type |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x003F0080] |
| 1 | Result code |
| 2 | u8, isInitialized? |

# Description
Returns whether cleanup is required. In general, this checks the import.db for the specified media type. If any entries are found that are marked as fully installed (not pending), this returns true.

However, for NAND, this first checks whether a) nand:/data contains more than one file/directory, and b) whether nand:/data/ exists. If either of these conditions are met, this returns true without further checking the NAND import database.


## AMPXI:ListContentInfos

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x005A0142] |
| 1 | Content count |
| 2 | MediaType |
| 3-4 | u64, Title ID |
| 5 | Start Index? |
| 6 | (ContentCount * 24) << 8 \| 0x4 |
| 7 | Content Infos pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x005A0080] |
| 1 | Result code |
| 2 | Number of content infos returned |

# Content Info
Size: 0x18


## AMPXI:ListCurrentContentInfos

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x005D0082] |
| 1 | Content Info Count |
| 2 | Offset |
| 3 | ((Content Info Count * 0x18) << 8) \| 0x4 |
| 4 | Content Infos Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of Read Content Infos |


## AMPXI:ListDataTitleTicketInfos

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00600102] |
| 1 | Ticket count |
| 2-3 | u64, Title ID |
| 4 | Start Index? |
| 5 | (TicketCount * 24) << 8 \| 0x4 |
| 6 | Ticket Infos pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00600080] |
| 1 | Result code |
| 2 | Number of ticket infos returned |

# Ticket Info
Size: 0x18


## AMPXI:ListExistingContentInfos

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x006B0142] |
| 1 | Content Count |
| 2 | Media Type |
| 3-4 | u64, Title ID |
| 5 | Offset |
| 6 | ((Content Count * 0x18) << 8) \| 0x4 |
| 7 | Content Infos Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x006B0081] |
| 1 | Result code |
| 2 | Number of Read Content Infos |


## AMPXI:MigrateAGBtoSAV

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x006500C0] |
| 1 | Media type |
| 2-3 | u64, title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00650040] |
| 1 | Result code |

# Description
This reads the raw AGB partition and exports .SAV files to SD card. See 3DS Virtual Console for more info.

Process9 immediately returns 0 (and skips the rest of the function) if CFG_BOOTENV is not AGB.


## AMPXI:ReloadDBS

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00480040] |
| 1 | MediaType (must be SD) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00480080] |
| 1 | Result code |
| 2 | u8, Availability (0 = unavailable, 1 = available) |

# Description
This reloads the /dbs .db images into memory, specifically the SD card title.db and import.db.


## AMPXI:SetCertificate

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x003E0042] |
| 1 | Certificate size |
| 2 | (CertificateSize << 8) \| 0x6 |
| 3 | Certificate pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x003E0040] |
| 1 | Result code |

# Description
This internally calls AMPXI:SetCertificates with the provided certificate as the first certificate and the remaining parameters as 0s.


## AMPXI:SetCertificates

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x003D0108] |
| 1 | First certificate size |
| 2 | Second certificate size |
| 3 | Third certificate size |
| 4 | Fourth certificate size |
| 5 | (FirstCertificateSize << 8) \| 0x6 |
| 6 | First certificate pointer |
| 7 | (SecondCertificateSize << 8) \| 0x16 |
| 8 | Second certificate pointer |
| 9 | (ThirdCertificateSize << 8) \| 0x26 |
| 10 | Third certificate pointer |
| 11 | (FourthCertificateSize << 8) \| 0x36 |
| 12 | Fourth certificate pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x003D0040] |
| 1 | Result code |


## AMPXI:Sign

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00390146] |
| 1 | 0x3C (Signature output size) |
| 2 | 0x180 (Certificate output size) |
| 3-4 | u64, Title id |
| 5 | Data input size |
| 6 | (Input size << 8) \| 0x6 |
| 7 | Data input pointer |
| 8 | (0x3C << 8) \| 0x14 |
| 9 | Signature output pointer |
| 10 | (0x180 << 8) \| 0x24 |
| 11 | Certificate output pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | AM internal error value (? Treated like an error value by NIM) |

# Description
Signs given data with ECC, returning generated signature and certificate.

Certificate is signed with ECDSA with SHA256 and holds an ECC public key.
Signed with the device certificate.
ECC public key on certificate appears to be randomly generated on call(?).

Used by NIM to sign a message that's not sent over SOAP, however the device certificate, output signature and output certificate of the message are.


## AMPXI:UpdateImportContentContexts

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00630042] |
| 1 | Import Content Context Count |
| 2 | ((Import Content Context Count * 2) << 8) \| 0x6 |
| 3 | Import Content Context Indices Input Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is similar to AMPXI:CreateImportContentContexts, with a key difference: this must be called after finishing the TMD installation but not while a content import is active. Furthermore, this will replace the existing entry for the title in import.db with a fresh entry - as if AMPXI:InstallTitleBegin was called. After that, this follows the same flow as AMPXI:CreateImportContentContexts, by creating new import content contexts for the given content indices.


## AMPXI:ValidateDSiWareMovableSedHash

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00530084] |
| 1 | Buf0 size (must be 0x10) |
| 2 | Buf1 size (must be 0x20) |
| 3 | (Buf0Size << 8) \| 0x4 |
| 4 | Buf0 pointer |
| 5 | (Buf1Size << 8) \| 0x14 |
| 6 | Buf1 pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00530040] |
| 1 | Result code |

# Description
This calculates a SHA-256 hash over the 0x130-byte data from FSPXI:ExportIntegrityVerificationSeed. When the calculated hash matches the hash stored in buf1, result-code 0xC8A0802E is returned, otherwise result-code 0xC8A0802F is returned.

The 0x10-byte buf0 data is copied to internal memory, however this data is not used after it's copied. This command is used by AM module to verify the hash stored in the DSiWare export header, when AM uses this command buf0 contains the encrypted AES block from the header.


## AMPXI:ValidateDSiWareSectionMAC

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x005500C4] |
| 1 | Buf0 size (must be 0x10) |
| 2 | Buf1 size (must be 0x20) |
| 3 | u8, DSiWare section index |
| 4 | (Buf0Size << 8) \| 0x4 |
| 5 | Buf0 pointer |
| 6 | (Buf1Size << 8) \| 0x14 |
| 7 | Buf1 pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00550040] |
| 1 | Result code |

# Description
This calculates an AES MAC over the 0x20-byte buf1 SHA-256 hash. When this MAC matches the MAC stored in buf0, result-code 0 is returned, otherwise an error is returned. This is used by AM module to verify the DSiWare section's metadata MAC after decrypting the payload data.


## AMPXI:VerifyDSiWareFooter

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x004301C8] |
| 1-2 | u64, TWL Title ID (from header) |
| 3 | Data size |
| 4 | ECDSA signature size (must be 0x3C) |
| 5 | CTCert size (must be 0x180) |
| 6 | APCert size (must be 0x180) |
| 7 | u8, DSiWare export section index |
| 8 | (DataSize << 8) \| 0x6 |
| 9 | Data pointer (contains hashes from footer) |
| 10 | (ECDSASignatureSize << 8) \| 0x16 |
| 11 | ECDSA signature pointer (signs data) |
| 12 | (CTCertSize << 8) \| 0x26 |
| 13 | CTCert pointer (from footer) |
| 14 | (APCertSize << 8) \| 0x36 |
| 15 | APCert pointer (from footer) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00430040] |
| 1 | Result code |

# Description
This verifies the ECDSA signature and certificates from the DSiWare export footer. The input CTCert is verified with a DER stored in NATIVE_FIRM, separate DERs are used for retail and dev/debug.

When the running NATIVE_FIRM only supports DSiWare exports format v1, the max data size is 0xC0, otherwise the max size is 0x1C0.


## AMPXI:WriteTWLSavedata

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00460182] |
| 1-2 | u64, TWL Title ID |
| 3 | Input size |
| 4 | NAND file offset |
| 5 | u8, Section type. See below. |
| 6 | u8, Operation. Must be 5 or 11. |
| 7 | (Size << 8) \| 6 |
| 8 | Input pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00460040] |
| 1 | Result code |

# Section types

| Section type | Allowed with operation type | Written filename | Normal filename |
|---|---|---|---|
| 5 | Both | "public.new" | "public.sav" |
| 6 | Both | "banner.new" | "banner.sav" |
| 7 | 11 | "private.new" | "private.sav" |

# Description
This writes the specified input plaintext buffer data to the specified TWL-NAND title raw ".new" file. The file which is written to in NAND depends on the section_type.

The ".new" files written by this are moved to the regular filenames by AMPXI:InstallTitlesFinish / other install-finish command(s).

When used with sections which the title doesn't actually use, this command returns 0, but after the DSiWare import is all finished the .sav/.new files for those sections don't exist under the NAND data/. The filesizes are also set to the sizes used by the title by the time the import is finished(trying to write larger savedata with this command doesn't change the final filesize in NAND).
