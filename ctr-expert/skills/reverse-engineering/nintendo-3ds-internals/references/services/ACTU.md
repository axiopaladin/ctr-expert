# ACTU — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 33 command pages, 19906 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## Aliases / redirects

- ACTU:CancelRequest → ACTU:Cancel
- ACTU:GetIndepdendentServiceTokenV2 → ACTU:GetIndependentServiceTokenV2
- ACTU:GetLastResponseCode → ACTU:GetLastResponseResult
- ACTU:GetServiceToken → ACTU:GetCachedIndependentServiceToken


## ACTU:AcquireAccountIdByPrincipalId

# Request

  Header: Cmd=0x0017, Param=2, Xlat=4
- Input principal ID buffer size (count * 4, max total size 0x800)
- u8, unknown (see description)
- handle descriptor for copying 1 handle(s)
- Completion event handle
- static buffer descriptor (id 0) + pointer word: Input principal ID buffer pointer (count * 4, max total size 0x800)

# Response

  Header: Cmd=0x0017, Param=1, Xlat=0
- Result code

# Description
Requests account IDs (Nintendo Network ID usernames) for the given list of principal IDs.

If the u8, unknown parameter is non-zero, error 0xE0A14CC8 is returned.


## ACTU:AcquireAccountInfo

# Request

  Header: Cmd=0x0016, Param=2, Xlat=2
- u8, Account slot
- u32, DataBlock BlkID (see description)
- handle descriptor for copying 1 handle(s)
- Completion event handle

# Response

  Header: Cmd=0x0016, Param=1, Xlat=0
- Result code

# Description
Requests account info for the given account. However, only DataBlock BlkID 0x9 is supported (Mail address). Thus, this command can only request the mail address for any given account.


## ACTU:AcquireAccountInfoRaw

# Request

  Header: Cmd=0x001A, Param=1, Xlat=2
- u8, Account slot
- handle descriptor for copying 1 handle(s)
- Completion event handle

# Response

  Header: Cmd=0x001A, Param=1, Xlat=0
- Result code

# Description
Requests raw (XML) account profile data for the specified account.


## ACTU:AcquireEula

# Request

  Header: Cmd=0x001E, Param=2, Xlat=2
- u8, Country code
- ISO 639 Set 1 language code (2 characters + NULL termination)
- handle descriptor for copying 1 handle(s)
- Completion event handle

# Response

  Header: Cmd=0x001E, Param=1, Xlat=0
- Result code

# Description
Requests the Nintendo Network EULA corresponding to the given country and language.


## ACTU:AcquireEulaLanguageList

# Request

  Header: Cmd=0x001F, Param=1, Xlat=2
- u8, Country code
- handle descriptor for copying 1 handle(s)
- Completion event handle

# Response

  Header: Cmd=0x001F, Param=1, Xlat=0
- Result code

# Description
Requests a list of languages the Nintendo Network EULA is available in for the specified country.

The resulting data will be in the format of a EulaList structure, with each entry header having all offsets zeroed out except for the LanguageName offset.


## ACTU:AcquireEulaList

# Request

  Header: Cmd=0x000B, Param=1, Xlat=2
- u8, Country code
- handle descriptor for copying 1 handle(s)
- Completion event handle

# Response

  Header: Cmd=0x000B, Param=1, Xlat=0
- Result code

# Description
Requests a list of EULAs for the given country code.


## ACTU:AcquireIndependentServiceToken

# Request

  Header: Cmd=0x0014, Param=14, Xlat=2
- u8, Account slot
- [9 words] ASCII NULL-terminated client ID (max. 32 characters + NULL terminator)
- Cache duration in seconds
- bool, do parental controls check (unused)
- bool, mark this token as non-process specific
- u32, current (caller) title process ID
- handle descriptor for copying 1 handle(s)
- Completion event handle

# Response

  Header: Cmd=0x0014, Param=1, Xlat=0
- Result code

# Description
Requests an independent service token using the given client ID.

The validity duration specifies for how long the requested token will be cached locally. If a token with the same configuration was found in the cache, and this token was acquired within the past Cache duration seconds, this command will use the cached token instead of requesting a new one. It follows that specifying 0 as the cache duration will force the ACT module to always request a new token.

Setting mark this token as non-process specific to true causes the requested token to be accessible from any process. Otherwise, the requested token will only be accessible to the process that created it (via the process ID).

