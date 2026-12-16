# ACTA — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 52 command pages, 26207 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## Aliases / redirects

- ACTA:ReloadSaveData → ACTA:ReloadAndBlockSaveData
- ACTA:UpdateMii → ACTA:UpdateMiiData


## ACTA:AcquireAccountTokenEx

# Request

  Header: Cmd=0x041A, Param=7, Xlat=2
- u8, Account slot
- [5 words] ASCII NULL-terminated account password (maximum 17 characters + NULL termination)
- bool, use NULL as password (see description)
- handle descriptor for copying 1 handle(s)
- Completion event handle

# Response

  Header: Cmd=0x041A, Param=1, Xlat=0
- Result code

# Description
Requests a refresh of the account access token (used for certain requests).

If use NULL as password is set to true, a NULL pointer will be used internally instead of the password data, even when one is given. The account password cache will be used instead (if it is enabled) in this case.


## ACTA:AgreeEula

# Request

  Header: Cmd=0x041B, Param=5, Xlat=2
- u8, Account slot
- [2 words] EulaInfo
- [2 words] s64, agreement timestamp
- handle descriptor for copying 1 handle(s)
- Completion event handle

# Response

  Header: Cmd=0x041B, Param=1, Xlat=0
- Result code

# Description
Submits EULA agreement information to the account server for the specified account.


## ACTA:ApproveByCreditCard

# Request

  Header: Cmd=0x0428, Param=1, Xlat=4
- u8, Account slot
- handle descriptor for copying 1 handle(s)
- Completion event handle
- static buffer descriptor (id 0) + pointer word: CreditCardInfo

# Response

  Header: Cmd=0x0429, Param=1, Xlat=0
- Result code

# Description
Requests COPPA parental consent using the given credit card information. The account slot must be 0xFE. Therefore, this command can only be used with the currently loaded account.

# CreditCardInfo

| Offset | Size | Description |
|---|---|---|
| 0x0 | 0x1 | u8, CardType |
| 0x1 | 0x10 + 1 | NULL-terminated 16-character ASCII CardNumber |
| 0x12 | 0x3 + 1 | NULL-terminated 3-character ASCII SecurityCode |
| 0x16 | 0x1 | u8, ExpirationMonth |
| 0x17 | 0x1 | u8, ExpirationYear |
| 0x18 | 0x7 | NULL-terminated 6-character ASCII PostalCode |
| 0x1F | 0x100 + 0x1 | NULL-terminated 256-character ASCII Email |


## ACTA:BindToExistentServerAccount

# Request

  Header: Cmd=0x0416, Param=11, Xlat=4
- u8, Account slot
- [5 words] ASCII NULL-terminated AccountId (max. 16 characters + NULL termination)
- [5 words] ASCII NULL-terminated account password (maximum 17 characters + NULL termination)
- handle descriptor for copying 1 handle(s)
- Completion event handle
- mapped buffer descriptor ( bytes) + pointer word: Input email address buffer (max. 256 characters + NULL termination)

# Response

  Header: Cmd=0x0416, Param=1, Xlat=2
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Input email address buffer

# Description
Logs in and links an existing Nintendo Network ID.


## ACTA:BindToNewServerAccount

# Request

  Header: Cmd=0x0415, Param=59, Xlat=4
- u8, Account slot
- [5 words] ASCII NULL-terminated AccountId (max. 16 characters + NULL termination)
- [5 words] ASCII NULL-terminated account password (maximum 17 characters + NULL termination)
- bool, IsParentEmail
- bool, MarketingFlag
- [2 words] s64, Birthdate Timestamp
- u8, Gender (0: F, 1: M)
- u32, region (from Region manifest)
- [36 words] Timezone
- [2 words] EulaInfo
- [2 words] s64, ParentalConsentTimestamp
- u32, ParentalConsentId
- bool, OffDeviceFlag
- handle descriptor for copying 1 handle(s)
- Completion event handle
- mapped buffer descriptor ( bytes) + pointer word: Input email address buffer (max. 256 characters + NULL termination)

# Response

  Header: Cmd=0x0415, Param=1, Xlat=2
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Input email address buffer (max. 256 characters + NULL termination)

