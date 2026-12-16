# BOSSU — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 55 command pages, 24774 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## BOSSU:CancelTask

# Request

  Header: Cmd=0x001E, Param=1, Xlat=2
- Task ID size, including NULL terminator
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Response

  Header: Cmd=0x001E, Param=1, Xlat=2
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Description
Cancels the given task on the program ID of the current session.


## BOSSU:DeleteNsData

# Request

  Header: Cmd=0x0026, Param=1, Xlat=0
- u32, NS Data ID

# Response

  Header: Cmd=0x0026, Param=1, Xlat=0
- Result code

# Description
Deletes the given NS Data ID from the storage of the program ID of the current session.


## BOSSU:GetErrorCode

# Request

  Header: Cmd=0x002E, Param=1, Xlat=0
- u8, TaskResultCode

# Response

  Header: Cmd=0x002E, Param=2, Xlat=0
- Result code
- u32, Error code

# Description
Converts the given task result code into an error code (004-XXXX). The returned value is an integer 004XXXX.

The error code is looked up in a table. When the input value is 0x71, the output is 46001+5 (004-6006). Otherwise when no match is found in the table and it's not 0x71, the error code is 004-6001.

This always returns result code 0.


## BOSSU:GetNewArrivalFlag

# Request

  Header: Cmd=0x0007, Param=0, Xlat=0

# Response

  Header: Cmd=0x0007, Param=2, Xlat=0
- Result code
- bool, New arrivals

# Description
Checks if there is new content for the program ID of the current session.


## BOSSU:GetNsDataAdditionalInfo

# Request

  Header: Cmd=0x002A, Param=1, Xlat=0
- u32, NS Data ID

# Response

  Header: Cmd=0x002A, Param=2, Xlat=0
- Result code
- u32, Additional info

# Description
Gets additional info from the header of the given NS Data ID of the program ID of the current session.


## BOSSU:GetNsDataHeaderInfo

# Request

  Header: Cmd=0x0027, Param=3, Xlat=2
- u32, NS Data ID
- u8, HeaderInfoType
- u32, Buffer size
- mapped buffer descriptor ( bytes) + pointer word: Data buffer

# Response

  Header: Cmd=0x0027, Param=1, Xlat=2
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Data buffer

# Description
Gets information from the header of the given NS Data ID of the program ID of the current session.


## BOSSU:GetNsDataIdList

# Request

  Header: Cmd=0x0010, Param=4, Xlat=2
- u32, Filter
- u32, Number of entries that the list can hold (max entries)
- u16, Starting index in the internal NS Data ID list
- u32, Starting NS Data ID
- mapped buffer descriptor ( bytes) + pointer word: Output NS Data ID list

# Response

  Header: Cmd=0x0010, Param=3, Xlat=2
- Result code
- u16, Actual number of output entries
- u16, Last index copied to output in the internal NS Data ID list
- mapped buffer descriptor ( bytes) + pointer word: Output NS Data ID list

# Description
Writes an array of NS Data ID entries (u32) for the program ID of the current session to the output buffer using the provided filters.

# Internals
This eventually calls a function with the following type parameters: 0, 1, 1. This function doesn't use the second type parameter. Afterwards another function is called using the program ID.

The first type parameter is a filter based on the new flag of the NsData:

| Value | Description |
|---|---|
| 0 | Allow everything. This will also unset the arrival flag |
| 1 | Only allow entries which don't have the new flag set. This will also set the arrival flag |
| 2 | Only allow entries which have the new flag set. This will also set the arrival flag |

The second type parameter represents the session being used for the command:

| Value | Description |
|---|---|
| 1 | User |
| 2 | Privileged |

The third type parameter is a filter based on the program ID of the session:

| Value | Description |
|---|---|
| 0 | Allow everything |
| 1 | Only allow entries which have a target program ID matching the program ID of the session |

Hence, this command only lists entries whose program ID matches the one from this session.