See Independent Service Tokens for details.


## ACTU:AcquireIndependentServiceTokenV2

# Request

  Header: Cmd=0x0020, Param=14, Xlat=2
- u8, Account slot
- [9 words] ASCII NULL-terminated client ID (max. 32 characters + NULL terminator)
- Cache duration in seconds
- bool, do parental controls check (unused)
- bool, mark this token as non-process specific
- u32, current (caller) title process ID
- handle descriptor for copying 1 handle(s)
- Completion event handle

# Response

  Header: Cmd=0x0020, Param=1, Xlat=0
- Result code

# Description
Requests a V2 independent service token using the given client ID.

Other than using the V2 API instead of the V1 API (i.e. /api/v2 instead of /api/v1), this command is identical to ACTU:AcquireIndependentServiceToken.

The validity duration specifies for how long the requested token will be cached locally. If a token with the same configuration was found in the cache, and this token was acquired within the past Cache duration seconds, this command will use the cached token instead of requesting a new one. It follows that specifying 0 as the cache duration will force the ACT module to always request a new token.

Setting mark this token as non-process specific to true causes the requested token to be accessible from any process. Otherwise, the requested token will only be accessible to the process that created it (via the process ID).

See Independent Service Tokens for details.


## ACTU:AcquireMii

# Request

  Header: Cmd=0x0019, Param=1, Xlat=4
- Input persistent ID buffer size (count * 4, max. 0x800)
- handle descriptor for copying 1 handle(s)
- Completion event handle
- static buffer descriptor (id 0) + pointer word: Input persistent ID buffer pointer (count * 4, max. 0x800)

# Response

  Header: Cmd=0x0019, Param=1, Xlat=0
- Result code

# Description
Requests the Miis corresponding to each of the given persistent IDs, for the currently loaded account.


## ACTU:AcquireNexServiceToken

# Request

  Header: Cmd=0x0012, Param=4, Xlat=2
- u8, Account slot
- NEX Server ID
- bool, do parental controls check (unused)
- u32, Process ID of caller title
- handle descriptor for copying 1 handle(s)
- Completion event handle

# Response

  Header: Cmd=0x0012, Param=1, Xlat=0
- Result code

# Description
Requests a NEX service token for the specified NEX server and the specified account. The Process ID is used to obtain the title ID and remaster version of the caller title.


## ACTU:AcquirePrincipalIdByAccountId

# Request

  Header: Cmd=0x0018, Param=1, Xlat=4
- Input account ID buffer size (count * (0x10 + 1), each being max. 16 characters ASCII + NULL terminator, total max size 0x800)
- handle descriptor for copying 1 handle(s)
- Completion event handle
- static buffer descriptor (id 0) + pointer word: Input account ID buffer pointer (max total size 0x800)

# Response

  Header: Cmd=0x0018, Param=1, Xlat=0
- Result code

# Description
Requests principal IDs corresponding to the given account IDs (Nintendo Network ID usernames).


## ACTU:AcquireTimeZoneList

# Request

  Header: Cmd=0x000C, Param=2, Xlat=2
- u8, Country code
- u8, Language code
- handle descriptor for copying 1 handle(s)
- Completion event handle

# Response

  Header: Cmd=0x000C, Param=1, Xlat=0
- Result code

# Description
Requests a list of timezones according to the specified country and language.


## ACTU:Cancel

# Request

  Header: Cmd=0x0004, Param=0, Xlat=0

# Response

  Header: Cmd=0x0004, Param=1, Xlat=0
- Result code

# Description
Cancels any currently running async request.


## ACTU:FindSlotNoByUuid

# Request

  Header: Cmd=0x000F, Param=5, Xlat=0
- u32, Unique ID (see description)
- [4 words] Input UUID

# Response

  Header: Cmd=0x000F, Param=2, Xlat=0
- Result code
- u8, Account slot

# Description
Attempts looking up the account slot number for the given account UUID.

The following methods of lookup are possible using this command:

| Value of "Unique ID" parameter | Description |
|---|---|
| -1 (0xFFFFFFFF) | Returns the account slot for the account whose UUID matches the input UUID exactly. |
| -2 (0xFFFFFFFE) | Returns the account slot for the account whose UUID matches a title-specific UUID based on the input UUID using the unique ID of the current (caller) process. |
| (all other values) | Returns the account slot for the account whose UUID matches a title-specific UUID based on the input UUID using the given unique ID value. |