# Description
Creates and links a new Nintendo Network ID.


## ACTA:CancelTransfer

# Request

  Header: Cmd=0x0433, Param=1, Xlat=2
- u8, Account slot
- handle descriptor for copying 1 handle(s)
- Completion event handle

# Response

  Header: Cmd=0x0433, Param=1, Xlat=0
- Result code

# Description
Cancels a reserved Nintendo Network ID transfer that was previously initialized with ACTA:ReserveTransfer. The account slot must be 0xFE. Therefore, this command can only be used with the currently loaded account.


## ACTA:CommitConsoleAccount

# Request

  Header: Cmd=0x0403, Param=1, Xlat=0
- u8, Account slot

# Response

  Header: Cmd=0x0403, Param=1, Xlat=0
- Result code

# Description
Sets the IsCommitted field to true in the internal data (BlkID 0x1A) for the specified account.


## ACTA:CompleteTransfer

# Request

  Header: Cmd=0x042C, Param=1, Xlat=2
- u8, Account slot
- handle descriptor for copying 1 handle(s)
- Completion event handle

# Response

  Header: Cmd=0x042C, Param=1, Xlat=0
- Result code

# Description
Finalizes a Nintendo Network ID account transfer to a target system specified in ACTA:ReserveTransfer.


## ACTA:CreateConsoleAccount

# Request

  Header: Cmd=0x0402, Param=0, Xlat=0

# Response

  Header: Cmd=0x0402, Param=1, Xlat=0
- Result code

# Description
Creates a new local account.


## ACTA:DeleteAccountDeviceAssociation

# Request

  Header: Cmd=0x0432, Param=1, Xlat=2
- u8, Account slot
- handle descriptor for copying 1 handle(s)
- Completion event handle

# Response

  Header: Cmd=0x0432, Param=1, Xlat=0
- Result code

# Description
Deletes the account-device association for the account. The account slot must be 0xFE. Therefore, this command can only be used with the currently loaded account.

Unlike ACTA:InactivateAccountDeviceAssociation, this will not affect the IsServerAccountDeleted (BlkID 0x24) field in the account data.

This only works in debug mode (when Configuration Block 0x00130000 is set to 0x100).


## ACTA:DeleteConsoleAccount

# Request

  Header: Cmd=0x0405, Param=1, Xlat=0
- u8, Account slot

# Response

  Header: Cmd=0x0405, Param=1, Xlat=0
- Result code

# Description
Deletes the account data for the specified account slot. It is not possible to delete the default account data using this command, error 0xC8A14D9D is returned when this is attempted.


## ACTA:DeleteDeviceAssociation

# Request

  Header: Cmd=0x0431, Param=1, Xlat=2
- u8, Account slot
- handle descriptor for copying 1 handle(s)
- Completion event handle

# Response

  Header: Cmd=0x0431, Param=1, Xlat=0
- Result code

# Description
Deletes the device association for the account. The account slot must be 0xFE. Therefore, this command can only be used with the currently loaded account.

This only works in debug mode (when Configuration Block 0x00130000 is set to 0x100).


## ACTA:DeleteServerAccount

# Request

  Header: Cmd=0x0418, Param=1, Xlat=2
- u8, Account slot
- handle descriptor for copying 1 handle(s)
- Completion event handle

# Response

  Header: Cmd=0x0418, Param=1, Xlat=0
- Result code

# Description
Deletes the Nintendo Network ID (on the server-side) for the given account slot.

This also sets the IsServerAccountDeleted (BlkID 0x24) field in the account data to true.


## ACTA:EnableAccountPasswordCache

# Request

  Header: Cmd=0x0408, Param=2, Xlat=0
- u8, Account slot
- bool, enabled

# Response

  Header: Cmd=0x0408, Param=1, Xlat=0
- Result code

# Description
Enables or disables the account password cache for an account.

The account slot must be 0xFE. Therefore, it is only possible to control the password cache for the currently loaded account.

Enabling the password cache will internally copy the AccountPasswordInput field (which can be set using ACTA:SetAccountPasswordInput) to the AccountPasswordCache field of the account data.