# Filter
Content filtering is enabled when this word isn't 0xFFFFFFFF. This is only used for the following: if (filterword_u16high != contentdatatype_u16high || (filterword_u16low & contentdatatype_u16low) == 0) continue; Hence, filterword_u16high must match contentdatatype_u16high, and the bitmask specified by filterword_u16low must be non-zero in contentdatatype_u16low. The contentdatatype is extracted from the extdata filename, which originates from the BOSS-container. The NS Data ID for the content entry is only written to the output when processing isn't skipped due to filtering.

# Start NsDataId
This field is only used when the starting index is non-zero or when this field is non-zero.

The NS Data ID at the specified starting index must match this field, otherwise error 0xD840F846 is returned. It will then skip normal content entry processing for this matching entry (cur_wordindex is field is increased by 0x1 before starting the content entry processing loop).


## BOSSU:GetNsDataIdList1

# Request

  Header: Cmd=0x0011, Param=4, Xlat=2
- [6 words] Identical to BOSSU:GetNsDataIdList

# Response

  Header: Cmd=0x0011, Param=3, Xlat=2
- Result code
- [4 words] Identical to BOSSU:GetNsDataIdList

# Description
Identical to BOSSU:GetNsDataIdList, except the called function mentioned here is used with the following type parameters: 0, 1, 0. Thus, this command doesn't filter by either the new flag or the program ID of the current session.


## BOSSU:GetNsDataIdList2

# Request

  Header: Cmd=0x0012, Param=4, Xlat=2
- [6 words] Identical to BOSSU:GetNsDataIdList

# Response

  Header: Cmd=0x0012, Param=3, Xlat=2
- Result code
- [4 words] Identical to BOSSU:GetNsDataIdList

# Description
Identical to BOSSU:GetNsDataIdList, except the called function mentioned here is used with the following type parameters: 1, 1, 1. Thus, this parameter filters by entries which don't have the new flag set and those with a matching program ID of the current session.


## BOSSU:GetNsDataIdList3

# Request

  Header: Cmd=0x0013, Param=4, Xlat=2
- [6 words] Identical to BOSSU:GetNsDataIdList

# Response

  Header: Cmd=0x0013, Param=3, Xlat=2
- Result code
- [4 words] Identical to BOSSU:GetNsDataIdList

# Description
Identical to BOSSU:GetNsDataIdList, except the called function mentioned here is used with the following type parameters: 1, 1, 0. Thus, this command filters by entries which don't have the new flag set, and doesn't filter by the program ID.


## BOSSU:GetNsDataLastUpdate

# Request

  Header: Cmd=0x002D, Param=1, Xlat=0
- u32, NS Data ID

# Response

  Header: Cmd=0x002D, Param=3, Xlat=0
- Result code
- [2 words] u64, Last update

# Description
Reads the last update field from the header of the given NS Data ID of the program ID of the current session.


## BOSSU:GetNsDataNewFlag

# Request

  Header: Cmd=0x002C, Param=1, Xlat=0
- u32, NS Data ID

# Response

  Header: Cmd=0x002C, Param=2, Xlat=0
- Result code
- bool, New flag

# Description
Gets the new flag from the given NS Data ID of the program ID of the current session.


## BOSSU:GetOptoutFlag

# Request

  Header: Cmd=0x000A, Param=0, Xlat=0

# Response

  Header: Cmd=0x000A, Param=2, Xlat=0
- Result code
- bool, Flag

# Description
Gets whether the program ID of the current session has opted out of any BOSS communications.


## BOSSU:GetStepIdList

# Request

  Header: Cmd=0x000F, Param=1, Xlat=2
- u32, Task ID size, including NULL terminator
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Response

  Header: Cmd=0x000F, Param=1, Xlat=2
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Description
Loads the list of step IDs of the given task into the local session so that it can be retrieved with PropertyIDs 0x37 and 0x38 on BOSSU:ReceiveProperty.


## BOSSU:GetStorageEntryInfo

# Request

  Header: Cmd=0x0030, Param=0, Xlat=0

# Response

  Header: Cmd=0x0030, Param=3, Xlat=0
- Result code
- u32, Storage size
- u16, Entry ID?

# Description
Gets information about the current storage entry being used for the program ID of the current session.


## BOSSU:GetStorageInfo

# Request

  Header: Cmd=0x0004, Param=0, Xlat=0