## ACTU:GenerateUuid

# Request

  Header: Cmd=0x000D, Param=1, Xlat=0
- Unique ID (see description)

# Response

  Header: Cmd=0x000D, Param=5, Xlat=0
- Result code
- [4 words] UUID

# Description
Generates a UUID. See UUIDs.

The following methods of UUID generation can be used with this command.

| Value of "Unique ID" parameter | Description |
|---|---|
| -1 (0xFFFFFFFF) | Generates a regular UUID. |
| -2 (0xFFFFFFFE) | Returns a title-specific UUID using the unique ID for the current (caller) process, based on a freshly generated regular UUID. |
| (all other values) | Returns a title-specific UUID using the given unique ID value, based on a freshly generated regular UUID. |


## ACTU:GetAccountDataBlock

# Request

  Header: Cmd=0x0006, Param=3, Xlat=2
- u8, Account slot (0xFE for default)
- Output buffer size
- Account data type
- mapped buffer descriptor ( bytes) + pointer word: Output buffer

# Response

  Header: Cmd=0x0006, Param=1, Xlat=2
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Output buffer

# Description
Returns information associated to the account specified by the account slot.

See DataBlocks for possible data types.


## ACTU:GetAsyncResult

# Request

  Header: Cmd=0x0007, Param=2, Xlat=2
- Output buffer size
- Async Request Type
- mapped buffer descriptor ( bytes) + pointer word: Output buffer pointer

# Response

  Header: Cmd=0x0007, Param=2, Xlat=2
- Result code
- Size of returned data
- mapped buffer descriptor ( bytes) + pointer word: Output buffer pointer

# Async Request Types

| Type | Corresponding command | Data size | Data format | Accessible with |
|---|---|---|---|---|
| 1 | InquireBindingToExistentServerAccount | 0x178 | InquireBindingToExistentServerAccountData | act:a |
| 2 | BindToExistentServerAccount | 0x4 | u32, ParentalConsentApprovalId | act:a |
| 3 | AcquireEula/AcquireEulaList | varies | AcquireEulaData/AcquireEulaListData | act:u, act:a |
| 4 | AcquireTimeZoneList | 0x1208 | AcquireTimeZoneListData | act:u, act:a |
| 5 | AcquireAccountInfo | 0x101 | 256-character ASCII email address + NULL termination | act:u, act:a |
| 6 | AcquireAccountIdByPrincipalId (multiple) | (0x10 + 1) * count (max count 100) | array of 16-character ASCII AccountId + NULL termination | act:u, act:a |
| 7 | AcquireAccountIdByPrincipalId (single) | 0x10 + 1 | 16-character ASCII AccountId + NULL termination | act:u, act:a |
| 8 | AcquirePrincipalIdByAccountId (multiple) | 0x4 * count (max count 100) | u32[count], PrincipalIds | act:u, act:a |
| 9 | AcquirePrincipalIdByAccountId (single) | 0x4 | u32, PrincipalId | act:u, act:a |
| 10 | ApproveByCreditCard | 0x4 | u32, ApprovalId | act:u, act:a |
| 11 | SendCoppaCodeMail | 0x107 | SendCoppaCodeMailData | act:u, act:a |
| 12 | AcquireMii | 0x60 * count (max count 100) | Mii CFLStoreData array corresponding to each PersistentId | act:u, act:a |
| 13 | AcquireAccountInfoRaw | 0xC00 + 1 | NULL-terminated raw ASCII account profile XML data | act:u, act:a |

# Description
Returns data returned from the account server for the specified async request.

# Possible Result Codes

| Result code | Reason |
|---|---|
| 0xE0A14CC8 | The input async request type does not correspond to the last async request sent with the respective command, or the input async request type is invalid. |
| 0xE0A14CCB | The input buffer is not large enough to store the output data. |
| 0xE0A14C6F | No async request was sent prior to using this command. |
| 0xE0A14CC9 | The input buffer was not given or is invalid. |


## ACTU:GetCachedIndependentServiceToken

# Request

  Header: Cmd=0x001C, Param=13, Xlat=2
- u8, Account slot
- [9 words] ASCII NULL-terminated client ID (max. 32 characters + NULL terminator)
- Cache duration in seconds
- bool, do parental controls check (unused)
- bool, get a non-process specific service token from the cache
- mapped buffer descriptor ( bytes) + pointer word: Output V1 independent service token buffer pointer

