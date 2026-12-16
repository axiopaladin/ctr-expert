# AM — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 83 command pages, 33888 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## Aliases / redirects

- AM:AbortCIAInstall → AM:CancelImportProgram
- AM:CloseCIA → AM:EndImportProgramWithoutCommit
- AM:CloseCIAFinalizeInstall → AM:EndImportProgram
- AM:DeleteAllPendingTitles → AM:DeleteAllImportContexts
- AM:DeleteApplicationTitle → AM:DeleteUserProgram
- AM:DeleteContents → AM:DeleteDLCContents
- AM:DeletePendingSystemTitles → AM:DeleteAllPendingTitles
- AM:DeletePendingTitle → AM:DeleteImportTitleContext
- AM:DeletePendingTitles → AM:DeleteAllImportContextsFiltered
- AM:DeleteTitle → AM:DeleteProgram
- AM:ExportDSiWare → AM:ExportTwlBackup
- AM:FinalizeInstallCIA → AM:FinalizeTitlesInstall
- AM:FinalizePendingTitles → AM:DoCleanup
- AM:FinalizeTitlesInstall → AM:CommitImportPrograms
- AM:FindContentInfos → AM:FindDLCContentInfos
- AM:FinishInstallToMedia → AM:FinalizePendingTitles
- AM:GetCiaCoreVersion → AM:GetCoreVersionFromCia
- AM:GetCiaDependencies → AM:GetDependencyListFromCia
- AM:GetCiaFileInfo → AM:GetProgramInfoFromCia
- AM:GetCiaIcon → AM:GetSystemMenuDataFromCia
- AM:GetCiaMetaOffset → AM:GetTransferSizeFromCia
- AM:GetCiaMetaSection → AM:GetMetaDataFromCia
- AM:GetCiaMetaSize → AM:GetMetaSizeFromCia
- AM:GetCiaRequiredSpace → AM:GetRequiredSizeFromCia
- AM:GetDSiWareExportSize → AM:CalcTwlBackupSize
- AM:GetDataTitleInfos → AM:GetDLCTitleInfos
- AM:GetDeviceID → AM:GetDeviceId
- AM:GetItemRights → AM:GetDLCOrLicenseItemRights
- AM:GetNumContentInfos → AM:GetDLCContentInfoCount
- AM:GetNumDataTitleTickets → AM:GetDLCOrLicenseNumTickets
- AM:GetNumExistingContentInfosSystem → AM:GetNumExistingContentInfos
- AM:GetPendingTitleCount → AM:GetNumImportTitleContextsFiltered
- AM:GetPendingTitleInfo → AM:GetImportTitleContexts
- AM:GetPendingTitleList → AM:GetImportTitleContextListFiltered
- AM:GetTWLPartitionInfo → AM:GetTwlArchiveResourceInfo
- AM:GetTicketCount → AM:GetNumTickets
- AM:GetTitleCount → AM:GetNumPrograms
- AM:GetTitleExtDataId → AM:GetStorageId
- AM:GetTitleInfo → AM:GetProgramInfos
- AM:GetTitleList → AM:GetProgramList
- AM:GetTitleProductCode → AM:GetProductCode
- AM:ImportDSiWare → AM:ImportTwlBackup
- AM:Initialize → AM:GetSystemUpdaterMutex
- AM:InstallFIRM → AM:UpdateFirmwareTo
- AM:InstallNATIVEFIRM → AM:UpdateFirmwareAuto
- AM:InstallTitlesFinish → AM:CommitImportProgramsAndUpdateFirmwareAuto
- AM:IsDataTitleInUse → AM:IsDLCTitleInUse
- AM:IsExternalTitleDatabaseInitialized → AM:ReloadSDTitleDatabase
- AM:ListContentInfos → AM:ListDLCContentInfos
- AM:ListDataTitleTicketInfos → AM:ListDLCOrLicenseTicketInfos
- AM:ListExistingContentInfosSystem → AM:ListExistingContentInfos
- AM:MigrateAGBtoSAV → AM:PerpetuateAgbSaveData
- AM:QueryAvailableExternalTitleDatabase → AM:QueryAvailableTitleDatabase
- AM:ReloadDBS → AM:QueryAvailableExternalTitleDatabase
- AM:StartInstallCIA → AM:BeginImportProgram
- AM:StartInstallCIADB0 → AM:StartInstallCIA
- AM:StartInstallCIADB1 → AM:StartInstallDlpChildCIA
- AM:StartInstallDlpChildCIA → AM:BeginImportProgramTemporarily


