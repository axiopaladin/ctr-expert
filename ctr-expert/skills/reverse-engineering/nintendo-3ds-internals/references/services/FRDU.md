# FRDU — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 54 command pages, 27186 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## Aliases / redirects

- FRDU:DecodeLocalFriendCode → FRDU:UnscrambleLocalFriendCode
- FRDU:GetPassword → FRDU:GetMyPassword
- FRDU:SetCurrentlyPlayingText → FRDU:UpdateGameModeDescription


## FRDU:AddFriendWithApproach

# Request

  Header: Cmd=0x0034, Param=1, Xlat=6
- ? (unused)
- handle descriptor for copying 1 handle(s)
- Completion handle
- static buffer descriptor (id 3) + pointer word: Input encrypted ApproachContext payload buffer
- static buffer descriptor (id 4) + pointer word: ? (unused, max. 0x600)

# Response

  Header: Cmd=0x0034, Param=1, Xlat=0
- Result code

# Description
Decrypts the given encrypted ApproachContext payload, adds the target console locally, and then schedules an internal task to register the friend using the friends server. The approach context must contain a valid Mii (otherwise, error 0xE0E0C4E9). The console (of the caller) must not have IsShowPlayedMode set (otherwise, 0xD8A0C4FA), and must have a valid personal mii (otherwise, 0xD8A0C4F8). The first u8 value of the payload must not be zero (otherwise, 0xE0E0C4E9). 

If adding the friend locally succeeds but registering the friend online fails, result code 0xC4E1 is returned (registering the friend online will be reattempted the next time the console goes online).


## FRDU:AllowHalfAwake

# Request

  Header: Cmd=0x002F, Param=1, Xlat=0
- bool, allow half-awake

# Response

  Header: Cmd=0x002F, Param=1, Xlat=0
- Result code

# Description
Configures the current client session to allow processing of internal friend-services tasks during sleep mode.


## FRDU:AttachToEventNotification

# Request

  Header: Cmd=0x0020, Param=0, Xlat=2
- handle descriptor for copying 1 handle(s)
- Notification event handle

# Response

  Header: Cmd=0x0020, Param=1, Xlat=0
- Result code

# Description
Sets the internal event handle that is signaled for various Notification Events.

The handle is only used for the current service session.


## FRDU:DecryptApproachContext

# Request

  Header: Cmd=0x0035, Param=2, Xlat=2
- bool, mask non-ASCII characters
- u8, The caller's Mii Mii character set
- static buffer descriptor (id 3) + pointer word: Input encrypted ApproachContext payload buffer

# Request Static Buffers

The handler expects 0x100 bytes of static buffer data after the beginning of the command buffer:

- static buffer descriptor (id 0) + pointer word: Output decrypted ApproachContext payload buffer

# Response

  Header: Cmd=0x0035, Param=1, Xlat=2
- Result code
- static buffer descriptor (id 0) + pointer word: Output decrypted ApproachContext payload buffer

# Description
Completely decrypts the given encrypted ApproachContext payload into a decrypted (and slightly different) form. See FRDU:GetMyApproachContext for details about the encryption.


## FRDU:DetectNatProperties

# Request

  Header: Cmd=0x002C, Param=0, Xlat=2
- handle descriptor for copying 1 handle(s)
- Completion handle

# Response

  Header: Cmd=0x002C, Param=1, Xlat=0
- Result code

# Description
Starts an internal task to detect the NAT properties of the current internet connection.

Once the completion handle has been signaled, the client can use FRDU:GetNatProperties to retrieve the properties.


## FRDU:FriendCodeToPrincipalId

# Request

  Header: Cmd=0x0025, Param=2, Xlat=0
- [2 words] u64, Friend code

# Response

  Header: Cmd=0x0025, Param=2, Xlat=0
- Result code
- Principal ID

# Description
Converts a Friend Code back to a Principal ID. The friend code is verified first using the internal handler for FRDU:IsValidFriendCode before extracting the Principal ID from it.

Beside the validation part, this is effectively the same as (u32)(friend_code & 0xFFFFFFFF).


## FRDU:GetEventNotification

# Request

  Header: Cmd=0x0022, Param=1, Xlat=0
- Count

# Request Static Buffers

- static buffer descriptor (id 0) + pointer word: Output EventNotification buffer