Disabling the password cache will clear the AccountPasswordCache field of the account data.

When the account password cache is enabled, entering the password is not required to load the account.


## ACTA:GetSupportContext

# Request

  Header: Cmd=0x040B, Param=1, Xlat=0
- u8, Account slot

# Response

  Header: Cmd=0x0409, Param=9, Xlat=0
- Result code
- [8 words] Support Context

# Description
Creates a structure used in the Nintendo Network ID Settings application to contact support. The account slot must be 0xFE. Therefore, it is only possible to create a support context for the currently loaded account.

# SupportContext

| Offset | Size | Description |
|---|---|---|
| 0x0 | 0x10 + 1 | ASCII NULL-terminated AccountId (Nintendo Network ID username) (max. 16 characters + NULL termination) |
| 0x11 | 0x3 | padding |
| 0x14 | 0x4 | u32, SerialNumber (only the digits) |
| 0x18 | 0x4 | u32, PrincipalId |
| 0x1C | 0x2 | u16, RandomNumber (based on PrincipalId and SerialNumber) |
| 0x1E | 0x2 | padding |


## ACTA:InactivateAccountDeviceAssociation

# Request

  Header: Cmd=0x042D, Param=1, Xlat=2
- u8, Account slot
- handle descriptor for copying 1 handle(s)
- Completion event handle

# Response

  Header: Cmd=0x042D, Param=1, Xlat=0
- Result code

# Description
Inactivates the account-device association for the account. In other words, this deletes the Nintendo Network ID associated with the account slot. The account slot must be 0xFE. Therefore, this command can only be used with the currently loaded account.

This also sets the IsServerAccountDeleted (BlkID 0x24) field in the account data to true.


## ACTA:InactivateDeviceAssociation

# Request

  Header: Cmd=0x0422, Param=1, Xlat=2
- u8, Account slot
- handle descriptor for copying 1 handle(s)
- Completion event handle

# Response

  Header: Cmd=0x0422, Param=1, Xlat=0
- Result code

# Description
Inactivates the device association for the account. The account slot must be 0xFE. Therefore, this command can only be used with the currently loaded account.


## ACTA:InquireAccountIdAvailability

# Request

  Header: Cmd=0x0414, Param=6, Xlat=2
- u8, Account slot
- [5 words] ASCII NULL-terminated AccountId to check for (max. 16 characters + NULL termination)
- handle descriptor for copying 1 handle(s)
- Completion event handle

# Response

  Header: Cmd=0x0414, Param=1, Xlat=0
- Result code

# Description
Checks whether or not the given AccountId (Nintendo Network ID username) is available.


## ACTA:InquireBindingToExistentServerAccount

# Request

  Header: Cmd=0x0417, Param=11, Xlat=4
- u8, Account slot
- [5 words] ASCII NULL-terminated AccountId (max. 16 characters + NULL termination)
- [5 words] ASCII NULL-terminated account password (maximum 17 characters + NULL termination)
- handle descriptor for copying 1 handle(s)
- Completion event handle
- mapped buffer descriptor ( bytes) + pointer word: Input email address buffer (max. 256 characters + NULL termination)

# Response

  Header: Cmd=0x0417, Param=1, Xlat=2
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Input email address buffer

# Description
Requests information about the device linked to the account specified by the given credentials.


## ACTA:InvalidateAccountToken

# Request

  Header: Cmd=0x041D, Param=2, Xlat=0
- u32, invalidation action bit field (see description)
- u8, Account slot

# Response

  Header: Cmd=0x041D, Param=1, Xlat=0
- Result code

# Description
Resets the account access token (used for certain requests) for the account. The account slot must be 0xFE. Therefore, this command can only be used to invalidate the account access token for the currently loaded account.

The following invalidation actions are supported using this command:

| Bit | Action |
|---|---|
| 0 | Clears the access token and resets its expiry date. |
| 1 | Clears the refresh token. |


## ACTA:LoadConsoleAccount

# Request

  Header: Cmd=0x0406, Param=9, Xlat=0