## AM:BeginImportProgram

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04020040] |
| 1 | Media Type |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | 0x10 |
| 3 | CIA Handle |

# Description
Returns a file handle to which CIA data is to be written using AM:File services. This appears to only allocate+initialize a CIA object in AM module state, etc: nothing more is done by this command it seems. This sets the u8 database type used for installation to value 0 for title.db.


## AM:BeginImportProgramForOverWrite

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04180040] |
| 1 | Media Type |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | 0x10 |
| 3 | CIA Handle |


## AM:BeginImportProgramTemporarily

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04030000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | 0x10 |
| 3 | CIA Handle |

# Description
Similar to AM:BeginImportProgram, except sets the database type to 1 for tmp*.db and the mediatype to NAND.


## AM:BeginImportSystemProgram

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04190000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | 0x10 |
| 3 | CIA Handle |


## AM:CalcTwlBackupSize

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001A00C0] |
| 1-2 | u64, TWL Title ID |
| 3 | u8, Export Type |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Total Backup Size |

# Description
This is a wrapper for AMPXI:GetDSiWareExportSize.


## AM:CancelImportProgram

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04040002] |
| 1 | 0x10 |
| 2 | CIA Handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## AM:CheckContentRights

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002500C0] |
| 1-2 | u64, Title ID |
| 3 | u16, Content Index |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | bool, Has Content Rights |

# Description
Wraps AMPXI:CheckContentRights.


## AM:CheckContentRightsIgnorePlatform

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002D00C0] |
| 1 | u64, Title ID |
| 2 | u16, Content Index |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | bool, Has Content Rights |

# Description
Checks the ticket for the given title and returns whether or not the user has the right to use a certain content, with special handling for New3DS title IDs:

If the given title ID is a CTR title ID, this first sets the New3DS bit (e.g. 0004013800000002 -> 0004013820000002). If the New3DS version was not found or no rights were found, it falls back to the given title ID.

For TWL title IDs however there is no special handling and the command acts exactly like AM:CheckContentRights.


## AM:CheckDemoLaunchRights

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04150080] |
| 1-2 | u64, Title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | bool, Has Demo Launch Right |


## AM:CommitImportPrograms

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x040700C2] |
| 1 | Media Type |
| 2 | Title count |
| 3 | u8, cleanup (0 = no cleanup, 1 = cleanup) |
| 4 | ((Title Count * 8) << 4) \| 0xA |
| 5 | Title IDs Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
The input parameters for this are the same as AMNet:InstallTitlesFinish. This is an interface for AMPXI command 0x002A00C2. The AMPXI command used here only finalizes the install in the database, the now-unused files under /title for the title(s) are not deleted by this. These files are deleted later.


## AM:CommitImportProgramsAndUpdateFirmwareAuto

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x040E00C2] |
| 1 | Media Type |
| 2 | Title count |
| 3 | u8, cleanup (0 = no cleanup, 1 = cleanup) |
| 4 | ((Title Count * 8) << 4) \| 0xA |
| 5 | Title IDs Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is the same as AMNet:CommitImportTitlesAndUpdateFirmwareAuto.


## AM:DeleteAllExpiredUserPrograms

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001F0040] |
| 1 | Media Type |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

Wraps AMPXI:DeleteAllExpiredUserPrograms.


## AM:DeleteAllImportContexts

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00150040] |
| 1 | Media Type |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This calls AM:DeleteAllImportContextsFiltered with filter 0xFFFFFFFF.