# Response

  Header: Cmd=0x0022, Param=3, Xlat=2
- Result code
- bool, overflow (see description)
- u32, Number of read entries
- static buffer descriptor (id 0) + pointer word: Output EventNotification buffer

# Description
Retrieves EventNotification entries (See Notification Events for details).

The overflow bool in the response returns whether or not the internal notification list has flowed past 128 entries (the maximum internal amount). In case of overflow, the offset of the last retrieved entry is subtracted by 128 so further processing can continue normally. This occurs when the client doesn't retrieve the notifications in time.

Internally, this command advances the offset of the last retrieved entry by Count or the amount of remaining entries, whichever is smaller.


## FRDU:GetExtendedNatProperties

# Request

  Header: Cmd=0x0036, Param=0, Xlat=0

# Response

  Header: Cmd=0x0036, Param=4, Xlat=0
- Result code
- NAT Mapping Type
- NAT Filtering Type
- NAT Mapping Port Increment

# Description
Same as FRDU:GetNatProperties, but this command also returns the NAT Mapping Port Increment.


## FRDU:GetFriendAttributeFlags

# Request

  Header: Cmd=0x0017, Param=1, Xlat=2
- Count
- static buffer descriptor (id 0) + pointer word: Input FriendKey buffer

# Request Static Buffers

The handler expects 0x100 bytes of static buffer data after the beginning of the command buffer:

- static buffer descriptor (id 0) + pointer word: Output Attribute flags buffer

# Response

  Header: Cmd=0x0017, Param=1, Xlat=2
- Result code
- static buffer descriptor (id 0) + pointer word: Output Attribute flags buffer

# Description
Gets Attribute flags for the input friend keys. If an input friend key was not found in the friends list, an internal default placeholder friend entry will be used instead. Since the relationship type for the default entry is 2 (Not Found), the attributes for such cases will be 0.


## FRDU:GetFriendComment

# Request

  Header: Cmd=0x0031, Param=2, Xlat=2
- Number of UTF-16 characters the output friend comment buffer can fit (maximum 0xC00, corresponding to a total max buffer size of 0x1800) (Count * 17)
- Count
- static buffer descriptor (id 0) + pointer word: Input FriendKey buffer

# Request Static Buffers

The handler expects 0x100 bytes of static buffer data after the beginning of the command buffer:

- static buffer descriptor (id 0) + pointer word: Pointer to output UTF-16 friend comments (16 characters + null termination each)

# Response

  Header: Cmd=0x0031, Param=1, Xlat=2
- Result code
- static buffer descriptor (id 0) + pointer word: Pointer to output UTF-16 friend comments

# Description
Returns the friend comment (personal message) set in the friends list for the specified friend keys. If an input friend key was not found in the friends list, an internal default placeholder friend entry will be used to populate the data.


## FRDU:GetFriendFavoriteGame

# Request

  Header: Cmd=0x0019, Param=1, Xlat=2
- Count
- static buffer descriptor (id 0) + pointer word: Input FriendKey buffer

# Request Static Buffers

The handler expects 0x100 bytes of static buffer data after the beginning of the command buffer:

- static buffer descriptor (id 0) + pointer word: Output GameKey buffer

# Response

  Header: Cmd=0x0019, Param=1, Xlat=2
- Result code
- static buffer descriptor (id 0) + pointer word: Output GameKey buffer

# Description
Gets the favorite game's GameKey for the input friend keys. If an input friend key was not found in the friends list, an internal default placeholder friend entry will be used to populate the data.


## FRDU:GetFriendInfo

# Request

  Header: Cmd=0x001A, Param=3, Xlat=4
- Count
- bool, Mask non-ASCII characters (see description)
- bool, Profanity Flag
- static buffer descriptor (id 0) + pointer word: Input FriendKey buffer
- mapped buffer descriptor ( bytes) + pointer word: Output FriendInfo buffer

# Response

  Header: Cmd=0x001A, Param=1, Xlat=2
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Output FriendInfo buffer

# Description
Gets FriendInfo structures for the input friend keys. If an input friend key was not found in the friends list, an internal default placeholder friend entry will be used to populate the data.

If Mask non-ASCII characters is set to true and the system character set does not match that of the friend's Mii, the friends module will replace any non-ASCII character in the screen name of the FriendInfo structure with a question mark.

