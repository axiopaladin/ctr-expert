# NIMU — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 45 command pages, 18914 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## Aliases / redirects

- NIMU:CheckSysupdateAvailable → NIMU:IsCommittableAllSystemTitles
- NIMU:FinishTitlesInstall → NIMU:CommitSystemTitles
- NIMU:GetSystemTitleHash → NIMU:GetSavedHash
- NIMU:GetUpdateDownloadProgress → NIMU:GetProgress


## NIMU:Cancel

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00030000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00030040] |
| 1 | Result code |

# Description
Cancels the active system update.


## NIMU:CancelAsyncCall

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00140000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00140040] |
| 1 | Result code |

# Description
Cancels the current async call.

Calls this is relevant to are:
* UpdateAutoTitleDownloadTasksAsync
* StartPendingAutoTitleDownloadTasksAsync
* DownloadTitleSeedAsync
* DownloadMissingTitleSeedsAsync


## NIMU:CancelAutoTitleDownloadTask

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00180080] |
| 1-2 | Auto Title Download Task ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00180040] |
| 1 | Result code |

# Description
Cancels an auto title download task. Used by the HOME menu when download now is pressed, as part of changing an auto title download into a regular background download.


## NIMU:CommitSystemTitles

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00040000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00040040] |
| 1 | Result code |

# Description
Commits pending system update titles, replacing the current titles.

This copies the titleIDs of system titles which did not have installation finalized yet(which were already downloaded), to a title-list buffer. If there's any titles which were not completely downloaded, where TWL titles with titleID-high bit0 is set, or CTR titles with titleID-high bit5 set, NIM will then return without using any AM commands. NIM will then use AMNet:InstallTitlesFinish(mediatype=NAND) with the above title-list buffer, and then use command AMNet:FinishInstallToMedia(mediatype=NAND).


## NIMU:DeleteDbgData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001D0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x001D0040] |
| 1 | Result code |

# Description
Deletes autodbg.dat and dbgtasks.dat from the NIM save data.


## NIMU:DeleteTslXml

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00210000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00210040] |
| 1 | Result code |

# Description
Deletes tsl.xml from the NIM save data.


## NIMU:DeleteUnmanagedContexts

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00100000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00100040] |
| 1 | Result code |

# Description
Uses DeleteImportTitleContext to delete any import contexts that are not managed by a NIM background install task.


## NIMU:DownloadMissingTitleSeedsAsync

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002E0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x002E0042] |
| 1 | Result code |
| 2 | Copy Handle Header (0x04000000) |
| 3 | Completion Event Handle |

# Description
Downloads and installs seed keys from the Kagiya server for any installed titles that are currently missing one, then signals the completion event.


## NIMU:DownloadTitleSeedAsync

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002D00C0] |
| 1-2 | Title ID |
| 3 | u16 Country Code |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x002D0042] |
| 1 | Result code |
| 2 | Copy Handle Header (0x04000000) |
| 3 | Completion Event Handle |

# Description
Downloads and installs the seed key for the given title ID from the Kagiya server, then signals the completion event.


## NIMU:FindTaskInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000E0080] |
| 1-2 | Title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x000E0042] |
| 1 | Result code |
| 2 | Static Buffer Header (Size = 0x120) |
| 3 | BackgroundTitleDownloadTaskInfo Pointer |

# Description
Retrieves information about the registered background download task for the given title.


## NIMU:FormatSaveData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00070000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00070040] |
| 1 | Result code |

# Description
Formats the NIM module’s system save data.


## NIMU:GetAsyncResult

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00130000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x001300C0] |
| 1 | Result code |
| 2 | Async Operation Result Code |
| 3 | Async Operation Customer Support Code |

# Description
Gets the result code and customer support code yielded by the last async call.

Calls this is relevant to are:
* UpdateAutoTitleDownloadTasksAsync
* StartPendingAutoTitleDownloadTasksAsync
* DownloadTitleSeedAsync
* DownloadMissingTitleSeedsAsync