## AM:DeleteAllImportContextsFiltered

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00220080] |
| 1 | Media Type |
| 2 | Filter (bit0 = non-system titles, bit1 = system titles) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## AM:DeleteAllTemporaryPrograms

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00160000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Wraps AMPXI:DeleteAllTemporaryPrograms.


## AM:DeleteAllTwlUserPrograms

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001D0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Wraps AMPXI:DeleteAllTwlUserPrograms.


## AM:DeleteDLCContents

TID high value must be 0x0004008C, otherwise error 0xE0E0803C is returned.

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x10040102] |
| 1 | Media Type |
| 2-3 | u64, Title ID |
| 4 | Content Count |
| 5 | ((Content Count * 2) << 4) \| 0xA |
| 6 | Content Indices Input Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## AM:DeleteImportContentContexts

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00120102] |
| 1 | Import Content Context Count |
| 2 | Media Type |
| 3-4 | u64, Title ID |
| 5 | ((Import Content Context Count * 2) << 4) \| 0xA |
| 6 | Import Content Context Indices Input Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Wraps AMPXI:DeleteImportContentContexts.


## AM:DeleteImportTitleContext

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000E00C0] |
| 1 | Media Type |
| 2-3 | u64, Title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x000E0040] |
| 1 | Result code |


## AM:DeleteProgram

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x041000C0] |
| 1 | Media Type |
| 2-3 | u64, Title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is an interface for AMPXI:DeleteTitle.


## AM:DeleteTicket

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00070080] |
| 1-2 | u64, Ticket Title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Deletes all tickets for a specific title.


## AM:DeleteUserProgram

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000400C0] |
| 1 | Media Type |
| 2-3 | u64, Title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is an interface for AMPXI:DeleteTitle. This is the same as AM:DeleteProgram, except for this command AM module checks the titleID-high before using the PXIAM command. AM module will return error 0xE0E0802C when the input TWL/CTR titleID-high has the system-title bit set(bit4 for CTR, bit0 for TWL).


## AM:DeleteUserProgramsAtomically

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00290082] |
| 1 | Media Type |
| 2 | Title Count |
| 3 | ((Title Count * 8) << 4) \| 0xA |
| 4 | Title IDs Input Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Wraps AMPXI:DeleteProgramsAtomically, but imposes a restriction on the title IDs such that system titles (CTR or TWL) are not allowed.


## AM:DoCleanup

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00140040] |
| 1 | Media Type |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is about the same as AMNet:InstallTitlesFinish, except the title ID list used here is every title which needs to have installation finalized.

This is a wrapper for AMPXI:FinalizePendingTitles.


## AM:EndImportProgram

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04050002] |
| 1 | 0x10 |
| 2 | CIA Handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Executes the function for AM:EndImportProgramWithoutCommit, then uses AM:CommitImportPrograms for this title. For AM:CommitImportPrograms, this loads the media type from the AM module CIA object-state, the second u8 for that command is set to value 1.


## AM:EndImportProgramWithoutCommit

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04060002] |
| 1 | 0x10 |
| 2 | CIA Handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Closes the CIA file handle in preparation for install finalization.


## AM:ExportTwlBackup

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001B0144] |
| 1-2 | u64, TWL Title ID |
| 3 | Path Size |
| 4 | Working Buffer Size (normally 0x20000) |
| 5 | u8, Export Type |
| 6 | (Path Size << 4) \| 0xA |
| 7 | Path Pointer |
| 8 | (Working Buffer Size << 4) \| 0xC |
| 9 | Working Buffer Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is a wrapper for AMPXI:ExportDSiWare.


## AM:FindDLCContentInfos

TID high value must be 0x0004008C, otherwise 0xE0E0803C is returned.
# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x10020104] |
| 1 | Media Type |
| 2-3 | u64, Title ID |
| 4 | Content Count |
| 5 | ((Content Count * 2) << 4) \| 0xA |
| 6 | Content Indices Input Pointer |
| 7 | ((Content Count * 0x18) << 4) \| 0xC |
| 8 | Content Infos Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## AM:GetCoreVersionFromCia

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x040C0002] |
| 1 | 0x0 (Send-handle translate header) |
| 2 | File Handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Core Version |