# Response

  Header: Cmd=0x0004, Param=2, Xlat=0
- Result code
- u32, Storage size

# Description
Gets information about the current storage being used for the program ID of the current session.


## BOSSU:GetStorageOption

# Request

  Header: Cmd=0x0032, Param=0, Xlat=0

# Response

  Header: Cmd=0x0032, Param=5, Xlat=0
- Result code
- u8, Unknown
- u32, Unknown
- u16, Unknown
- u16, Unknown

# Description
Gets options for the storage of the program ID of the current session.


## BOSSU:GetTaskCommErrorCode

# Request

  Header: Cmd=0x0022, Param=1, Xlat=2
- u32, Task ID size, including NULL terminator
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Response

  Header: Cmd=0x0022, Param=4, Xlat=2
- Result code
- u32, TaskCommErrorCode
- u32, Count
- u8, Current step ID
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Description
Gets the communications error code of the given task on the program ID of the current session.

The TaskCommErrorCode represents the HTTP status code received when performing a task.


## BOSSU:GetTaskCount

# Request

  Header: Cmd=0x001A, Param=1, Xlat=2
- u32, Task ID size, including NULL terminator
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Response

  Header: Cmd=0x001A, Param=2, Xlat=2
- Result code
- u32, Count
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Description
Gets the count of the given task on the program ID of the current session.


## BOSSU:GetTaskError

# Request

  Header: Cmd=0x0024, Param=2, Xlat=2
- u32, Task ID size, including NULL terminator
- u8, Step ID
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Response

  Header: Cmd=0x0024, Param=2, Xlat=2
- Result code
- u8, Current step ID
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Description
Loads the error of the given task on the program ID of the current session into property ID 0x30, which can be accessed with BOSSU:ReceiveProperty.


## BOSSU:GetTaskFinishHandle

# Request

  Header: Cmd=0x001F, Param=0, Xlat=0

# Response

  Header: Cmd=0x001F, Param=1, Xlat=2
- Result code
- handle descriptor for copying 1 handle(s)
- KEvent event

# Description
Returns an event handle for the current session which is signaled when the task currently loaded in the session finishes.


## BOSSU:GetTaskIdList

# Request

  Header: Cmd=0x000E, Param=0, Xlat=0

# Response

  Header: Cmd=0x000E, Param=1, Xlat=0
- Result code

# Description
Loads the list of task IDs into the local session so that it can be retrieved with PropertyIDs 0x35 and 0x36 on BOSSU:ReceiveProperty.


## BOSSU:GetTaskInfo

# Request

  Header: Cmd=0x0025, Param=2, Xlat=2
- u32, Task ID size, including NULL terminator
- u8, Step ID
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Response

  Header: Cmd=0x0025, Param=1, Xlat=2
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Description
Loads all configuration properties of the given task on the program ID of the current session so that they can be accessed with BOSSU:ReceiveProperty. This can be used for reconfiguring an existing task and keep all unmodified values the same.

The status properties aren't loaded with this command.


## BOSSU:GetTaskInterval

# Request

  Header: Cmd=0x0019, Param=1, Xlat=2
- u32, Task ID size, including NULL terminator
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Response

  Header: Cmd=0x0019, Param=2, Xlat=2
- Result code
- u32, Interval
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Description
Gets the interval of the given task on the program ID of the current session.


## BOSSU:GetTaskPriority

# Request

  Header: Cmd=0x0034, Param=1, Xlat=2
- u32, Task ID size, including NULL terinator
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Response

  Header: Cmd=0x0034, Param=2, Xlat=2
- Result code
- u8, Task priority
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Description
This loads the current state of PropertyID 0x0 (task priority) for the given task on the program ID of the current session.


## BOSSU:GetTaskQuery

# Request

  Header: Cmd=0x0037, Param=2, Xlat=4
- u32, Task ID size, including NULL terminator
- u32, Task query size
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer
- mapped buffer descriptor ( bytes) + pointer word: Task query

# Response

  Header: Cmd=0x0037, Param=1, Xlat=4
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer
- mapped buffer descriptor ( bytes) + pointer word: Task query