## NIMU:GetAutoDbgDat

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001A0002] |
| 1 | Mapped Output Buffer Header (Size << 4 \| 0xC) |
| 2 | AutoDbgDat Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x001A0042] |
| 1 | Result code |
| 1 | Mapped Output Buffer Header (Size << 4 \| 0xC) |
| 2 | AutoDbgDat Output Pointer |

# Description
Retrieves the contents of autodbg.dat from the NIM save data. Rather than reading the file at call time, NIM will simply copy its in-memory copy of the data to the output. The provided buffer should be of size 0x108.


## NIMU:GetAutoTitleDownloadTaskInfos

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00170042] |
| 1 | Maximum Number of AutoTitleDownloadTaskInfos |
| 2 | Mapped Output Buffer Header (Size << 4 \| 0xC) |
| 3 | AutoTitleDownloadTaskInfos Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00170082] |
| 1 | Result code |
| 2 | Number of AutoTitleDownloadTaskInfos Read |
| 3 | Mapped Output Buffer Header (Size << 4 \| 0xC) |
| 4 | AutoTitleDownloadTaskInfos Output Pointer |

# Description
Retrieves all stored auto title download tasks.


## NIMU:GetBackgroundEventForMenu

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00050000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00050042] |
| 1 | Result code |
| 2 | Copy Handle Header (0x04000000) |
| 3 | Event Handle |

# Description
Gets the event handle used to signal the home menu that a background system update is ready to commit.


## NIMU:GetBackgroundEventForNews

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00060000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00060042] |
| 1 | Result code |
| 2 | Copy Handle Header (0x04000000) |
| 3 | Event Handle |

# Description
Gets the event handle used to signal the news module that a background system update is ready to commit.


## NIMU:GetBackgroundProgress

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000A0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x000A0340] |
| 1 | Result code |
| 2-11 | System Update Progress |
| 12 | Unused? |
| 13 | Unused? |

# Description
Gets the current state of the background system update.


## NIMU:GetCustomerSupportCode

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00080000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00080080] |
| 1 | Result code |
| 2 | Customer Support Code |

# Description
Gets the customer support code for the last system update error.


## NIMU:GetDbgTasks

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001C0042] |
| 1 | Maximum Number of AutoTitleDownloadTaskInfos |
| 2 | Mapped Output Buffer Header (Size << 4 \| 0xC) |
| 3 | AutoTitleDownloadTaskInfos Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x001C0082] |
| 1 | Result code |
| 2 | Number of AutoTitleDownloadTaskInfos Read |
| 2 | Mapped Output Buffer Header (Size << 4 \| 0xC) |
| 3 | AutoTitleDownloadTaskInfos Output Pointer |

# Description
Retrieves the contents of dbgtasks.dat from the NIM save data. Each entry should be of size 0x138.


## NIMU:GetDtlXml

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00240042] |
| 1 | Buffer Capacity |
| 2 | Mapped Output Buffer Header (Size << 4 \| 0xC) |
| 3 | XML Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00240042] |
| 1 | Result code |
| 2 | Mapped Output Buffer Header (Size << 4 \| 0xC) |
| 3 | XML Output Pointer |

# Description
Reads the auto title delivery XML from dtl.xml into the provided output buffer.


## NIMU:GetDtlXmlSize

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00230000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x002300C0] |
| 1 | Result code |
| 2-3 | XML Size |

# Description
Gets the size of the auto title delivery XML saved in dtl.xml.


## NIMU:GetNumAutoTitleDownloadTasks

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00160000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00160080] |
| 1 | Result code |
| 2 | Number of Auto Title Download Tasks |

# Description
Gets the number of stored auto title download tasks.


## NIMU:GetProgress

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00020000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00020340] |
| 1 | Result code |
| 2-11 | System Update Progress |
| 12 | Unused? |
| 13 | Unused? |


## NIMU:GetSavedHash

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000B0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x000B0280] |
| 1 | Result code |
| 2-10 | Saved Hash String (NUL-Terminated) |