# Description
This retrieves the core version from the specified CIA's meta section.


## AM:GetDemoLaunchInfos

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00270044] |
| 1 | Title Count |
| 2 | ((Title Count * 8) << 4) \| 0xA |
| 3 | Title IDs |
| 4 | ((Title Count * 0x10) << 4) \| 0xC |
| 5 | Demo Launch Infos Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## AM:GetDependencyListFromCia

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x040A0002] |
| 1 | 0x0 (Send-handle translate header) |
| 2 | File Handle |

The following is located 0x100-bytes after the beginning of the above command buffer: 

| Index Word | Description |
|---|---|
| 0 | (Size << 4) \| 0xC |
| 1 | Output buffer pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This loads the 0x300-byte title ID dependency list from the specified CIA's meta section.


## AM:GetDeviceId

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000A0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Secondary result code (0 -> Success) |
| 3 | Device ID |

# Description
This retrieves the DeviceID, used in SOAP requests. The SOAP DeviceID is a decimal u64, where the lower word is the retrieved DeviceID while the upper word is the platformID(NIM has that hard-coded to 4 for DeviceId generation, in the code for AM:GetDeviceId). The secondary result code does not seem to follow standard Result code format.


## AM:GetDLCContentInfoCount

TID high value must be 0x0004008C, otherwise 0xE0E0801F is returned.
# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x100100C0] |
| 1 | Media Type |
| 2-3 | u64, Title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of Content Infos |


## AM:GetDLCOrLicenseItemRights

TID high value must be 0x0004008C (DLC) or 0x0004000D (License), otherwise 0xE0E0803C is returned. 
# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x100801C2] |
| 1 | Rights Size |
| 2 | Rights type (valid values range from 1 to 6, including 1 and 6) |
| 3-4 | u64, Ticket Title ID |
| 5-6 | u64, Ticket ID |
| 7 | Offset |
| 8 | (Rights Size << 4) \| 0xC |
| 9 | Rights Output Buffer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Total number of rights records |
| 3 | Next right records offset |

# Description
Wraps AMPXI:GetItemRights.


## AM:GetDLCOrLicenseNumTickets

TID high value must be 0x0004008C (DLC) or 0x0004000D (License), otherwise 0xE0E0803C is returned.
# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x10060080] |
| 1-2 | u64, Title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of DLC/License Tickets |


## AM:GetDLCTitleInfos

Iterates through a list of TIDs to return Title Infos. One pass over the TID list is done initially to validate that all TID high values are 0x0004008C, otherwise 0xE0E0803C is returned. Title Info is only written once all titles are validated as DLC.
# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x10050084] |
| 1 | Media Type |
| 2 | Title Count |
| 3 | ((Title Count * 8) << 4) \| 0xA |
| 4 | Title IDs Input Pointer |
| 5 | ((Title Count * 0x18) << 4) \| 0xC |
| 6 | Title Infos Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | ((Title Count * 8) << 4) \| 0xA |
| 3 | Title IDs Pointer |
| 4 | ((Title Count * 0x18) << 4) \| 0xC |
| 5 | Title Infos Pointer |


## AM:GetImportContentContextList

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00100102] |
| 1 | Import Content Context Count |
| 2 | Media Type |
| 3-4 | u64, Title ID |
| 5 | ((Import Content Context Count * 2) << 4) \| 0xC |
| 6 | Import Content Context Indices Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of Read Import Content Context Indices |

# Description
Wraps AMPXI:GetImportContentContextList.


## AM:GetImportContentContexts

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00110104] |
| 1 | Import Content Context Count |
| 2 | Media Type |
| 3-4 | u64, Title ID |
| 5 | ((Import Content Context Count * 2) << 4) \| 0xA |
| 6 | Import Content Context Indices Input Pointer |
| 7 | ((Import Content Context Count * 0x18) << 4) \| 0xC |
| 8 | Import Content Contexts Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Wraps AMPXI:GetImportContentContexts.


