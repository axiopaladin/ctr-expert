# BOSS Services (service overview)

Source: 3dbrew wiki page(s) 'BOSS Services', dump wiki-www.3dbrew.org_w-20260127. Exact cleaned wiki text; command layouts in `../<PREFIX>.md`.

## BOSS Services

# BOSS User Service "boss:U"

| Command Header | Description |
|---|---|
| 0x00010082 | InitializeSession |
| 0x00020100 | SetStorageInfo |
| 0x00030000 | UnregisterStorage |
| 0x00040000 | GetStorageInfo |
| 0x00050042 | RegisterPrivateRootCa |
| 0x00060084 | RegisterPrivateClientCert (u32 Size0, u32 Size1, ((Size0<<4) \| 10), Buf0, ((Size1<<4) \| 10), Buf1) This writes the content of the input buffers into files "bossdb:/%s_CL" and "bossdb:/%s_CLK", where "%s" is generated from the programID. |
| 0x00070000 | GetNewArrivalFlag |
| 0x00080002 | RegisterNewArrivalEvent: Used for sending a handle. This is used with a table of programIDs etc with a maximum of 5 entries. |
| 0x00090040 | SetOptoutFlag |
| 0x000A0000 | GetOptoutFlag |
| 0x000B00C2 | RegisterTask |
| 0x000C0082 | UnregisterTask |
| 0x000D0082 | ReconfigureTask |
| 0x000E0000 | GetTaskIdList |
| 0x000F0042 | GetStepIdList |
| 0x00100102 | GetNsDataIdList |
| 0x00110102 | GetNsDataIdList1 |
| 0x00120102 | GetNsDataIdList2 |
| 0x00130102 | GetNsDataIdList3 |
| 0x00140082 | SendProperty |
| 0x00150042 | SendPropertyHandle |
| 0x00160082 | ReceiveProperty |
| 0x00170082 | UpdateTaskInterval |
| 0x00180082 | UpdateTaskCount |
| 0x00190042 | GetTaskInterval |
| 0x001A0042 | GetTaskCount |
| 0x001B0042 | GetTaskServiceStatus |
| 0x001C0042 | StartTask |
| 0x001D0042 | StartTaskImmediate |
| 0x001E0042 | CancelTask |
| 0x001F0000 | GetTaskFinishHandle |
| 0x00200082 | GetTaskState |
| 0x00210042 | GetTaskResult |
| 0x00220042 | GetTaskCommErrorCode |
| 0x002300C2 | GetTaskStatus |
| 0x00240082 | GetTaskError |
| 0x00250082 | GetTaskInfo |
| 0x00260040 | DeleteNsData |
| 0x002700C2 | GetNsDataHeaderInfo |
| 0x00280102 | ReadNsData |
| 0x00290080 | SetNsDataAdditionalInfo |
| 0x002A0040 | GetNsDataAdditionalInfo. Writes an output u32 to cmdreply[2]. |
| 0x002B0080 | SetNsDataNewFlag |
| 0x002C0040 | GetNsDataNewFlag |
| 0x002D0040 | GetNsDataLastUpdate (u32 NsDataId) Writes an output u64 to cmdreply[2-3], from the content file in extdata. |
| 0x002E0040 | GetErrorCode |
| 0x002F0140 | RegisterStorageEntry |
| 0x00300000 | GetStorageEntryInfo |
| 0x00310100 | SetStorageOption |
| 0x00320000 | GetStorageOption |
| 0x00330042 | StartBgImmediate |
| 0x00340042 | GetTaskPriority |
| 0x003500C2 | RegisterImmediateTask |
| 0x00360084 | SetTaskQuery (u32 TaskID_Size, u32 BufSize, ((TaskID_Size<<4) \| 10), TaskID_buf, ((BufSize<<4) \| 10), Buf) BufSize must match 0x60. |
| 0x00370084 | GetTaskQuery (u32 TaskID_Size, u32 BufSize, ((TaskID_Size<<4) \| 10), TaskID_buf, ((BufSize<<4) \| 10), Buf) BufSize must match 0x60. |

# BOSS Privileged Service "boss:P"