# Description
Gets the currently stored system update hash.

A certain internal NIM state flag must be non-zero, otherwise error 0xE0A0D3F8 is returned. This is the only time this command can return non-zero.

This writes the SystemTitleHash already stored in memory to the command response. This is initially from savedata. When doing SOAP request(s) this data is updated with the latest data from the SOAP response, then the data for this in savedata is updated.


## NIMU:GetTaskInfos

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000F0042] |
| 1 | Maximum Number of BackgroundTitleDownloadTaskInfos |
| 2 | Mapped Output Buffer Header (Size << 4 \| 0xC) |
| 3 | BackgroundTitleDownloadTaskInfos Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x000F0082] |
| 1 | Result code |
| 2 | Number of BackgroundTitleDownloadTaskInfos Read |
| 3 | Mapped Output Buffer Header (Size << 4 \| 0xC) |
| 4 | BackgroundTitleDownloadTaskInfos Output Pointer |

# Description
Retrieves all registered background title download tasks.


## NIMU:GetTitleDownloadProgress

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00280000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00280240] |
| 1 | Result code |
| 2-7 | TitleDownloadProgress |
| 8 | Unused? |
| 9 | Unused? |

# Description
Gets the current progress of an ongoing title download.


## NIMU:GetTslXml

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00200042] |
| 1 | Buffer Capacity |
| 2 | Mapped Output Buffer Header (Size << 4 \| 0xC) |
| 3 | XML Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00200042] |
| 1 | Result code |
| 2 | Mapped Output Buffer Header (Size << 4 \| 0xC) |
| 3 | XML Output Pointer |

# Description
Reads the auto title delivery XML from tsl.xml into the provided output buffer.


## NIMU:GetTslXmlSize

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001F0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x001F00C0] |
| 1 | Result code |
| 2-3 | XML Size |

# Description
Gets the size of the auto title delivery XML saved in tsl.xml.


## NIMU:IsCommittableAllSystemTitles

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00090000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00090080] |
| 1 | Result code |
| 2 | bool Committable |

# Description
Checks whether all titles that are part of the current system update are ready to be committed.


## NIMU:IsPendingAutoTitleDownloadTasks

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00150000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00150080] |
| 1 | Result code |
| 2 | bool Has Pending Tasks |

# Description
Returns whether there are pending auto title download tasks that are ready to be started.


## NIMU:IsRegistered

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000D0080] |
| 1-2 | Title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x000D0080] |
| 1 | Result code |
| 2 | bool Registered |

# Description
Checks whether a title has a registered background download task.


## NIMU:IsSystemUpdateAvailable

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002A0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x002A0100] |
| 1 | Result code |
| 2 | Result code of the actual update operation |
| 3 | Customer Support Code of the actual update operation |
| 4 | bool Available |

# Description
Checks if there is a system update available by issuing the GetSystemUpdate SOAP call and comparing the response’s system update hash to the locally stored hash.


## NIMU:RegisterTask

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00290246] |
| 1-6 | TitleDownloadConfig |
| 7 | Unused? |
| 8 | Unused? |
| 9 | ? (Clamped to 0x9F and later added to 0x60?) |
| 10 | Process ID Header |
| 11 | Process ID (Auto-Filled by Kernel) |
| 12 | Static Buffer Header (Size = 0x90) |
| 13 | Title Name UTF-16 String Pointer |
| 14 | Static Buffer Header (Size = 0x48) |
| 15 | Developer Name UTF-16 String Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00290040] |
| 1 | Result code |

# Description
Registers a background title download task. An icon will be shown on the HOME menu with the download progress.


## NIMU:SetAutoDbgDat

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00190002] |
| 1 | Mapped Input Buffer Header (Size << 4 \| 0xA) |
| 2 | AutoDbgDat Input Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00190042] |
| 1 | Result code |
| 1 | Mapped Input Buffer Header (Size << 4 \| 0xA) |
| 2 | AutoDbgDat Input Pointer |