If Profanity Flag is set to true and is also set in the internal Mii object, the screen name in the FriendInfo structure is replaced with question marks: ??????????.


## FRDU:GetFriendKeyList

# Request

  Header: Cmd=0x0011, Param=2, Xlat=0
- Offset
- Count (max. number of entries to get)

# Request Static Buffers

The handler expects 0x100 bytes of static buffer data after the beginning of the command buffer:

- static buffer descriptor (id 0) + pointer word: Pointer to output FriendKey structures (max. 0x800 / 0x10 in size)

# Response

  Header: Cmd=0x0011, Param=2, Xlat=2
- Result code
- Number of read entries
- static buffer descriptor (id 0) + pointer word: Pointer to output FriendKey structures

# Description
Returns FriendKey structures for all or part of the console's friend list.


## FRDU:GetFriendMii

# Request

  Header: Cmd=0x0014, Param=1, Xlat=4
- Count
- static buffer descriptor (id 0) + pointer word: Input FriendKey buffer
- mapped buffer descriptor ( bytes) + pointer word: Output Mii data buffer

# Response

  Header: Cmd=0x0014, Param=1, Xlat=2
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Output Mii data buffer

# Description
Gets the Mii data for the specified friend keys. If an input friend key was not found in the friends list, an internal default placeholder friend entry will be used to populate the data.


## FRDU:GetFriendPlayingGame

# Request

  Header: Cmd=0x0018, Param=1, Xlat=4
- Count
- static buffer descriptor (id 0) + pointer word: Input FriendKey buffer
- mapped buffer descriptor ( bytes) + pointer word: Output Playing Game buffer

# Response

  Header: Cmd=0x0018, Param=1, Xlat=2
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Output Playing Game buffer

# Playing Game Structure

| Offset | Size | Description |
|---|---|---|
| 0x0 | 0x10 | FriendKey |
| 0x10 | 0x100 | UTF-16 encoded Game Mode Description |

# Description
Gets information about the currently played game for the input friend keys. If an input friend key is not found in the friends list, an internal default placeholder friend entry will be used to populate the data.


## FRDU:GetFriendPresence

# Request

  Header: Cmd=0x0012, Param=1, Xlat=2
- Friend key count
- static buffer descriptor (id 0) + pointer word: Pointer to input FriendKey structures

# Request Static Buffers

The handler expects 0x100 bytes of static buffer data after the beginning of the command buffer:

- static buffer descriptor (id 0) + pointer word: Pointer to output Friend Presence structures

# Response

  Header: Cmd=0x0012, Param=1, Xlat=2
- Result code
- static buffer descriptor (id 0) + pointer word: Pointer to output Friend Presence structures

# Friend Presence Structure

| Offset | Size | Description |
|---|---|---|
| 0x0 | 0x2C | Presence Structure |
| 0x2C | 0x1 | bool, IsPresenceLoaded |
| 0x2D | 0x1 | bool, Has Sent invitation(?) Is game joinable(?) |
| 0x2E | 0x1 | bool, Found |
| 0x2F | 0x1 | padding |

# Description
Returns friend presence information for the input friend keys. For input friend keys that were not found in the friends list, a default internal placeholder friend entry will be used to populate the data, and the "found" field will be set to 0 (false).


## FRDU:GetFriendProfile

# Request

  Header: Cmd=0x0015, Param=1, Xlat=2
- Count
- static buffer descriptor (id 0) + pointer word: Input FriendKey buffer

# Request Static Buffers

The handler expects 0x100 bytes of static buffer data after the beginning of the command buffer:

- static buffer descriptor (id 0) + pointer word: Output Profile buffer

# Response

  Header: Cmd=0x0015, Param=1, Xlat=2
- Result code
- static buffer descriptor (id 0) + pointer word: Output Profile buffer

# Description
Gets the friend profile for the specified friend keys. If an input friend key is not found in the friends list, an internal default placeholder friend entry is used to populate the data.


## FRDU:GetFriendRelationship

# Request

  Header: Cmd=0x0016, Param=1, Xlat=2
- Count
- static buffer descriptor (id 0) + pointer word: Input FriendKey buffer

# Request Static Buffers

The handler expects 0x100 bytes of static buffer data after the beginning of the command buffer:

- static buffer descriptor (id 0) + pointer word: Output Relationship buffer

# Response

  Header: Cmd=0x0016, Param=1, Xlat=2