## AM:GetImportTitleContextList

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000C0082] |
| 1 | Import Title Context Count |
| 2 | Media Type |
| 3 | ((Import Title Context Count * 8) << 4) \| 0xC |
| 4 | Import Title Context Title IDs Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of Read Import Title Context Title IDs |


## AM:GetImportTitleContextListFiltered

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002400C2] |
| 1 | Import Title Context Count |
| 2 | Media Type |
| 3 | Filter (bit0 = include user titles, bit1 = include system titles) |
| 4 | ((Import Title Context Count * 8) << 4) \| 0xC |
| 5 | Import Title Context Title IDs Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of Read Import Title Context Title IDs |


## AM:GetImportTitleContexts

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000D0084] |
| 1 | Import Title Context Count |
| 2 | Media Type |
| 3 | ((Import Title Context Count * 8) << 4) \| 0xA |
| 4 | Import Title Context Title IDs Input Pointer |
| 5 | ((Import Title Context Count * 0x18) << 4) \| 0xC |
| 6 | Import Title Contexts Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## AM:GetInternalTitleLocationInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x041600C0] |
| 1 | Media Type |
| 2-3 | u64, Title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-9 | Internal Title Location Info |

# Description
Wraps AMPXI:GetInternalTitleLocationInfo.


## AM:GetMetaDataFromCia

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04140044] |
| 1 | Size |
| 2 | 0x0 (Send-handle translate header) |
| 3 | File Handle |
| 4 | (Size << 4) \| 0xC |
| 5 | Output Buffer Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Size of read data |

# Description
This loads the meta section of the specified CIA.

This is used by the DLP-sysmodule for loading the 8-byte meta section of the CVer .cia, which contains a copy of the version.bin.


## AM:GetMetaSizeFromCia

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04130002] |
| 1 | 0x0 (Send-handle translate header) |
| 2 | File Handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Meta Section Size |

# Description
This retrieves the size of the meta section of the specified CIA.


## AM:GetNumDLCExistingContentInfos

TID high value must be 0x0004008C (DLC), otherwise 0xE0E0801F is returned.
# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x100B00C0] |
| 1 | Media Type |
| 2-3 | u64, Title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of Existing DLC Content Infos |


## AM:GetNumExistingContentInfos

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002A00C0] |
| 1 | Media Type |
| 2-3 | u64, Title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of Existing Content Infos |

# Description
Wraps AMPXI:GetNumExistingContentInfos.


## AM:GetNumImportContentContexts

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000F00C0] |
| 1 | Media Type |
| 2-3 | u64, Title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of Import Content Contexts |

# Description
Wraps AMPXI:GetNumImportContentContexts.


## AM:GetNumImportTitleContexts

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000B0040] |
| 1 | Media Type |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of Import Title Contexts |


## AM:GetNumImportTitleContextsFiltered

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00230080] |
| 1 | Media Type |
| 2 | Filter (bit0 = include user titles, bit1 = include system titles) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of Import Title Contexts |


## AM:GetNumPrograms

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00010040] |
| 1 | Media Type |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of Titles |


## AM:GetNumTickets

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00080000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of Tickets |


## AM:GetPatchTitleInfos

Iterates through a list of TIDs to return Title Infos. One pass over the TID list is done initially to validate that all TID high values are 0x0004000E, otherwise 0xE0E0803C is returned. Title Info is only written once all titles are validated as patch titles.
# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x100D0084] |
| 1 | Media Type |
| 2 | Title Count |
| 3 | ((Title Count * 8) << 4) \| 0xA |
| 4 | Title IDs Input Pointer |
| 5 | ((Title Count * 0x18) << 4) \| 0xC |
| 6 | Title Infos Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | ((Title Count * 8) << 4) \| 0xA |
| 3 | Title IDs Pointer |
| 4 | ((Title Count * 0x18) << 4) \| 0xC |
| 5 | Title Infos Pointer |