# Description
Sets the contents of autodbg.dat in the NIM save data. The provided buffer should be of size 0x108.


## NIMU:SetDbgTasks

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001B0042] |
| 1 | Number of AutoTitleDownloadTaskInfos |
| 2 | Mapped Input Buffer Header (Size << 4 \| 0xA) |
| 3 | AutoTitleDownloadTaskInfos Input Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x001B0042] |
| 1 | Result code |
| 2 | Mapped Input Buffer Header (Size << 4 \| 0xA) |
| 3 | AutoTitleDownloadTaskInfos Input Pointer |

# Description
Sets the contents of dbgtasks.dat in the NIM save data to the provided entries. Each entry should be of size 0x138.


## NIMU:SetDtlXml

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00220042] |
| 1 | Buffer Size |
| 2 | Mapped Input Buffer Header (Size << 4 \| 0xA) |
| 3 | XML Input Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00220042] |
| 1 | Result code |
| 2 | Mapped Input Buffer Header (Size << 4 \| 0xA) |
| 3 | XML Input Pointer |

# Description
Saves the provided auto title delivery XML data to dtl.xml in the NIM system save data. If the provided XML is invalid, dtl.xml will subsequently be deleted.


## NIMU:SetTslXml

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001E0042] |
| 1 | Buffer Size |
| 2 | Mapped Input Buffer Header (Size << 4 \| 0xA) |
| 3 | XML Input Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x001E0042] |
| 1 | Result code |
| 2 | Mapped Input Buffer Header (Size << 4 \| 0xA) |
| 3 | XML Input Pointer |

# Description
Saves the provided auto title delivery XML data to tsl.xml in the NIM system save data. If the provided XML is invalid, tsl.xml will subsequently be deleted.


## NIMU:StartNetworkUpdate

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00010000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00010040] |
| 1 | Result code |

# Description
Begins downloading and installing a system update.


## NIMU:StartPendingAutoTitleDownloadTasksAsync

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00120000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00120042] |
| 1 | Result code |
| 2 | Copy Handle Header (0x04000000) |
| 3 | Completion Event Handle |

# Description
Registers and prepares every pending auto title download task for download, then signals the completion event.


## NIMU:StartTitleDownload

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00260180] |
| 1-6 | TitleDownloadConfig |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00260040] |
| 1 | Result code |

# Description
Starts a download. Used by the HOME menu when choosing to perform an in-progress background download now.


## NIMU:StopTitleDownload

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00270000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00270040] |
| 1 | Result code |

# Description
Stops a download. The download can be resumed later by starting it again. Used by the home menu when pressing download later on an active download.


## NIMU:UnregisterTask

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000C0082] |
| 1-2 | Title ID |
| 3 | Process ID Header (0x20) |
| 4 | Process ID (Auto-Filled by Kernel) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x000C0040] |
| 1 | Result code |

# Description
Unregisters a background title download task.


## NIMU:UpdateAccountStatus

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00250000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x002500C0] |
| 1 | Result code |
| 2 | Result code of the actual update operation |
| 3 | Customer Support Code of the actual update operation |

# Description
Fetches the user’s current account status using the GetAccountStatus endpoint with ServiceLevel = SHOP. Based on the response, NIM will respond to any authentication challenges and update the SOAP URL set for future calls. These requests are also typically made when checking for a system update, except with ServiceLevel = SYSTEM.


## NIMU:UpdateAutoTitleDownloadTasksAsync

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00110000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00110042] |
| 1 | Result code |
| 2 | Copy Handle Header (0x04000000) |
| 3 | Completion Event Handle |

# Description
Updates the stored list of auto title download tasks by contacting the NPNS server, then signals the completion event.


## NIMU:UpdateTickets

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002C0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x002C00C0] |
| 1 | Result code |
| 2 | Result code of the actual update operation |
| 3 | Customer Support Code of the actual update operation |

# Description
Queries for the current account’s tickets using the AccountListETicketIds SOAP call, and downloads and installs any missing or outdated tickets.