- Result code
- static buffer descriptor (id 0) + pointer word: Output Relationship buffer

# Description
Gets the relationship between the console and the friends associated with the input friend keys. If an input friend key was not found in the friends list, a default internal placeholder friend entry is used to populate the relationship. The default relationship value in this case is 2 (Not Found).


## FRDU:GetFriendScreenName

# Request

  Header: Cmd=0x0013, Param=5, Xlat=2
- Number of UTF16 characters the output screen names buffer can fit (maximum 0x800, corresponding to a total max buffer size of 0x1000) (Count * 11)
- Output Mii character sets buffer size (u8) (total max buffer size 0x800)
- Count
- bool, Mask non-ASCII characters (see description)
- bool, ProfanityFlag
- static buffer descriptor (id 0) + pointer word: Pointer to input FriendKey structures

# Request Static Buffers

The handler expects 0x100 bytes of static buffer data after the beginning of the command buffer:

- static buffer descriptor (id 0) + pointer word: Pointer to output UTF-16 screen names (10 characters + null termination each)
- static buffer descriptor (id 1) + pointer word: Pointer to output Mii character sets

# Response

  Header: Cmd=0x0013, Param=1, Xlat=4
- Result code
- static buffer descriptor (id 0) + pointer word: Pointer to output UTF-16 screen names
- static buffer descriptor (id 1) + pointer word: Pointer to output Mii character sets

# Description
Queries the Mii screen name for the provided friend keys.

Although optional, this command can also return the character set for the screen name of the Miis.

When ProfanityFlag is set, the entire screen name is set to question marks: ??????????.

When the system character set doesn't match that of the Mii and Mask non-ASCII characters is set to true, the friends module will replace every non-ASCII character with a question mark.

If an input friend key is not found in the friends list, an internal default placeholder friend entry is used to populate the data.


## FRDU:GetGameAuthenticationData

# Request

  Header: Cmd=0x0029, Param=0, Xlat=0

# Request Static Buffers

The handler expects 0x100 bytes of static buffer data after the beginning of the command buffer:

- static buffer descriptor (id 0) + pointer word: Pointer to output GameAuthenticationData structure

# Response

  Header: Cmd=0x0029, Param=1, Xlat=2
- Result code
- static buffer descriptor (id 0) + pointer word: Pointer to output GameAuthenticationData structure

# Description
Returns game authentication data previously requested using FRDU:RequestGameAuthentication.


## FRDU:GetLastResponseResult

# Request

  Header: Cmd=0x0023, Param=0, Xlat=0

# Response

  Header: Cmd=0x0023, Param=1, Xlat=0
- s32, Last response result

# Description
Gets the last internal result for the current client session.


## FRDU:GetMyApproachContext

# Request

  Header: Cmd=0x0033, Param=0, Xlat=0

# Request Static Buffers

The handler expects 0x100 bytes of static buffer data after the beginning of the command buffer:

- static buffer descriptor (id 0) + pointer word: Output encrypted ApproachContext payload buffer

# Response

  Header: Cmd=0x0033, Param=1, Xlat=2
- Result code
- static buffer descriptor (id 0) + pointer word: Output encrypted ApproachContext payload buffer

# Description
Creates an encrypted payload containing information that can be used to add this console as a friend locally. (See Approach Contexts for details)

First, the 0x1E0-sized ApproachContext structure is created and user's personal Mii is encrypted using APT:Wrap. If the user doesn't have a personal Mii yet, the 0x70-sized field in the approach context is set to all zeros.

The populated structure is then encrypted with AES-CCM using PS:EncryptSignDecryptVerifyAesCcm and keytype 8 (Keyslot 0x36), the nonce being the concatenated little-endian Principal ID and Friend Code of the console (total nonce size 12). The nonce is returned in plaintext at offset 0x4-0x10. Note that the ApproachContext is located at 0x10 and that is where the actually encrypted section begins. In other words, the AES-CCM encrypted section is located at offset 0x10 thru 0x1F0.


## FRDU:GetMyComment

# Request

  Header: Cmd=0x000F, Param=0, Xlat=0

# Response

  Header: Cmd=0x000F, Param=10, Xlat=0
- Result code
- [9 words] UTF-16 comment (16 characters + null termination)

# Description
Returns the personal comment set in the friends list.