# Description
Gets the task query to the task for the program ID of the current session. The task query is a 0x60-byte structure, so the size is always 0x60.


## BOSSU:GetTaskResult

# Request

  Header: Cmd=0x0021, Param=1, Xlat=2
- u32, Task ID size, including NULL terminator
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Response

  Header: Cmd=0x0021, Param=4, Xlat=2
- Result code
- u8, TaskResult
- u32, Count
- u8, Current step ID
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Description
Gets the result of the given task on the program ID of the current session.


## BOSSU:GetTaskServiceStatus

# Request

  Header: Cmd=0x001B, Param=1, Xlat=2
- u32, Task ID size, including NULL terminator
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Response

  Header: Cmd=0x001B, Param=2, Xlat=2
- Result code
- u8, Service status
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Description
Gets the service status of the given task on the program ID of the current session.


## BOSSU:GetTaskState

# Request

  Header: Cmd=0x0020, Param=2, Xlat=2
- u32, Task ID size, including NULL terminator
- bool, Unknown
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Response

  Header: Cmd=0x0020, Param=4, Xlat=2
- Result code
- u8, TaskStateCode
- u32, Count
- u8, Current step ID
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Description
Gets the state of the given task on the program ID of the current session.


## BOSSU:GetTaskStatus

# Request

  Header: Cmd=0x0023, Param=3, Xlat=2
- u32, Task ID size, including NULL terminator
- bool, Unknown
- u8, Step ID
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Response

  Header: Cmd=0x0023, Param=2, Xlat=2
- Result code
- u8, Current step ID
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Description
Gets the status of the given task on the program ID of the current session. Alongside the current step ID the reponse, more detailed information is loaded into properties which can be accessed with BOSSU:ReceiveProperty.


## BOSSU:InitializeSession

# Request

  Header: Cmd=0x0001, Param=2, Xlat=2
- [2 words] u64, Program ID, unused with BOSS:U.
- process ID descriptor (0x20) + placeholder process ID word

# Response

  Header: Cmd=0x0001, Param=1, Xlat=0
- Result code

# Description
Initializes a BOSS session with access to the data belonging to either the provided program ID (only in privileged mode), or to the caller process.


## BOSSU:ReadNsData

# Request

  Header: Cmd=0x0028, Param=4, Xlat=2
- u32, NS Data ID
- [2 words] s64, Offset
- u32, Buffer size
- mapped buffer descriptor ( bytes) + pointer word: Data buffer

# Response

  Header: Cmd=0x0028, Param=3, Xlat=2
- Result code
- u32, Actual read size
- u32, Version of the NS Data
- mapped buffer descriptor ( bytes) + pointer word: Data buffer

# Description
Reads the content from the given NS Data ID of the program ID of the current session.


## BOSSU:ReceiveProperty

# Request

  Header: Cmd=0x0016, Param=2, Xlat=2
- u16, Property ID
- u32, Buffer size
- mapped buffer descriptor ( bytes) + pointer word: Data buffer

# Response

  Header: Cmd=0x0016, Param=2, Xlat=2
- Result code
- u32, Actual read size
- mapped buffer descriptor ( bytes) + pointer word: Data buffer

# Description
Same as BOSSU:SendProperty except for reading.


## BOSSU:ReconfigureTask

# Request

  Header: Cmd=0x000D, Param=2, Xlat=2
- u32, Task ID size, including NULL terminator
- u8, Step ID
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Response

  Header: Cmd=0x000D, Param=1, Xlat=2
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Description
Reconfigures the given task on the program ID of the current session using the new properties given using BOSSU:SendProperty. Not all properties can be reconfigured.


## BOSSU:RegisterImmediateTask

# Request

  Header: Cmd=0x0035, Param=3, Xlat=2
- u32, Task ID size, including NULL terminator
- bool, TaskOption configured
- u8, Step ID
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Response

  Header: Cmd=0x0035, Param=1, Xlat=2
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Description
Registers a task for the program ID of the current session and updates the BOSS savedata immediately, using information previously configured with BOSSU:SendProperty.

Immediate tasks are those that are configured to run immediately and only once (the count and interval are set to 1). 