| Command Header | Description |
|---|---|
| 0x04010082 | InitializeSessionPrivileged |
| 0x04020000 | ? |
| 0x04030000 | ? |
| 0x04040080 | GetAppNewFlag |
| 0x040500C0 | SetAppNewFlag |
| 0x040600C0 | SetOptoutFlagPrivileged |
| 0x04070080 | GetOptoutFlagPrivileged |
| 0x04080040 | (u8 optout) Sets the optout flag to all apps? |
| 0x04090102 | UnregisterTaskPrivileged |
| 0x040A0000 | GetAppIdList |
| 0x040B0080 | GetTaskIdListPrivileged |
| 0x040C00C2 | GetStepIdListPrivileged |
| 0x040D0182 | GetNsDataIdListPrivileged |
| 0x040E0182 | GetNsDataIdListPrivileged1 |
| 0x040F0102 | GetTaskInfoPrivileged |
| 0x04100102 | GetTaskStatusPrivileged1 Same as GetTaskStatusPrivileged, but the input bool is set to false |
| 0x04110102 | GetTaskErrorPrivileged |
| 0x04120000 | Related to the sysmodule savedata? |
| 0x04130082 | SendPropertyPrivileged |
| 0x04140082 | ReceivePropertyPrivileged |
| 0x041500C0 | DeleteNsDataPrivileged |
| 0x04160142 | GetNsDataHeaderInfoPrivileged |
| 0x04170182 | ReadNsDataPrivileged |
| 0x04180100 | SetNsDataAdditionalInfoPrivileged |
| 0x041900C0 | GetNsDataAdditionalInfoPrivileged |
| 0x041A0100 | SetNsDataNewFlagPrivileged |
| 0x041B00C0 | GetNsDataNewFlagPrivileged |
| 0x041C00C0 | GetNsDataLastUpdatePrivileged |
| 0x041D0040 | (bool unk_flag1) |
| 0x041E0000 | Returns: bool unk_flag1 |
| 0x041F0040 | SetTestModeAvailability (bool test_mode_flag) |
| 0x04200000 | GetTestModeAvailability. Returns: bool test_mode_flag |
| 0x04210000? | Stubbed |
| 0x04220000 | ? |
| 0x04230000? | Stubbed |
| 0x04240000 | ? |
| 0x04250042 | SetPolicyListEnvId. Sets the policylist env ID (default env ID is "p01"): strncpy("p01", in, 8) |
| 0x04260042 | GetPolicyListEnvId. Gets the policylist env ID (default env ID is "p01"): strcpy(out, "p01") |
| 0x04270042 | SetPolicyListUrl. Sets a custom policylist URL. Max of 0x200 chars |
| 0x04280042 | GetPolicyListUrl. Gets the custom policylist URL |
| 0x04290002 | (Handle unk) |
| 0x042A0000 | Closes the previous handle |
| 0x042B0000 | Returns: u8 unk |
| 0x042C0042 | (u32 Size, ((Size<<4)\|0xC), Buf) |
| 0x042D0000 | Returns: u32 unk |
| 0x042E00C2 | StartTaskPrivileged |
| 0x042F00C2 | StartTaskImmediatePrivileged |
| 0x043000C2 | CancelTaskPrivileged |
| 0x04310040 | (u32 unk_4) The input is stored in a variable whose default value is 0x70 |
| 0x04320040 | Returns: u32 unk_4 |
| 0x04330080 | GetStorageOptionPrivileged |
| 0x043400C2 | StartBgImmediatePrivileged |
| 0x04350042 | (u32 Size, ((Size<<4)\|0xA), Buf). Stubbed |
| 0x04360042 | (u32 Size, ((Size<<4)\|0xC), Buf). Stubbed |
| 0x043700C2 | GetTaskPriorityPrivileged |
| 0x04380000 | ? |
| 0x04390104 | GetTaskQueryPrivileged |
| 0x043A0042 | (u32 Size, ((Size<<4)\|0xA), Buf). Stubbed |
| 0x043B0042 | (u32 Size, ((Size<<4)\|0xC), Buf). Stubbed |
| 0x043C0080 | (u64 title_id) |
| 0x043D0080 | (u64 title_id) |
| 0x043E0042 | SetSprelayUrl (u32 Size, ((Size<<4)\|0xA), Buf). Sets the sprelay URL |
| 0x043F0042 | GetSprelayUrl (u32 Size, ((Size<<4)\|0xC), Buf). Gets the sprelay URL |
| 0x04400080 | SetSprelayInterval (u32 interval, u32 unk). Sets the sprelay interval, and other things |
| 0x04410000 | GetSprelayInterval Returns: u32 interval, u32 unk. Gets the sprelay interval, and other things |
| 0x04420000 | ? |
| 0x04430042 | (u32 Size, ((Size<<4)\|0xC), Buf). Size must be at least 0x208 |
| 0x04440042 | (u32 Size, ((Size<<4)\|0xC), Buf). Size must be at least 0x130 |
| 0x04450040 | (u8 unk_5) |
| 0x04460000 | Returns: u8 unk_5 |
| 0x04470002 | RegisterNewArrivalEventPrivileged |
| 0x04480000? | Stubbed |
| 0x04490142 | RegisterTaskPrivileged |
| 0x044A0180 | SetStorageInfoPrivileged |
| 0x044B01C0 | RegisterStorageEntryPrivileged |
| 0x044C0080 | UnregisterStoragePrivileged |
| 0x044D0080 | GetStorageInfoPrivileged |
| 0x044E0080 | GetStorageEntryInfoPrivileged |
| 0x044F0102 | UpdateTaskIntervalPrivileged |
| 0x04500102 | UpdateTaskCountPrivileged |
| 0x045100C2 | GetTaskIntervalPrivileged |
| 0x045200C2 | GetTaskCountPrivileged |
| 0x045300C2 | GetTaskServiceStatusPrivileged |
| 0x04540102 | GetTaskStatePrivileged |
| 0x045500C2 | GetTaskResultPrivileged |
| 0x045600C2 | GetTaskCommErrorCodePrivileged |
| 0x04570142 | GetTaskStatusPrivileged |
| 0x04580104 | SetTaskQueryPrivileged |