## AM:GetPersonalizedTicketInfoList

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00210042] |
| 1 | Ticket Count |
| 2 | ((Ticket Count * 0x18) << 4) \| 0xC |
| 3 | Ticket Infos Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of Read Ticket Infos |

# Description
Wraps AMPXI:GetPersonalizedTicketInfoList.


## AM:GetProductCode

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000500C0] |
| 1 | Media Type |
| 2-3 | u64, Title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-5 | Product Code |

# Description
This is an interface for AMPXI:GetTitleProductCode.


## AM:GetProgramInfoFromCia

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04080042] |
| 1 | Media Type |
| 2 | 0x0 (Send-handle translate header) |
| 3 | File Handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-7 | Title Info |

# Description
This reads title information from a CIA file opened with fs:USER. Depending on the media type, this will return different title sizes. Official applications use double the title size.


## AM:GetProgramInfos

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00030084] |
| 1 | Media Type |
| 2 | Title Count |
| 3 | ((Title Count * 8) << 4) \| 0xA |
| 4 | Title IDs Input Pointer |
| 5 | ((Title Count * 0x18) << 4) \| 0xC |
| 6 | Title Infos Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | ((Title Count * 8) << 4) \| 0xA |
| 3 | Title IDs Pointer |
| 4 | ((Title Count * 0x18) << 4) \| 0xC |
| 5 | Title Infos Pointer |


## AM:GetProgramInfosIgnorePlatform

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002C0084] |
| 1 | Media Type |
| 2 | Title Count |
| 3 | ((Title Count * 8) << 4) \| 0xA |
| 4 | Title IDs Input Pointer |
| 5 | ((Title Count * 0x18) << 4) \| 0xC |
| 6 | Title Infos Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
A wrapper for AM:GetProgramInfos, with special handling for New3DS title IDs:

If the given title ID is a CTR title ID, this first sets the New3DS bit (e.g. 0004013800000002 -> 0004013820000002). If the New3DS version was not found, it falls back to the given title ID.

For TWL title IDs however there is no special handling and the command acts exactly like AM:GetProgramInfos.


## AM:GetProgramList

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00020082] |
| 1 | Title Count |
| 2 | Media Type |
| 3 | ((Title Count * 8) << 4) \| 0xC |
| 4 | Title IDs Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of Read Title IDs |


## AM:GetRequiredSizeFromCia

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x040D0042] |
| 1 | Media Type |
| 2 | 0x0 (Send-handle translate header) |
| 3 | File Handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-3 | u64, Required Bytes |

# Description
This retrieves the number of bytes of free space required to install the specified CIA to the specified destination.


## AM:GetStorageId

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000600C0] |
| 1 | Media Type |
| 2-3 | u64, Title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-3 | u64, Storage ID |

# Description
This is an interface for AMPXI:GetTitleExtDataId.


## AM:GetSystemMenuDataFromCia

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04090004] |
| 1 | 0x0 (Send-handle translate header) |
| 2 | File Handle |
| 3 | (Size << 4) \| 0xC |
| 4 | Output Buffer Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This loads the 0x36C0-byte SMDH icon from the meta section of the specified CIA.

This is used by the DLP-sysmodule for loading the icon used with Download_Play hosting.


## AM:GetSystemUpdaterMutex

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x4120000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 3 | System Updater Mutex Handle |


## AM:GetTicketLimitInfos

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00260044] |
| 1 | Ticket Count |
| 2 | ((Ticket Count * 8) << 4) \| 0xA |
| 3 | Ticket Title IDs Input Pointer |
| 4 | ((Ticket Count * 0x10) << 4) \| 0xC |
| 5 | Ticket Limit Infos Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Wraps AMPXI:GetTicketLimitInfos.