## FRDU:GetMyFavoriteGame

# Request

  Header: Cmd=0x000D, Param=0, Xlat=0

# Response

  Header: Cmd=0x000D, Param=5, Xlat=0
- Result code
- [4 words] GameKey

# Description
Returns the game key of the favorite game set in the friends list.


## FRDU:GetMyFriendKey

# Request

  Header: Cmd=0x0005, Param=0, Xlat=0

# Response

  Header: Cmd=0x0005, Param=5, Xlat=0
- Result code
- [4 words] The FriendKey of the console

# Description
Returns the friend key of the console.


## FRDU:GetMyLocalAccountId

# Request

  Header: Cmd=0x000B, Param=0, Xlat=0

# Response

  Header: Cmd=0x000B, Param=2, Xlat=0
- Result code
- u8, Local account ID

# Description
This returns the current local account ID being used by friends.


## FRDU:GetMyMii

# Request

  Header: Cmd=0x000A, Param=0, Xlat=0

# Response

  Header: Cmd=0x000A, Param=25, Xlat=0
- Result code
- [24 words] Personal Mii data


## FRDU:GetMyNcPrincipalId

# Request

  Header: Cmd=0x000E, Param=0, Xlat=0

# Response

  Header: Cmd=0x000E, Param=2, Xlat=0
- Result code
- NcPrincipalId

# Description
Returns the NcPrincipalId stored in the friends sysmodule's save data.


## FRDU:GetMyPassword

# Request

  Header: Cmd=0x0010, Param=1, Xlat=0
- bufsize (maximum 0x800)

# Request Static Buffers

The handler expects 0x100 bytes of static buffer data after the beginning of the command buffer:

- static buffer descriptor (id 0) + pointer word: Output buffer

# Response

  Header: Cmd=0x0010, Param=1, Xlat=2
- Result code
- static buffer descriptor (id 0) + pointer word: Output buffer

# Description
Returns the NEX password used for signing into the friend server from the friends sysmodule's save data.


## FRDU:GetMyPlayingGame

# Request

  Header: Cmd=0x000C, Param=0, Xlat=0

# Response

  Header: Cmd=0x000C, Param=5, Xlat=0
- Result code
- [4 words] GameKey

# Description
Returns the game key of the current game.


## FRDU:GetMyPreference

# Request

  Header: Cmd=0x0006, Param=0, Xlat=0

# Response

  Header: Cmd=0x0006, Param=4, Xlat=0
- Result code
- [3 words] Preference

# Description
Returns the current friend notification settings, as configurable in the friends list.


## FRDU:GetMyPresence

# Request

  Header: Cmd=0x0008, Param=0, Xlat=0

# Request Static Buffers

The handler expects 0x100 bytes of static buffer data after the beginning of the command buffer:

- static buffer descriptor (id 0) + pointer word: Pointer to Presence structure

# Response

  Header: Cmd=0x0008, Param=1, Xlat=2
- Result code
- static buffer descriptor (id 0) + pointer word: Pointer to MyPresence structure

# MyPresence

| Offset | Size | Description |
|---|---|---|
| 0x0 | 0x2C | Presence |
| 0x2C | 0x100 | u16 GameModeDescription[128] |

# Description
Returns the console's friend presence and game mode description.


## FRDU:GetMyProfile

# Request

  Header: Cmd=0x0007, Param=0, Xlat=0

# Response

  Header: Cmd=0x0007, Param=3, Xlat=0
- Result code
- [2 words] Profile structure


## FRDU:GetMyScreenName

# Request

  Header: Cmd=0x0009, Param=0, Xlat=0

# Response

  Header: Cmd=0x0009, Param=7, Xlat=0
- Result code
- [8 words] UTF-16 screen name (10 characters + null termination)

# Description
Gets the screen name of the personal Mii.


## FRDU:GetNatProperties

# Request

  Header: Cmd=0x002D, Param=0, Xlat=0

# Response

  Header: Cmd=0x002D, Param=3, Xlat=0
- Result code
- NAT Mapping Type
- NAT Filtering Type

# NAT Mapping Type

| Value | Description |
|---|---|
| 0 | Unknown mapping type(?) |
| 1 | Endpoint-Independent Mapping |
| 2 | Endpoint-Dependent Mapping |

# NAT Filtering Type