- u8, Account slot
- bool, do password check
- [5 words] ASCII NULL-terminated account password (maximum 17 characters + NULL termination)
- bool, use NULL password
- bool, do not save changes(?)

# Response

  Header: Cmd=0x0406, Param=1, Xlat=0
- Result code

# Description
Loads the specified account.

If do password check is set to true, the input password will be compared using the internal password hash. If the given password is invalid, or if a password isn't provided (that includes the case of use NULL passwor being true) and the account password cache isn't enabled for this account, error code 0xC8A14F2B is returned.

If use NULL password is set to true, the password passed to the internal handler will be NULL, even if a password was given.

If do not save changes(?) is set to true, all of the code related to password and account slot existence checks is run, but no changes are saved. (maybe a dry run?)


## ACTA:ReissueAccountPassword

# Request

  Header: Cmd=0x041F, Param=1, Xlat=2
- u8, Account slot
- handle descriptor for copying 1 handle(s)
- Completion event handle

# Response

  Header: Cmd=0x041F, Param=1, Xlat=0
- Result code

# Description
Requests the issuing of a temporary password (valid for 24 hours) via an email sent to the account's mail address. The account slot must be 0xFE. Therefore, this command can only be used with the currently loaded account.


## ACTA:ReloadAndBlockSaveData

# Request

  Header: Cmd=0x0434, Param=0, Xlat=3
- handle descriptor for copying 2 handle(s)
- System save unload finished event handle
- Remount system save event handle

# Response

  Header: Cmd=0x0434, Param=1, Xlat=0
- Result code

# Description
This command does the following, in order:

1. Pending HTTP requests are canceled.

2. Pending system save data changes are saved and committed.

3. ACT system save data is unmounted (unloaded).

4. The System save unload finished event handle is signaled, notifying the caller process.

5. ACT then waits on the Remount system save event handle to be signaled by the caller process.

6. ACT system save data is mounted (loaded).

7. Further changes to the system save data are blocked (though, this can be bypassed by letting the system enter sleep mode, then letting it exit sleep mode)


## ACTA:ReplaceAccountId

# Request

  Header: Cmd=0x040A, Param=1, Xlat=0
- u8, Account slot

# Response

  Header: Cmd=0x040A, Param=1, Xlat=0
- Result code