## AM:GetTicketList

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00090082] |
| 1 | Ticket Count |
| 2 | Number of Tickets to Skip |
| 3 | ((Ticket Count * 8) << 4) \| 0xC |
| 4 | Ticket Title IDs Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of Read Ticket Title IDs |


## AM:GetTransferSizeFromCia

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x040B0002] |
| 1 | 0x0 (Send-handle translate header) |
| 2 | File Handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-3 | u64, Meta offset |

# Description
This retrieves the offset of the specified CIA's meta section.


## AM:GetTwlArchiveResourceInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00200000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-9 | TwlArchiveResourceInfo |

# TwlArchiveResourceInfo

| Offset | Size | Description |
|---|---|---|
| 0x00 | 0x8 | u64, Total Capacity |
| 0x08 | 0x8 | u64, Total Free Space |
| 0x10 | 0x8 | u64, Titles Capacity |
| 0x18 | 0x8 | u64, Titles Free Space |


## AM:GetTwlProgramListForReboot

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04110044] |
| 1 | Title Count |
| 2 | ((Title Count * 8) << 4) \| 0xC |
| 3 | Title IDs Output Pointer |
| 4 | ((Title Count * 4) << 4) \| 0xC |
| 5 | Content IDs Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of Read Entries |

# Description
Wraps AMPXI:GetTwlProgramListForReboot.


## AM:ImportTwlBackup

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001C0084] |
| 1 | Buffer Size (must be >= 0x20000) |
| 2 | u8, Operation |
| 3 | 0x10 |
| 4 | FSFILE Handle |
| 5 | (Buffer Size << 4) \| 0xC |
| 6 | Work buffer pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Operation

| Value | Description |
|---|---|
| 0-1 | Invalid, same as values 4 and 7. |
| 2 and 5 | ? |
| 3 and 6 | ? |
| 4 and >=7 | No importing is done here. |

# Description
AM module uses AMPXI:DecryptDSiWareData for decrypting each DSiWare section. After decrypting a section via that command, AM module calculates a hash over the decrypted payload data for AMPXI:ValidateDSiWareSectionMAC. The footer hash for this section is then verified by calculating a hash over the cleartext data as well.

After AM module validates the header, AM module then uses AMPXI:ValidateDSiWareMovableSedHash. The footer ECDSA verification is handled by AMPXI:VerifyDSiWareFooter.


## AM:ImportTwlBackupLegacy

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00170044] |
| 1 | Buffer Size |
| 2 | 0x10 |
| 3 | Handle |
| 4 | (Buffer Size << 4) \| 0xC |
| 5 | Buffer Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## AM:InitializeTitleDatabase

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00180080] |
| 1 | Media Type |
| 2 | bool, Overwrite |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is abstraction for AMPXI:InitializeTitleDatabase.


## AM:IsDLCTitleInUse

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x100900C0] |
| 1 | Media Type |
| 2-3 | u64, Title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | bool, In Use |

# Description
Returns whether or not the given DLC title is currently open for access at least once.


## AM:ListDLCContentInfos

TID high value must be 0x0004008C, otherwise 0xE0E0803C is returned.
# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x10030142] |
| 1 | Content Count |
| 2 | Media Type |
| 3-4 | u64, Title ID |
| 5 | Offset |
| 6 | ((Content Count * 0x18) << 4) \| 0xC |
| 7 | Content Infos Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of Content Infos Read |


## AM:ListDLCExistingContentInfos

TID high value must be 0x0004008C, otherwise 0xE0E0803C is returned.
# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x100C0142] |
| 1 | Content Count |
| 2 | Media Type |
| 3-4 | u64, Title ID |
| 5 | Offset |
| 6 | ((Content Count * 0x18) << 4) \| 0xC |
| 7 | Content Infos Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of Read Content Infos |


## AM:ListDLCOrLicenseTicketInfos

TID high value must be either 0x0004008C (DLC) or 0x0004000D (License), otherwise error 0xE0E0803C is returned.

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x10070102] |
| 1 | Ticket Count |
| 2-3 | u64, Title ID |
| 4 | Offset |
| 5 | ((Ticket Count * 0x18) << 4) \| 0xC |
| 6 | Ticket Infos Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of Ticket Infos Read |