| Value | Description |
|---|---|
| 0 | Unknown filtering type(?) |
| 1 | Port-Independent Filtering |
| 2 | Port-Dependent Filtering |

# Description
Retrieves NAT properties of the current internet connection, whether obtained through an internal detection routine run when the friends module automatically logs in to friend services, or when the client calls FRDU:DetectNatProperties manually.


## FRDU:GetServerTimeDifference

# Request

  Header: Cmd=0x002E, Param=0, Xlat=0

# Response

  Header: Cmd=0x002E, Param=3, Xlat=0
- Result code
- [2 words] u64, time difference in nanoseconds

# Description
Returns the difference (in nanoseconds) between the server time gotten from the NASC login response and the system time when the friends module logged into friends services.


## FRDU:GetServerTypes

# Request

  Header: Cmd=0x0030, Param=0, Xlat=0

# Response

  Header: Cmd=0x0030, Param=4, Xlat=0
- Result code
- u8, NASC Environment (0: Production, 1: Testing, 2: Development)
- u8, Server type letter value
- u8, Server type number value

# Description
Returns the server environment settings of the current account being used by the friends module.


## FRDU:GetServiceLocatorData

# Request

  Header: Cmd=0x002B, Param=0, Xlat=0

# Request Static Buffers

The handler expects 0x100 bytes of static buffer data after the beginning of the command buffer:

- static buffer descriptor (id 0) + pointer word: Pointer to output ServiceLocatorData structure

# Response

  Header: Cmd=0x002B, Param=1, Xlat=2
- Result code
- static buffer descriptor (id 0) + pointer word: Pointer to output ServiceLocatorData structure

# Description
Returns service locator data previously requested using FRDU:RequestServiceLocator.


## FRDU:HasLoggedIn

# Request

  Header: Cmd=0x0001, Param=0, Xlat=0

# Response

  Header: Cmd=0x0001, Param=2, Xlat=0
- Result code
- bool HasLoggedIn

# Description
Returns whether or not the current session has logged in using FRDU:Login.


## FRDU:IsIncludedInFriendList

# Request

  Header: Cmd=0x001B, Param=2, Xlat=0
- [2 words] u64, Friend Code

# Response

  Header: Cmd=0x001B, Param=2, Xlat=0
- Result code
- bool, is included

# Description
Checks whether or not a friend exists in the friends list with the given friend code.


## FRDU:IsOnline

# Request

  Header: Cmd=0x0002, Param=0, Xlat=0

# Response

  Header: Cmd=0x0002, Param=2, Xlat=0
- Result code
- bool IsOnline


## FRDU:IsValidFriendCode

# Request

  Header: Cmd=0x0026, Param=2, Xlat=0
- [2 words] u64, Friend Code

# Response

  Header: Cmd=0x0026, Param=2, Xlat=0
- Result code
- bool, IsValidFriendCode

# Description
Returns whether or not the given friend code is valid. The following logic is used (everything is in little-endian byte order):

is_valid = friend_code != 0 &&

(u32)(friend_code >> 32) <= 127 &&

FRDU:PrincipalIdToFriendCode((u32)(friend_code & 0xFFFFFFFF)) == friend_code


## FRDU:Login

# Request

  Header: Cmd=0x0003, Param=0, Xlat=2
- handle descriptor for copying 1 handle(s)
- Completion event handle

# Response

  Header: Cmd=0x0003, Param=1, Xlat=0
- Result code

# Description
Performs a login for the friends services.


## FRDU:Logout

# Request

  Header: Cmd=0x0004, Param=0, Xlat=0

# Response

  Header: Cmd=0x0004, Param=1, Xlat=0
- Result code

# Description
Logs the current session out of friends services.


## FRDU:PrincipalIdToFriendCode

# Request

  Header: Cmd=0x0024, Param=1, Xlat=0
- Principal ID

# Response

  Header: Cmd=0x0024, Param=3, Xlat=0
- Result code
- [2 words] u64, Friend code

# Description
Converts the given Principal ID to a Friend Code. The following algorithm is used (note: everything is in little endian):

principal_id_buf = principal_id as LE bytes

friend_code = ((sha1(principal_id_buf)[0] >> 1) << 32) | principal_id


## FRDU:RequestGameAuthentication

# Request

  Header: Cmd=0x0028, Param=9, Xlat=4