# Description
Replaces the value of AccountId field with the value in the AssignedAccountId field in the account data (see DataBlocks 0x8 and 0x15. The account slot must be 0xFE. Therefore, this command will only perform the replacement for the currently loaded account.


## ACTA:ReserveServerAccountDeletion

# Request

  Header: Cmd=0x0435, Param=1, Xlat=2
- u8, Account slot
- handle descriptor for copying 1 handle(s)
- Completion event handle

# Response

  Header: Cmd=0x0435, Param=1, Xlat=0
- Result code

# Description
Initializes the server-side deletion of the account. (This will result in the Nintendo Network ID being deleted.)

The account slot must be 0xFE. Therefore, this command can only be used with the currently loaded account.

This also sets the IsServerAccountDeleted (BlkID 0x24) field in the account data to true.


## ACTA:ReserveTransfer

# Request

  Header: Cmd=0x042B, Param=7, Xlat=4
- u8, Account slot
- [5 words] DeviceInfo of target console
- Input operator buffer size
- handle descriptor for copying 1 handle(s)
- Completion event handle
- mapped buffer descriptor ( bytes) + pointer word: Input operator buffer (ASCII, max. 256 characters)

# Response

  Header: Cmd=0x042B, Param=1, Xlat=2
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Input operator buffer

# Description
Initializes a Nintendo Network ID account transfer to a new device. The account slot must be 0xFE. Therefore, this command can only be used with the currently loaded account.

# DeviceInfo

| Offset | Size | Description |
|---|---|---|
| 0x0 | 0x4 | DeviceId |
| 0x4 | 0xF + 1 | ASCII SerialNumber (max. 15 characters) + NULL termination |


## ACTA:SendConfirmationMail

# Request

  Header: Cmd=0x0425, Param=1, Xlat=2
- u8, Account slot
- handle descriptor for copying 1 handle(s)
- Completion event handle

# Response

  Header: Cmd=0x0425, Param=1, Xlat=0
- Result code

# Description
Requests the the email address confirmation mail to be resent for the account. The account slot must be 0xFE. Therefore, this command can only be used with the currently loaded account.


## ACTA:SendConfirmationMailForPin

# Request

  Header: Cmd=0x0426, Param=1, Xlat=4
- u8, Account slot
- handle descriptor for copying 1 handle(s)
- Completion event handle
- mapped buffer descriptor ( bytes) + pointer word: Input parental email address buffer (max. 256 characters + NULL termination)

# Response

  Header: Cmd=0x0426, Param=1, Xlat=2
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Input parental email address buffer

# Description
Registers the given parental email address to be used in case parentral controls have to be reset due to a forgotten PIN. The account slot must be 0xFE. Therefore, this command can only be used with the currently loaded account.


## ACTA:SendCoppaCodeMail

# Request

  Header: Cmd=0x0429, Param=2, Xlat=2
- u8, Account slot
- u32, PrincipalId
- handle descriptor for copying 1 handle(s)
- Completion event handle

# Response

  Header: Cmd=0x0429, Param=1, Xlat=0
- Result code

# Description
Requests a COPPA code for the account. The account slot must be 0xFE. Therefore, this command can only be used with the currently loaded account.


## ACTA:SendMasterKeyMailForPin

# Request

  Header: Cmd=0x0427, Param=2, Xlat=4
- u8, Account slot
- u32, master key as integer
- handle descriptor for copying 1 handle(s)
- Completion event handle
- mapped buffer descriptor ( bytes) + pointer word: Input parental email address buffer (max. 256 characters + NULL termination)

# Response

  Header: Cmd=0x0427, Param=1, Xlat=2
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Input parental email address buffer

# Description
Sends the parental controls resetting master key to the given parental email address. The account slot must be 0xFE. Therefore, this command can only be used with the currently loaded account.


## ACTA:SendPostingApprovalMail

# Request

  Header: Cmd=0x0424, Param=1, Xlat=4
- u8, Account slot
- handle descriptor for copying 1 handle(s)
- Completion event handle
- mapped buffer descriptor ( bytes) + pointer word: Input parental email address buffer (max. 256 characters + NULL termination)

# Response

  Header: Cmd=0x0424, Param=1, Xlat=2
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Input parental email address buffer

# Description
Requests parental approval by sending an email to the specified parental email address (likely COPPA related?)


## ACTA:SetAccountPasswordInput

# Request

  Header: Cmd=0x0420, Param=6, Xlat=0
- u8, Account slot
- [5 words] ASCII NULL-terminated account password (maximum 17 characters + NULL termination)

# Response

  Header: Cmd=0x0420, Param=1, Xlat=0
- Result code

# Description
Sets the account password input for the given account. This value is only stored in memory and not in the save data. It is possible to update the cached password by first using this command and then ACTA:EnableAccountPasswordCache.

The account slot must be 0xFE. Therefore, this command can only be used with the currently loaded account.


## ACTA:SetDefaultAccount

# Request

  Header: Cmd=0x0409, Param=1, Xlat=0
- u8, Account slot

# Response

  Header: Cmd=0x0409, Param=1, Xlat=0
- Result code

# Description
Sets the default account to the account in the specified slot. Using account slot 0xFE will set the currently loaded account as the default account.


## ACTA:SetDefaultHostServerSettings

# Request

  Header: Cmd=0x040D, Param=3, Xlat=0
- u8, NNAS Server Type
- u8, NFS Server Type
- u8, NFS Server Number

# Response

  Header: Cmd=0x040D, Param=1, Xlat=0
- Result code

# Description
Updates the default server environment settings, which will be used whenever a new account is created.

This will also update Configuration block 0x150002 with the NFS Type and Number.

See Server Types for more information.


## ACTA:SetDefaultHostServerSettingsStr

# Request

  Header: Cmd=0x040F, Param=10, Xlat=0
- [9 words] ASCII NULL-terminated NNAS Subdomain (max. 32 characters + NULL termination)
- ASCII NULL-terminated NFS Type Letter + Number (2 characters + NULL termination)

# Response

  Header: Cmd=0x040F, Param=1, Xlat=0
- Result code

# Description
This is another variant of ACTA:SetDefaultHostServerSettings, but using strings instead of the predefined values. The given values are also not checked against the predefined values. Therefore, it is possible to use custom values.


## ACTA:SetHostServerSettings

# Request

  Header: Cmd=0x040C, Param=4, Xlat=0
- u8, NNAS Server Type
- u8, NFS Server Type
- u8, NFS Server Number
- u8, Account slot

# Response

  Header: Cmd=0x040C, Param=1, Xlat=0
- Result code

# Description
Updates the server environment settings for the specified account.

This will also update Configuration block 0x150002 with the NFS Type and Number.

See Server Types for more information.


## ACTA:SetHostServerSettingsStr

# Request

  Header: Cmd=0x040E, Param=11, Xlat=0
- [9 words] ASCII NULL-terminated NNAS Subdomain (max. 32 characters + NULL termination)
- ASCII NULL-terminated NFS Type Letter + Number (2 characters + NULL termination)
- u8, Account slot

# Response

  Header: Cmd=0x040E, Param=1, Xlat=0
- Result code

# Description
This is another variant of ACTA:SetHostServerSettings, but using strings instead of the predefined values. The given values are also not checked against the predefined values. Therefore, it is possible to use custom values.

This will also update Configuration block 0x150002 with the given NFS Type and Number string.


## ACTA:SetIsMiiUpdated

# Request

  Header: Cmd=0x042A, Param=2, Xlat=0
- u8, Account slot
- bool, RequiresMiiUpdate (IsDirty)

# Response

  Header: Cmd=0x042A, Param=1, Xlat=0
- Result code

# Description
Sets a flag in the specified account's data that determines whether or not it is necessary to upload the Mii data to the account server.


## ACTA:SetNetworkTime

# Request

  Header: Cmd=0x042E, Param=2, Xlat=0
- [2 words] s64, Custom server time timestamp

# Response

  Header: Cmd=0x042F, Param=1, Xlat=0
- Result code

# Description
Sets the internal network time field. Usually, this is obtained from the X-Nintendo-Date header in HTTP responses from the account server.

The timestamp format is milliseconds elapsed since 01.01.2000 00:00:00 UTC.

Using this command will affect the Difference between server time and UTC device time (in nanoseconds) field (BlkID 0x4).

This only works in debug mode (when Configuration Block 0x00130000 is set to 0x100).


## ACTA:SetPersistentIdHead

# Request

  Header: Cmd=0x0410, Param=1, Xlat=0
- u32, PersistentIdHead

# Response

  Header: Cmd=0x0410, Param=1, Xlat=0
- Result code

# Description
Sets the internal value used as a base for getting new PersistentIds.

This command will only execute in debug mode (when Configuration Block 0x00130000 is set to 0x100).


## ACTA:SetTransferableIdCounter

# Request

  Header: Cmd=0x0411, Param=1, Xlat=0
- u16, TransferableIdCounter

# Response

  Header: Cmd=0x0411, Param=1, Xlat=0
- Result code

# Description
Sets the internal value used as a base for getting new TransferableIds.

This command will only execute in debug mode (when Configuration Block 0x00130000 is set to 0x100).


## ACTA:SwapAccounts

# Request

  Header: Cmd=0x0401, Param=2, Xlat=0
- u8, Account slot 1
- u8, Account slot 2

# Response

  Header: Cmd=0x0401, Param=1, Xlat=0
- Result code

# Description
Swaps the account data for the two given accounts. In other words, account slot 2 becomes account slot 1, and account slot 1 becomes account slot 2.


## ACTA:SyncAccountInfo

# Request

  Header: Cmd=0x041C, Param=1, Xlat=2
- u8, Account slot
- handle descriptor for copying 1 handle(s)
- Completion event handle

# Response

  Header: Cmd=0x041C, Param=1, Xlat=0
- Result code

# Description
Reloads account information from the account server for the specified account.


## ACTA:UnbindServerAccount

# Request

  Header: Cmd=0x0404, Param=2, Xlat=0
- u8, Account slot
- bool, clear completely

# Response

  Header: Cmd=0x0404, Param=1, Xlat=0
- Result code

# Description
Clears the account data (but does not delete the data) for the given account slot. If clear completely is set to true, the AssignedAccountId and AssignedPrincipalId field is cleared as well.


## ACTA:UnloadConsoleAccount

# Request

  Header: Cmd=0x0407, Param=0, Xlat=0

# Response

  Header: Cmd=0x0407, Param=1, Xlat=0
- Result code

# Description
Unloads the currently loaded account.


## ACTA:UpdateAccountInfo

# Request

  Header: Cmd=0x042F, Param=2, Xlat=4
- u8, Account slot
- Input XML data buffer size (max. 0x800)
- handle descriptor for copying 1 handle(s)
- Completion event handle
- mapped buffer descriptor ( bytes) + pointer word: Input XML data buffer

# Response

  Header: Cmd=0x042F, Param=1, Xlat=2
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Input XML data buffer

# Description
Sends the given raw XML account info to the account server. In the official Nintendo Network ID Settings application, the following is one of the templates used for this command:

    <gender>%c</gender>
    <region>%u</region>
    <tz_name>%s</tz_name>

The account slot must be 0xFE. Therefore, this command can only be used with the currently loaded account.


## ACTA:UpdateAccountMailAddress

# Request

  Header: Cmd=0x0430, Param=1, Xlat=4
- u8, Account slot
- handle descriptor for copying 1 handle(s)
- Completion event handle
- mapped buffer descriptor ( bytes) + pointer word: Input email address buffer (max. 256 characters + NULL termination)

# Response

  Header: Cmd=0x0430, Param=1, Xlat=2
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Input email address buffer

# Description
Updates the email address of the account. The account slot must be 0xFE. Therefore, this command can only be used with the currently loaded account.


## ACTA:UpdateAccountPassword

# Request

  Header: Cmd=0x041E, Param=6, Xlat=2
- u8, Account slot
- [5 words] ASCII NULL-terminated new account password (maximum 17 characters + NULL termination)
- handle descriptor for copying 1 handle(s)
- Completion event handle

# Response

  Header: Cmd=0x041E, Param=1, Xlat=0
- Result code

# Description
Requests a password change for the account. The account slot must be 0xFE. Therefore, this command can only be used with the currently loaded account.


## ACTA:UpdateMiiData

# Request

  Header: Cmd=0x0412, Param=31, Xlat=0
- u8, Account slot
- [24 words] Mii CFLStoreData
- [6 words] 10-character UTF-16 Mii name (10 characters + NULL termination)

# Response

  Header: Cmd=0x0412, Param=1, Xlat=0
- Result code

# Description
Updates the Mii data for the given account.


## ACTA:UpdateMiiImage

# Request

  Header: Cmd=0x0413, Param=3, Xlat=2
- u8, Account slot
- u8, Mii Image Type
- Input Mii Image buffer size
- mapped buffer descriptor ( bytes) + pointer word: Input Mii Image buffer

# Response

  Header: Cmd=0x0413, Param=1, Xlat=2
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Input Mii Image buffer

# Description
Updates one of the 9 different Mii Images for the given account. The image data should be in the TGA format.


## ACTA:UploadMii

# Request

  Header: Cmd=0x0421, Param=1, Xlat=2
- u8, Account slot
- handle descriptor for copying 1 handle(s)
- Completion event handle

# Response

  Header: Cmd=0x0421, Param=1, Xlat=0
- Result code

# Description
Uploads the Mii of the account to the account server. The account slot must be 0xFE. Therefore, this command will only upload the Mii for the currently active account.


## ACTA:ValidateMailAddress

# Request

  Header: Cmd=0x0423, Param=2, Xlat=2
- u8, Account slot
- Confirmation code
- handle descriptor for copying 1 handle(s)
- Completion event handle

# Response

  Header: Cmd=0x0423, Param=1, Xlat=0
- Result code

# Description
Validates the email address for the account using the code received via email. The account slot must be 0xFE. Therefore, this command can only be used with the currently loaded account.