boss:P also contains all of the commands from boss:U.

When Home Menu loads the SpotPass CBMD with Extended_Banner, it uses bossP command 0x040D0182 first. Then it uses GetNsDataHeaderInfoPrivileged, then ReadNsDataPrivileged for loading the actual banner data.

# BOSS Service "boss:M"

| Command Header | Description |
|---|---|
| 0x00010002 | ? |
| 0x00020000 | ? |
| 0x00030040 | ? |
| 0x00040000 | ? |
| 0x00050000 | ? |
| 0x00060000 | ? |
| 0x00070000 | ? |

# programIDs
BOSS uses programIDs raw without any handling for the New3DS programID-low bitmask. For example, attempting a NsDataId listing with the New3DS bitmask set will fail, if BOSS is only setup for that programID with the New3DS bitmask clear.

When initializing BOSS with the default programID, the New3DS programID-low bitmask is always clear for New3DS titles since that's how it was originally registered with FS. Hence, the programID in the BOSS-container must always have the New3DS bitmask clear. This also means everything using the BOSSP commands with the raw programIDs loaded from AM title-listing are broken with New3DS titles, for example Extended_Banner.

# Content Data Storage
SpotPass content for each application is stored under the extdata specified by BOSS:SetStorageInfo. Certain commands verify that the PID associated with the current service session has access to the specified extdata by using FS:CheckAuthorityToAccessExtSaveData, returning an error on failure. This basically renders SpotPass unusable under user-processes(when initialized under those processes) which don't have access to any SD extdata(unless NAND extdata is used instead).

All of these commands using FS:CheckAuthorityToAccessExtSaveData are: BOSS:SetStorageInfo and RegisterStorageEntry, for both BOSSU and BOSSP.

BOSS-container content is stored in the extdata registered for the programID specified in the BOSS-container, what task it's associated with / what title registered it is irrelevant with BOSS-container data storage.