# Response

  Header: Cmd=0x001C, Param=1, Xlat=2
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Output V1 independent service token buffer pointer

# Description
Returns a V1 independent service token corresponding to the given account and client ID from an internal cache.

For a cached token to be considered valid for being returned by this command, it must have been acquired within the last Cache duration seconds.

It is not possible to retrieve cached V2 independent service tokens using this command.

See Independent Service Tokens for details.


## ACTU:GetCachedIndependentServiceTokenV2

# Request

  Header: Cmd=0x0022, Param=13, Xlat=2
- u8, Account slot
- [9 words] ASCII NULL-terminated client ID (max. 32 characters + NULL terminator)
- Cache duration in seconds
- bool, do parental controls check (unused)
- bool, get a non-process specific service token from the cache
- mapped buffer descriptor ( bytes) + pointer word: Output V2 independent service token buffer pointer

# Response

  Header: Cmd=0x0022, Param=1, Xlat=2
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Output V2 independent service token buffer pointer

# Description
Returns a V2 independent service token corresponding to the given account and client ID from an internal cache.

For a cached token to be considered valid for being returned by this command, it must have been acquired within the last Cache duration seconds.

It is not possible to retrieve cached V1 independent service tokens using this command.

See Independent Service Tokens for details.


## ACTU:GetCommonInfo

# Request

  Header: Cmd=0x0005, Param=2, Xlat=2
- Output buffer size
- Common data type
- mapped buffer descriptor ( bytes) + pointer word: Output buffer

# Response

  Header: Cmd=0x0005, Param=1, Xlat=2
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Output buffer

# Description
Returns common account information, not specific to any account.

See DataBlocks for possible data types.


## ACTU:GetErrorCode

# Request

  Header: Cmd=0x0002, Param=1, Xlat=0
- Input Result code

# Response

  Header: Cmd=0x0002, Param=2, Xlat=0
- Result code
- Support Error Code

# Description
Returns a support error code (022-XXXX) for the given Result code.

The returned value is an integer 22XXXX.


## ACTU:GetIndependentServiceToken

# Request

  Header: Cmd=0x0015, Param=0, Xlat=2
- mapped buffer descriptor ( bytes) + pointer word: Output independent service token buffer pointer

# Response

  Header: Cmd=0x0015, Param=1, Xlat=2
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Output independent service token buffer pointer

# Description
Returns the independent service token acquired using ACTU:AcquireIndependentServiceToken.

See Independent Service Tokens for details.


## ACTU:GetIndependentServiceTokenV2

# Request

  Header: Cmd=0x0021, Param=0, Xlat=2
- mapped buffer descriptor ( bytes) + pointer word: Output V2 independent service token buffer pointer

# Response

  Header: Cmd=0x0021, Param=1, Xlat=2
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Output V2 independent service token buffer pointer

# Description
Returns the V2 independent service token acquired using ACTU:AcquireIndependentServiceTokenV2.

See Independent Service Tokens for details.


## ACTU:GetLastResponseResult

# Request

  Header: Cmd=0x0003, Param=0, Xlat=0

# Response

  Header: Cmd=0x0003, Param=2, Xlat=0
- Result code
- Last response Result code

# Description
Returns the Result code for the last performed request.


## ACTU:GetMiiImage

# Request

  Header: Cmd=0x0008, Param=3, Xlat=2
- Output Mii image buffer size
- u8, Mii index
- u8, Account slot
- mapped buffer descriptor ( bytes) + pointer word: Output Mii image buffer pointer

# Response

  Header: Cmd=0x0008, Param=2, Xlat=2
- Result code
- Mii image size
- mapped buffer descriptor ( bytes) + pointer word: Output Mii image buffer pointer

# Description
Returns the Mii image for the given account slot.

The returned image data is 128x128 and in the TGA format.


## ACTU:GetNexServiceToken

# Request

  Header: Cmd=0x0013, Param=0, Xlat=2
- mapped buffer descriptor ( bytes) + pointer word: Output NEXServiceToken buffer

# Response

  Header: Cmd=0x0013, Param=1, Xlat=2
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Output NEXServiceToken buffer

# Description
Returns the NEX service token requested using ACTU:AcquireNexServiceToken.

# NEXServiceToken