- NEX Server ID
- [6 words] UTF-16 ingamesn value for NASC requests, see Online Play
- u8, Major SDK version
- u8, Minor SDK version
- process ID descriptor (0x20) + placeholder process ID word
- handle descriptor for copying 1 handle(s)
- Completion event handle

# Response

  Header: Cmd=0x0028, Param=1, Xlat=0
- Result code

# Description
Requests NEX authentication data for game servers.

To request authentication data, the friends module sends a NASC LOGIN-type HTTP request using the given information (see Online Play for more details).

Once the completion handle has been signaled, the client can use FRDU:GetGameAuthenticationData to retrieve the data received from the server.


## FRDU:RequestServiceLocator

# Request

  Header: Cmd=0x002A, Param=8, Xlat=4
- NEX Server ID
- [3 words] ASCII keyhash value for NASC requests, see Online Play
- [2 words] ASCII svc value for NASC requests, see Online Play
- u8, Major SDK version
- u8, Minor SDK version
- process ID descriptor (0x20) + placeholder process ID word
- handle descriptor for copying 1 handle(s)
- Completion handle

# Response

  Header: Cmd=0x002A, Param=1, Xlat=0
- Result code

# Description
Requests service locator data for game servers.

To request service locator data, the friends module sends a NASC SVCLOC-type HTTP request using the given information (see Online Play for more details).

Once the completion handle has been signaled, the client can use FRDU:GetServiceLocatorData to retrieve the data received from the server.


## FRDU:ResultToErrorCode

# Request

  Header: Cmd=0x0027, Param=2, Xlat=0
- Result code

# Response

  Header: Cmd=0x0027, Param=2, Xlat=0
- Result code
- Error code

# Description
Returns the error code (in XXX-YYYY format, e.g.: 012-3456 would be 0123456 as a number) for the given result code. If the given result code does not correspond to the friends module, error 0xE0E0C403 is returned.


## FRDU:SendInvitation

# Request

  Header: Cmd=0x001F, Param=1, Xlat=2
- Count
- static buffer descriptor (id 0) + pointer word: Input FriendKey buffer

# Response

  Header: Cmd=0x001F, Param=1, Xlat=0
- Result code

# Description
Sends a game invitation to friends using their friend keys.


## FRDU:SetClientSdkVersion

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00320042] |
| 1 | Version |
| 2 | Must be value 32 (ProcessId Header) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |


## FRDU:SetNotificationMask

# Request

  Header: Cmd=0x0021, Param=1, Xlat=0
- Notification mask (see description)

# Response

  Header: Cmd=0x0021, Param=1, Xlat=0
- Result code

# Description
Sets the notification mask to control which notifications shall be received.

The mask is a u32 bitfield composed of (1 << (n1 - 1)) | (1 << (n2 - 1)) | .... where n1 and n2 are Notification Event Types.


## FRDU:UnscrambleLocalFriendCode

# Request

  Header: Cmd=0x001C, Param=1, Xlat=2
- Count
- static buffer descriptor (id 1) + pointer word: Input scrambled friend codes buffer (12 bytes each)

# Request Static Buffers

- static buffer descriptor (id 0) + pointer word: Output friend code buffer (u64)

# Response

  Header: Cmd=0x001C, Param=1, Xlat=2
- Result code
- static buffer descriptor (id 0) + pointer word: Output friend code buffer (u64)

# Description
This unscrambles one or more scrambled friend codes. Scrambled friend codes seem to be generally be retrieved from NWMUDS command GetNodeInformation.


## FRDU:UpdateGameModeDescription

# Request

  Header: Cmd=0x001D, Param=0, Xlat=2
- static buffer descriptor (id 2) + pointer word: Input UTF-16 127-Character Game Mode Description (127 Characters + null termination)

# Response

  Header: Cmd=0x001D, Param=1, Xlat=0
- Result code

# Description
This sets the "currently playing" text description displayed in the friends list (separate from the application title text).


## FRDU:UpdateMyPresence

# Request

  Header: Cmd=0x001E, Param=11, Xlat=2
- [11 words] Presence structure
- static buffer descriptor (id 2) + pointer word: UTF-16 127-character GameModeDescription (127 characters + null termination)

# Response

  Header: Cmd=0x001E, Param=1, Xlat=0
- Result code

# Description
Updates the console's friend presence and game mode description.