The input bool is set to true in the SDK if the application provides a TaskOption, which contains some of the properties that can be configured.


## BOSSU:RegisterNewArrivalEvent

# Request

  Header: Cmd=0x0008, Param=0, Xlat=2
- handle descriptor for copying 1 handle(s)
- KEvent event

# Response

  Header: Cmd=0x0008, Param=1, Xlat=0
- Result code

# Description
This registers the provided event to be signaled when new content arrives to the program ID of the current session. The event is stored in a global table with up to 5 entries, and distinguishes between user and privileged events.


## BOSSU:RegisterPrivateClientCert

# Request

  Header: Cmd=0x0006, Param=2, Xlat=4
- u32, Client certificate size
- u32, Client certificate key size
- mapped buffer descriptor ( bytes) + pointer word: Input client certificate buffer
- mapped buffer descriptor ( bytes) + pointer word: Input client certificate key buffer

# Response

  Header: Cmd=0x0006, Param=1, Xlat=4
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Input client certificate buffer
- mapped buffer descriptor ( bytes) + pointer word: Input client certificate key buffer

# Description

This registers a private client certificate to be used by BOSS for the program ID of the current session. The certificate is saved to the BOSS savedata as: "bossdb:/%s_CL" and the certificate key is saved as: "bossdb:/%s_CLK", where %s goes the program ID Ascii85 encoded.


## BOSSU:RegisterPrivateRootCa

# Request

  Header: Cmd=0x0005, Param=1, Xlat=2
- u32, Buffer size
- mapped buffer descriptor ( bytes) + pointer word: Input root CA buffer

# Response

  Header: Cmd=0x0005, Param=1, Xlat=2
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Input root CA buffer

# Description

This registers a private root certificate to be used by BOSS for the program ID of the current session. The certificate is saved to the BOSS savedata as: "bossdb:/%s_CA%d", where %s goes the program ID Ascii85 encoded and %d is the index of the root certificate.


## BOSSU:RegisterStorageEntry

# Request

  Header: Cmd=0x002F, Param=5, Xlat=0
- [2 words] u64 Extdata ID
- u32, Storage size
- u16, Entry ID?
- u8, MediaType (only NAND or SD)

# Response

  Header: Cmd=0x002F, Param=1, Xlat=0
- Result code

# Description
Registers a storage entry for the program ID of the current session, reserving storage for up to the given size. This is immediately written into the BOSS NAND savedata.


## BOSSU:RegisterTask

# Request

  Header: Cmd=0x000B, Param=3, Xlat=2
- u32, Task ID size, including NULL terminator
- bool, TaskOption configured
- u8, Step ID
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Response

  Header: Cmd=0x000B, Param=1, Xlat=2
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Description
Registers a task for the program ID of the current session and updates the BOSS savedata immediately, using information previously configured with BOSSU:SendProperty.

The input bool is set to true in the SDK if the application provides a TaskOption, which contains some of the properties that can be configured.


## BOSSU:SendProperty

# Request

  Header: Cmd=0x0014, Param=2, Xlat=2
- u16, Property ID
- u32, Buffer size
- mapped buffer descriptor ( bytes) + pointer word: Data buffer

# Response

  Header: Cmd=0x0014, Param=1, Xlat=2
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Data buffer

# Description
Sets the data for the specified property within the current session. This data will be written into FS later when registering or reconfiguring a task.


## BOSSU:SendPropertyHandle

# Request

  Header: Cmd=0x0015, Param=1, Xlat=2
- u16 PropertyID
- handle descriptor for copying 1 handle(s)
- Handle

# Response

  Header: Cmd=0x0015, Param=1, Xlat=0
- Result code

# Description
Same as BOSSU:SendProperty, but used for properties that are stored as handles.


## BOSSU:SetNsDataAdditionalInfo

# Request

  Header: Cmd=0x0029, Param=2, Xlat=0
- u32, NS Data ID
- u32, Additional info

# Response

  Header: Cmd=0x0029, Param=1, Xlat=0
- Result code

# Description
Writes additional info into the header of the given NS Data ID of the program ID of the current session.


## BOSSU:SetNsDataNewFlag