| Offset | Size | Description |
|---|---|---|
| 0 | 0x200 + 1 | base64 NULL-terminated NEX token |
| 0x201 | 0x3 | padding |
| 0x204 | 0x40 + 1 | base64 NULL-terminated password |
| 0x245 | 0x3 | padding |
| 0x248 | 0x10 | ASCII NULL-terminated NEX server host |
| 0x258 | 0x2 | u16, NEX server port |
| 0x25A | 0x2 | padding |


## ACTU:GetTransferableId

# Request

  Header: Cmd=0x0011, Param=2, Xlat=0
- u8, salt value(?)
- u8, Account slot

# Response

  Header: Cmd=0x0011, Param=3, Xlat=0
- Result code
- [2 words] TransferableID

# Description
Returns a TransferableID for the given account and salt(?) value. The output value is based on the TransferableIDBase of the specified account (see DataBlock 0x6). Internally, a complicated XOR and shifting algorithm is used to scramble bits and generate the output value.

The TransferableIDBase used depends on the input account slot:

| Input Account slot | Used TransferableIDBase |
|---|---|
| -1 (0xFF) | Uses a common TransferableIDBase. |
| -2 (0xFE) | Uses the TransferableIDBase of the currently loaded account. |
| values 1-8 | Uses the TransferableIDBase of the specified account slot. |


## ACTU:GetUuid

# Request

  Header: Cmd=0x000E, Param=2, Xlat=0
- u8, Account slot
- u32, Unique ID (see description)

# Response

  Header: Cmd=0x000E, Param=5, Xlat=0
- Result code
- [4 words] UUID

# Description
Returns the UUID of the specified account. See UUIDs.

If the given account slot is 0xFF, the ACT module returns a common regular UUID.

Otherwise, the following methods of account UUID retrieval can be used with this command.

| Value of "Unique ID" parameter | Description |
|---|---|
| -1 (0xFFFFFFFF) | Returns a regular UUID for the account. |
| -2 (0xFFFFFFFE) | Returns a title-specific UUID using the unique ID for the current (caller) process, based on the regular UUID of the account. |
| (all other values) | Returns a title-specific UUID using the given unique ID value, based on the regular UUID of the account. |


## ACTU:Initialize

# Request

  Header: Cmd=0x0001, Param=2, Xlat=4
- SDK Version
- u32, Shared memory size (optional)
- process ID descriptor (0x20) + placeholder process ID word
- handle descriptor for copying 1 handle(s)
- Handle to shared memory (optional)

# Response

  Header: Cmd=0x0001, Param=1, Xlat=0
- Result code

# Description
Initializes the current session.

The process ID is used to obtain the Title ID and Remaster Version of the caller.

An optional block of extra memory can be shared with the act service. The caller must create a memory block and specify its size in this request. If used, the act service will map the memory block into its own address space and use it as an extra heap. This extra memory is required for certain commands.


## ACTU:InquireMailAddressAvailability

# Request

  Header: Cmd=0x001D, Param=0, Xlat=4
- handle descriptor for copying 1 handle(s)
- Completion event handle
- mapped buffer descriptor ( bytes) + pointer word: Input email address buffer pointer (max. 0x101, 256 characters + NULL terminator)

# Response

  Header: Cmd=0x001D, Param=1, Xlat=2
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Input email address buffer pointer

# Description
Requests a check for whether or not the given email address is available for creating a Nintendo Network ID.


## ACTU:Save

# Request

  Header: Cmd=0x0010, Param=0, Xlat=0

# Response

  Header: Cmd=0x0010, Param=1, Xlat=0
- Result code

# Description
Commits all pending changes to the ACT system save archive.


## ACTU:SetIsApplicationUpdateRequired

# Request

  Header: Cmd=0x000A, Param=1, Xlat=0
- bool, isRequired

# Response

  Header: Cmd=0x000A, Param=1, Xlat=0
- Result code

# Description
Sets the IsApplicationRequired field in the internal account manager. If true is passed in, this only works in debug mode (when Configuration Block 0x00130000 is set to 0x100).


## ACTU:SetNfsPassword

# Request

  Header: Cmd=0x0009, Param=6, Xlat=0
- u8, Account slot
- [5 words] ASCII NULL-terminated NFS (Nintendo Friends Server) password

# Response

  Header: Cmd=0x0009, Param=1, Xlat=0
- Result code

# Description
Sets the NFS (Nintendo Friends Server) password. The account slot must be 0xFE.