# Custom SpotPass content
SpotPass supports raw content download without using the encrypted+signed SpotPass container(raw content is used by Home Menu SpotPass VersionList for example). However, this is incompatible with the data-loading method used with SpotPass-container content(NsData commands can't be used with it).

When writing the raw content, it firsts deletes and creates the "<taskID>" file under the data-storage extdata with normal extdata(not the separate boss archive). Once successful, the final filename specified by the task config will be deleted if needed, then the "<taskID>" file will be renamed to the final filename. Afterwards, the user-process can access the final file just like any other extdata file.

For using custom content with the SpotPass container(like official titles), the only known ways to do so is: "CFW" / ARM11-kernelhax with the sigchecks for this patched, or some sort of BOSS-sysmodule exploit if there's any vulns to begin with.

# HTTP upload
SpotPass tasks can be used for uploading data via HTTP POST. The exact method varies, but the main one is a raw POST.

The content data is loaded from the following path: snprintf(outpath, outpathsize, "%s/%s%02x.up", archivepath, taskidstr_probably, unk);

The archivepath can be either "bossdb:"(BOSS-sysmodule NAND savedata) or the content-data-storage extdata. Certain other paths in the BOSS savedata can be used too.

# BOSS Tasks
The TaskID is a 8-byte buffer containing a string including NUL-terminator(taskIDs are compared with: strncmp(str0, str1, 7)).

When disabling SpotPass, applications use BOSSU:CancelTask then BOSSU:UnregisterTask, to delete each task.

Each process can only access tasks which it created, not other processes' tasks(even when using bossP with init_programID=0).

After registration, tasks will not automatically run until they are started using one of the start-task commands.

# NsDataId
This is an u32 ID for SpotPass content, used with the NsData service commands etc.

# NsDataHeaderInfo
This type contains information about an NsData, the fields match exactly with the Payload Content Header without the hash and signature. When the input type is not one of the below or when the specified output size doesn't match the expected size for this type, an error is returned.

| Type | Size | Description |
|---|---|---|
| 0x0 | 0x8 | Program ID |
| 0x1 | 0x4 | Unknown field |
| 0x2 | 0x4 | Content datatype |
| 0x3 | 0x4 | Payload size |
| 0x4 | 0x4 | NS Data ID |
| 0x5 | 0x4 | Version |
| 0x6 | 0x20 | Everything: |

# PropertyIDs

| ID | Size | Type | Read | Write | Rewritable | Description |
|---|---|---|---|---|---|---|
| 0x0 | 0x1 | u8 | Yes | Yes | Yes | Priority. Represents the priority of a task |
| 0x1 | 0x1 | u8 | Yes | Yes | Yes | SchedulingPolicy. Unknown purpose, the API on games force this to 1 |
| 0x2 | 0x4 | u32 | Yes | Yes | Yes | TaskTargetDuration. Unknown purpose, the API on games require a value below 0x10000 (not inclusive) |
| 0x3 | 0x4 | u32 | Yes | Yes | Yes | Interval in seconds of the task |
| 0x4 | 0x4 | u32 | Yes | Yes | Yes | Count. Number of times that the task will be run. If zero, the task is persistent |
| 0x5 | 0x1 | u8 | Yes | Yes | Yes | TaskPermission. Unknown purpose, the API on games require a value between 0 and 3 |
| 0x6 | 0x1 | u8 | Yes | Yes | No | ActionCode. Represents the action that a task will perform |
| 0x7 | 0x200 | char[512] | Yes | Yes | No | URL. Unused for DataStore actions |
| 0x8 | 0x4 | Yes | Yes | No | ? |  |
| 0x9 | 0x1 | Yes | Yes | No | Controls the action data type? The API on games require a value between 0 and 6 |  |
| 0xA | 0x100 | Yes | Yes | No | Unknown action data. Shares buffer with properties 0xB and 0x3E |  |
| 0xB | 0x200 | Yes | Yes | No | Unknown action data. Shares buffer with properties 0xA and 0x3E |  |
| 0xC | 0x4 | Handle | Yes | Yes | No | Optional file handle with the data to send |
| 0xD | 0x360 | HeaderField[3] | Yes | Yes | No | HeaderFields. Additional headers to include in the request sent to the server. Structure: |
| 0xE | 0x4 | u32[1] | Yes | Yes | No | ClientCerts. List of cert IDs to use as client certs |
| 0xF | 0xC | u32[3] | Yes | Yes | No | RootCAs. List of cert IDs to use as root CAs |
| 0x10 | 0x1 | u8 | Yes | Yes | No | FSClientCert. If non-zero, enables the task client certificate to be read from the filesystem. May be a bool? |
| 0x11 | 0x1 | u8 | Yes | Yes | No | FSRootCA. If non-zero, enables the task root CA to be read from the filesystem. May be a bool? |
| 0x12 | 0x1 | u8 | Yes | Yes | No | ApInfoType |
| 0x13 | 0x4 | u32 | Yes | Yes | No | RootCaCount. Amount of root CAs stored in property 0xF |
| 0x14 | 0x4 | u32 | Yes | Yes | No | ClientCertCount. Amount of client certificates stored in property 0xE |
| 0x15 | 0x40 | Yes | Yes | No | ? |  |
| 0x16 | 0x4 | Yes | Yes | No | ? |  |
| 0x17 | No | No | No | Reserved |  |  |
| 0x18 | 0x1 | Yes | Yes | No | Unknown purpose, the API on games force this to 1 |  |
| 0x19 | 0x1 | Yes | Yes | No | ? |  |
| 0x1A | 0x1 | Yes | Yes | No | ? |  |
| 0x1B | 0x4 | Yes | Yes | No | ? |  |
| 0x1C | 0x4 | Yes | Yes | No | ? |  |
| 0x1D | 0x1 | u8 | Yes | No | No | TaskStateCode |
| 0x1E | 0x1 | Yes | No | No | ? |  |
| 0x1F | 0x1 | Yes | No | No | ? |  |
| 0x20 | 0x1 | u8 | Yes | No | No | TaskResultCode. Unknown purpose |
| 0x21 | 0x1 | u8 | Yes | No | No | TaskServiceStatus. Unknown purpose |
| 0x22 | 0x1 | Yes | No | No | ? |  |
| 0x23 | 0x4 | u32 | Yes | No | No | CommErrorCode. Received HTTP status code when performing the task. Set to 0 for successful codes |
| 0x24 | 0x1 | Yes | No | No | ? |  |
| 0x25 | 0x4 | Yes | No | No | ? |  |
| 0x26 | 0x4 | Yes | No | No | ? |  |
| 0x27 | 0x4 | Yes | No | No | ? |  |
| 0x28 | 0x8 | u64 | Yes | No | No | LastSuccessfulTimestamp. Number of seconds since the year 2000 of the last successful run of the task |
| 0x29 | 0x8 | Yes | No | No | ? |  |
| 0x2A | 0x4 | Yes | No | No | ? |  |
| 0x2B | 0x4 | Yes | No | No | ? |  |
| 0x2C | 0x1 | Yes | No | No | ? |  |
| 0x2D | 0x2 | Yes | No | No | ? |  |
| 0x2E | 0x2 | Yes | No | No | ? |  |
| 0x2F | 0x40 | char[64] | Yes | No | No | LastModifiedHeader. Date string from the Last-Modified HTTP header received when executing the task |
| 0x30 | 0x1 | Yes | No | No | ? |  |
| 0x31 | 0x4 | Yes | No | No | ? |  |
| 0x32 | 0x100 | Yes | No | No | ? |  |
| 0x33 | 0x2 | u16 | Yes | No | No | TotalApps. Number of application IDs on the below list |
| 0x34 | 0x400 | u64[128] | Yes | No | No | AppIdList. List of application IDs registered in BOSS |
| 0x35 | 0x2 | u16 | Yes | No | No | TotalTasks. Number of task IDs on the below list |
| 0x36 | 0x400 | char[8][128] | Yes | No | No | TaskIdList. List of task IDs registered by the application |
| 0x37 | 0x2 | u16 | Yes | No | No | TotalSteps. Number of step IDs on the below list |
| 0x38 | 0x80 | u8[128] | Yes | No | No | StepIdList. List of steps that the task has registered |
| 0x39 | No | No | No | Reserved |  |  |
| 0x3A | No | No | No | Reserved |  |  |
| 0x3B | 0x4 | Yes | Yes | No | ? |  |
| 0x3C | No | No | No | Reserved |  |  |
| 0x3D | No | No | No | Reserved |  |  |
| 0x3E | 0x200 | Yes | Yes | No | DataStoreDownloadActionData. Shares buffer with properties 0xA and 0xB |  |
| 0x3F | 0x1 | u8 | Yes | Yes | No | CfgInfoType |

The official name for this type is "PropertyType". The read column represents properties which can be obtained with ReceiveProperty, the write column represents properties which can be set with SendProperty, and the rewritable column indicates properties which can be reassigned into an existing task with ReconfigureTask. If the specified size for the command is larger than the property size, it will use the actual property size instead. When the specified size is less than the actual property size, all of the property data that won't be written to is cleared.

Trying to send a property which doesn't support being sent will give an error 0xC960F84D. Using reserved properties as an argument will give the same error.

# TaskStateCode

| Value | Description |
|---|---|
| 0x0 | Last task run was successful? |
| 0x2 | Task started. |
| 0x5 | Task not started(also the initial state immediately after task creation). |
| 0x6 | Unknown |
| 0x7 | Task processing failed(such as network error). |

This u8 is returned by BOSSU:GetTaskState.

# PriorityLevel

| Value | Name | Description |
|---|---|---|
| 0x0 | INVALID? | Probably represents an invalid value |
| 0x15 | EXPEDITE1 |  |
| 0x16 | EXPEDITE2 |  |
| 0x17 | EXPEDITE3 |  |
| 0x18 | EXPEDITE4 |  |
| 0x19 | EXPEDITE5 |  |
| 0x1A | EXPEDITE6 |  |
| 0x1B | EXPEDITE7 |  |
| 0x1C | EXPEDITE8 |  |
| 0x23 | EXPEDITE |  |
| 0x50 | HIGH |  |
| 0x7D | MEDIUM | This is the default value inside the games API |
| 0xAA | LOW |  |
| 0xD7 | LOWEST |  |
| 0xDD | LOWEST1 |  |
| 0xDE | LOWEST2 |  |
| 0xDF | LOWEST3 |  |
| 0xE0 | LOWEST4 |  |
| 0xE1 | LOWEST5 |  |
| 0xE2 | LOWEST6 |  |
| 0xE3 | LOWEST7 |  |
| 0xE4 | LOWEST8 |  |
| 0xFF | STOPPED | The task won't be run |

Represents the priority of a task. Any values outside the ones listed above are considered invalid.

# ActionCode

| Value | Description |
|---|---|
| 0x1 | FileList? Action code used for listing files on the BOSS server. May be a generic raw download? |
| 0x2 | NsaDownload? Action code for downloading data from the given URL, principally an NsData |
| 0x3 | Upload? Action code for uploading data to the given URL |
| 0x4 | ? |
| 0x5 | ? |
| 0x6 | Action code used by task ID "pl" from the Home Menu |
| 0x7 | Action code used by task ID "phu" from the Home Menu |
| 0x8 | Action code used by task ID "tiu" from the Home Menu |
| 0x9 | Action code used by task ID "splu" from the Home Menu |
| 0xA | Action code used for downloading data from DataStore through an Hpp server. Stores notification data? |
| 0xB | Action code related to DataStore? |
| 0xC | Action code used for StreetPass Relay |
| 0xD | Action code used for downloading the title version list (versionList.dat) |

This represents the action that a task will perform.

# ApInfoType

| Flag | Description |
|---|---|
| 0x1 | Adds the "apgroup" parameter to the query |
| 0x2 | Adds the "aparea" parameter to the query |
| 0x4 | Adds the "ap" parameter to the query |

This is a set of flags which add additional paramaters to the URL query with information about the access point the console is connected to.

# CfgInfoType

| Flag | Description |
|---|---|
| 0x1 | Adds the "c" (two-letter country code) parameter to the query |
| 0x2 | Adds the "l" (two-letter language code) parameter to the query |
| 0x4 | Adds the "tm" (target model) parameter to the query |

This is a set of flags which add additional paramaters to the URL query with information about the console configuration.

# Errors

| Error-code | Description |
|---|---|
| 0xC8A0F833 | taskID not found. |
| 0xC8A0F836 | taskID already exists, for task creation. |
| 0xC8A0F842 | The specified programID is not setup for BOSS. |
| 0xC8A0F843 | The specified NsDataId was not found. |

Category:Services