# Request

  Header: Cmd=0x002B, Param=2, Xlat=0
- u32, NS Data ID
- bool, New flag

# Response

  Header: Cmd=0x002B, Param=1, Xlat=0
- Result code

# Description
Sets the new flag on the given NS Data ID of the program ID of the current session.


## BOSSU:SetOptoutFlag

# Request

  Header: Cmd=0x0009, Param=1, Xlat=0
- bool, Flag

# Response

  Header: Cmd=0x0009, Param=1, Xlat=0
- Result code

# Description
Sets whether to opt out of any BOSS communications for the program ID of the current session.


## BOSSU:SetStorageInfo

# Request

  Header: Cmd=0x0002, Param=4, Xlat=0
- [2 words] u64 Extdata ID
- u32, Storage size
- u8, MediaType (only NAND or SD)

# Response

  Header: Cmd=0x0002, Param=1, Xlat=0
- Result code

# Description
This sets the extdata storage info for the program ID of the current session, reserving storage for up to the given size. This is immediately written into the BOSS NAND savedata.


## BOSSU:SetStorageOption

# Request

  Header: Cmd=0x0031, Param=4, Xlat=0
- u8, Unknown
- u32, Unknown
- u16, Unknown
- u16, Unknown

# Response

  Header: Cmd=0x0031, Param=1, Xlat=0
- Result code

# Description
Sets options for the storage of the program ID of the current session.


## BOSSU:SetTaskQuery

# Request

  Header: Cmd=0x0036, Param=2, Xlat=4
- u32, Task ID size, including NULL terminator
- u32, Task query size
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer
- mapped buffer descriptor ( bytes) + pointer word: Task query

# Response

  Header: Cmd=0x0036, Param=1, Xlat=4
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer
- mapped buffer descriptor ( bytes) + pointer word: Task query

# Description
Sets a task query to the task for the program ID of the current session. The task query is a 0x60-byte structure, so the size is always 0x60.


## BOSSU:StartBgImmediate

# Request

  Header: Cmd=0x0033, Param=1, Xlat=2
- u32, Task ID size, including NULL terminator
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Response

  Header: Cmd=0x0033, Param=1, Xlat=2
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Description
Seems similar to BOSSU:StartTaskImmediate?


## BOSSU:StartTask

# Request

  Header: Cmd=0x001C, Param=1, Xlat=2
- Task ID size, including NULL terminator
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Response

  Header: Cmd=0x001C, Param=1, Xlat=2
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Description
Starts the given task on the program ID of the current session.


## BOSSU:StartTaskImmediate

# Request

  Header: Cmd=0x001D, Param=1, Xlat=2
- Task ID size, including NULL terminator
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Response

  Header: Cmd=0x001D, Param=1, Xlat=2
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Description
Starts the given immediate task on the program ID of the current session. Immediate tasks are those that are configured to run immediately and only once (the count and interval are set to 1).


## BOSSU:UnregisterStorage

# Request

  Header: Cmd=0x0003, Param=0, Xlat=0

# Response

  Header: Cmd=0x0003, Param=1, Xlat=0
- Result code

# Description
Unregisters the storage of the program ID of the current session.


## BOSSU:UnregisterTask

# Request

  Header: Cmd=0x000C, Param=2, Xlat=2
- u32, Task ID size, including NULL terminator
- u8, Step ID
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Response

  Header: Cmd=0x000C, Param=1, Xlat=2
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Description
Unregisters the given task from the program ID of the current session.


## BOSSU:UpdateTaskCount

# Request

  Header: Cmd=0x0018, Param=2, Xlat=2
- u32, Task ID size, including NULL terminator
- u32, Count
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Response

  Header: Cmd=0x0018, Param=1, Xlat=2
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Description
Updates the count of the given task on the program ID of the current session.


## BOSSU:UpdateTaskInterval

# Request

  Header: Cmd=0x0017, Param=2, Xlat=2
- u32, Task ID size, including NULL terminator
- u32, Interval
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Response

  Header: Cmd=0x0017, Param=1, Xlat=2
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Task ID buffer

# Description
Updates the interval of the given task on the program ID of the current session.