## AM:ListExistingContentInfos

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002B0142] |
| 1 | Content Count |
| 2 | Media Type |
| 3-4 | u64, Title ID |
| 5 | Offset |
| 6 | ((Content Count * 0x18) << 4) \| 0xC |
| 7 | Content Infos Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of Read Content Infos |


## AM:NeedsCleanup

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00130040] |
| 1 | Media Type |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | bool, Needs Cleanup |


## AM:PerpetuateAgbSaveData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x041700C0] |
| 1 | Media Type |
| 2-3 | u64, Title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is abstraction for AMPXI:MigrateAGBtoSAV.

This is called by NS when PREV_FIRM (derived from CFG_BOOTENV) is AGB.


## AM:QueryAvailableTitleDatabase

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00190040] |
| 1 | Media Type |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | bool, Available |

# Description
This is abstraction for AMPXI:ReloadDBS.


## AM:ReadTwlBackupInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001E00C8] |
| 1 | Output Info Size (usually 0x20) |
| 2 | Banner Size (usually 0x4000) |
| 3 | Working Buffer Size |
| 4 | 0x10 (Magic Word Header, 0x10 = HANDLE_MOVE, we are moving this handle into the IPC server) |
| 5 | FSFile Handle |
| 6 | (Output Info Size << 4) \| 0xC |
| 7 | TwlBackupInfo Output Pointer. Processing is skipped for this when the pointer is NULL. |
| 8 | (Banner Size << 4) \| 0xC |
| 9 | DSiWare Banner Output Pointer. Processing is skipped for this when the pointer is NULL. |
| 10 | (Working Buffer Size << 4) \| 0xC |
| 11 | Working Buffer Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | (Output Info Size << 4) \| 0xC |
| 3 | TwlBackupInfo Output Pointer. |
| 4 | (Banner Size << 4) \| 0xC |
| 5 | DSiWare Banner Output Pointer. |
| 6 | (Working Buffer Size << 4) \| 0xC |
| 7 | Working Buffer Pointer |

# Description
The specified file size must be at least 0x4500. This reads the DSiWare header+banner from the file, and decrypts+verifies these sections.

It should be noted that this command is meant for use with Exports that use 11 content sections.


## AM:ReadTwlBackupInfoEx

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00280108] |
| 1 | Output Info Size (usually 0x20) |
| 2 | Banner Size (usually 0x4000) |
| 3 | Working Buffer Size (must be at least 0x4500) |
| 4 | Unknown, not used |
| 5 | 0x10 |
| 6 | Export File Handle |
| 7 | (Output Info Size << 4) \| 0xC |
| 8 | TwlBackupInfo Pointer. No processing is done when this is left NULL. |
| 9 | (Banner Size << 4) \| 0xC |
| 10 | DSiWare Banner Output Pointer. No processing is done when this is left NULL. |
| 11 | (Working Buffer Size << 4) \| 0xC |
| 12 | Working Buffer Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is the same as AM:ReadTwlBackupInfo, except this command is meant for use with Exports that use 12 content sections.


## AM:ReloadSDTitleDatabase

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x100A0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | bool, SD Title Database available |


## AM:UpdateFirmwareAuto

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x040F0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Same as AM:UpdateFirmwareTo except the titleID used here is loaded by AM module with AMPXI:GetTitleList, this titleID is NATIVE_FIRM. The titleID used here is the first titleID from the loaded title-list which is a CTR system title, where uniqueID=0. After obtaining this titleID, AM module then uses command AMPXI:GetTitleInfo, the titleID-low and title-version from this are then compared with data stored in Configuration Memory. If these title-info checks fail, AM module will return result-code 0xD8A083FA. The AMPXI:InstallFIRM command is only used if these title-info checks pass.


## AM:UpdateFirmwareTo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04010080] |
| 1-2 | u64, Title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
See AMPXI:InstallFIRM.
