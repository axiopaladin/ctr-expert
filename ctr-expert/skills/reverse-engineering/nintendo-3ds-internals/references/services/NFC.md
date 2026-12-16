# NFC — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 24 command pages, 14123 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## Aliases / redirects

- NFC:GetAmiiboConfig → NFC:GetCommonInfo
- NFC:GetAmiiboSettings → NFC:GetRegisterInfo


## NFC:CommunicationGetResult

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [Starting with 9.3.0-X: 0x00120000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Output NFC-adapter result-code. |

# Description
New3DS NFC module: This basically just writes u32 value 0x0 to cmdreply[2]. Old3DS: copies an u32 from +0x30 to cmdreply[2].

This returns the result-code for Old3DS NFC adapter communication. User-processes only use this when the status value from NFC:CommunicationGetStatus indicates that an error occurred.


## NFC:CommunicationGetStatus

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [Starting with 9.3.0-X: 0x000F0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8 output state |

# Status values

| Value | Description |
|---|---|
| 1 | Attempting to initialize Old3DS NFC adapter communication. |
| 2 | Old3DS NFC adapter communication initialization successfully finished. |
| Other value(s) | An error occurred. Use NFC:CommunicationGetResult to get the result-code. |

# Description
This returns the current status for Old3DS NFC adapter communication.


## NFC:GetAppDataInitStruct

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [Starting with 9.3.0-X: 0x00190000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-16 | Output 0x3C-byte struct. |

# Description
This just returns a 0x3C-byte struct which was cleared to all-zeros. This is only usable when NFC:Initialize was used with type2.

The data starting at struct offset 0xC is the 0x30-byte struct used by NFC:InitializeWriteAppData, sent by the user-process.


## NFC:GetCommonInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [Starting with 9.3.0-X: 0x00180000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-17 | CommonInfo |

# Description
This returns the NFC Amiibo common info, from data already stored in memory.


## NFC:GetModelInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [Starting with 9.3.0-X: 0x001B0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-15 | ModelInfo |

# Description
This returns the NFC Amiibo model info, from data already stored in memory.


## NFC:GetRegisterInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [Starting with 9.3.0-X: 0x00170000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-43 | RegisterInfo |

# Description
This returns the NFC Amiibo registration info, from data already stored in memory.

When plaintext_amiibosettingsdata[0] bit4 is clear, this will just return an all-zero output structure with result-code=0xC8A17628.


## NFC:GetTagInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [Starting with 9.3.0-X: 0x00110000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-12 | Output 0x2C-byte struct. |

# Struct

| Offset | Size | Description |
|---|---|---|
| 0x00 | 0x2 | u16 size/offset of the below ID data. Normally this is 0x7. When this is <=10, this field is the size of the below ID data. When this is >10, this is the offset of the 10-byte ID data, relative to structstart+4+<offsetfield-10>. It's unknown in what cases this 10-byte ID data is used. |
| 0x02 | 0x1 | Unknown u8, normally 0x0. |
| 0x03 | 0x1 | Unknown u8, normally 0x2. |
| 0x04 | 0x28 | ID data. When the above size field is 0x7, this is the 7-byte NFC tag UID, followed by all-zeros. |


## NFC:GetTagInfo2

# Request

- Header code [Starting with 9.3.0-X: 0x00100000]

# Response

- Header code
- Result code
- [25 words] Output structure

# Struct

| Offset | Size | Description |
|---|---|---|
| 0x00 | 0x2 | u16 size of the below ID data. Normally this is 0x7. |
| 0x02 | 0x1 | Not initialized after clearing. |
| 0x03 | 0x1 | Unknown u8, normally 0x2. |
| 0x04 | 0x28 | ID data. When the above size field is 0x7, this is the 7-byte NFC tag UID, followed by all-zeros. |
| 0x2C | 0x4 | u32, unknown(normally 0). |
| 0x30 | 0x30 | Left at all-zero, with UID_size=7 at least. |

# Description
This is similar to NFC:GetTagInfo.


## NFC:GetTagState

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [Starting with 9.3.0-X: 0x000D0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8 output state |

# Tag state values

| Value | Description |
|---|---|
| 0 | NFC:Initialize was not used yet. |
| 1 | Not currently scanning for NFC tags. Set by NFC:StopTagScanning and NFC:Initialize, when successful. |
| 2 | Currently scanning for NFC tags. Set by NFC:StartTagScanning when successful. |
| 3 | NFC tag is in range. The state automatically changes to this when the state was previous value 3, without using any NFC service commands. |
| 4 | NFC tag is now out of range, where the NFC tag was previously in range. This occurs automatically without using any NFC service commands. Once this state is entered, it won't automatically change to anything else when the tag is moved in range again. Hence, if you want to keep doing tag scanning after this, you must stop+start scanning. |
| 5 | NFC tag data was successfully loaded. This is set by NFC:LoadAmiiboData when successful. |

# Description
This returns the current NFC tag state.


## NFC:Initialize

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [Starting with 9.3.0-X: 0x00010040] |
| 1 | u8 type. Can be either value 0x1 or 0x2. Or 0x3 as of 10.0.0-X for using new command(s) from that version. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
The two input values appear have the same result, except in addition NFC module will call some more functions with value 2. NFC module will eventually execute the savedata writing code referenced in the below savedata section with this command.

Type3 allows the user-process to use raw NFC tag commands. NFC-module itself will not send any NFC tag commands with type3 without using the service command for it.


## NFC:InitializeWriteAppData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [Starting with 9.3.0-X: 0x00140384] |
| 1 | u32 little-endian Amiibo AppID |
| 2 | Size |
| 3-14 | 0x30-byte structure, must be all-zero otherwise an error is returned. |
| 15 | 0x20, PID translate-header for kernel. |
| 16 | PID written by kernel. |
| 17 | (Size<<14) \| 2 |
| 18 | Pointer to input buf |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is used to write to the Amiibo app-data in memory, when the app-data is not already setup for the user application.

Once finished this updates the actual Amiibo NFC data.


## NFC:LoadAmiiboData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [Starting with 9.3.0-X: 0x00070000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is the command which does the actual Amiibo NFC page data reading, for loading Amiibo data into memory. This includes parsing that data + crypto/verifying hashes.


## NFC:OpenAppData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [Starting with 9.3.0-X: 0x00130040] |
| 1 | u32 little-endian Amiibo AppID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This opens the Amiibo appdata for reading/writing. Amiibosettings_byte0 bit5 must be set, and the byteswapped amiibo_appID in amiibosettings must match the input appID. Once all the checks pass, the state field checked by the reading/writing commands is set to 1. This command does not check if the appdata is already opened(state field set here being already set).

Error 0xC8A17638 is returned for amiibo_appID mismatch.


## NFC:ReadAppData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [Starting with 9.3.0-X: 0x00150040] |
| 1 | Size |

The following is located 0x100-bytes after the beginning of the above command buffer:

| Index Word | Description |
|---|---|
| 0 | (Size<<14) \| 2 |
| 1 | Pointer to output buf |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This reads the app-data from the Amiibo data already stored in memory. The size must be >=0xD8-bytes, but the actual used size is hard-coded to 0xD8.

A certain NFC module state field must be non-zero in order to use this, otherwise an error is returned(same field as NFC:WriteAppData).


## NFC:ResetTagScanState

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [Starting with 9.3.0-X: 0x00080000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This can only be used when the current tagstate is 5 or 6. This is used internally by NFC:StopTagScanning when the current tagstate is 5 or 6.

If the tagstate is valid, it then sets the current tagstate to 3, then calls a certain function. The returned result-code at this point is from that function.


## NFC:SendTagCommand

# Request

- Header code [0x00200102]
- u32 inputsize
- u32 outputsize
- [2 words] u64 microseconds value, timing related. The u32 value passed to the internal send-cmd func is basically: "in64 / 1000000". Other Amiibo-tag code calling that func use raw u32 value 200.
- static buffer descriptor (id 0) + pointer word: Input buffer address with static_buf_id=0

The handler expects 0x100 bytes of static buffer data after the beginning of the command buffer:

- static buffer descriptor (id 0) + pointer word: Output buffer address

# Response

- Header code
- Result code
- u32 actual_output_size
- static buffer descriptor (id 0) + pointer word: Output data pointer with static_buf_id=0

# Description
This sends a raw NFC command to the tag. The inbuf/outbuf is the raw data to send/receive to/from the tag. With Amiibo tags the first byte in the inbuf is the command, followed by any parameters for the command if required.

outputsize value 0x800 will be used when it's >=0x800. An error will be returned if actual_output_size is larger than outputsize. This can only be used when initialized with type3, and when the TagState is 3.


## NFC:Shutdown

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [Starting with 9.3.0-X: 0x00020040] |
| 1 | u8, unknown. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## NFC:StartCommunication

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [Starting with 9.3.0-X: 0x00030000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
With the Old3DS sysmodule this starts communication with Old3DS NFC hardware. The New3DS sysmodule just checks state for this command(somestate_val0 = {some_retval}, ...).


## NFC:StartOtherTagScanning

# Request

- Header code [0x001F0080]
- u16 unk0
- u32 unk1

# Response

- Header code
- Result code

# Description
This can only be used when initialized with type3. Only bitmask 0xF from unk1 is used, it's written into state then loaded later. That value is also compared with 1, depending on whether it matches different sets of data for 3 fields are loaded into state. NFC:StartTagScanning does this as well except it loads a value from state instead of from the cmdreq(where that state field is set to 0xF by NFC:Initialize with type2).

This 4-bit value seems to control what type(?) of NFC tag to scan for. The default value of 0xF is for Amiibo. Using non-value-0xF results in Amiibo tags not being found(TagState doesn't change to 3).

This is somewhat similar to NFC:StartTagScanning.


## NFC:StartTagScanning

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [Starting with 9.3.0-X: 0x00050040] |
| 1 | u16, unknown. This is normally 0x0. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This starts scanning for NFC tags.


## NFC:StopCommunication

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [Starting with 9.3.0-X: 0x00040000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
With the Old3DS sysmodule this stops communication with the Old3DS NFC hardware.  The New3DS sysmodule just uses code used internally by NFC:StopTagScanning for this.


## NFC:StopTagScanning

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [Starting with 9.3.0-X: 0x00060000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This stops scanning for NFC tags.


## NFC:UpdateStoredAmiiboData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [Starting with 9.3.0-X: 0x00090002] |
| 1 | 0x20, PID translate-header for kernel. |
| 2 | PID written by kernel. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This writes the Amiibo data stored in memory to the actual Amiibo data storage(which is normally the NFC data pages).

Before writing to NFC, the following amiibosettings are updated: last-write date and the write counter. The titleID/programID field is also updated via the input processID, when a certain NFC module state field is value 0x1.

This command can only used when NFC:LoadAmiiboData was previously used(tagstate5).


## NFC:WriteAppData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [Starting with 9.3.0-X: 0x00160242] |
| 1 | Size |
| 2-9 | See below input struct. |
| 10 | (Size<<14) \| 2 |
| 11 | Pointer to input appdata buf |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Input struct

| Offset | Size | Description |
|---|---|---|
| 0x0 | 0x7 | NFC tag 7-byte UID, must match the current tag UID stored in NFC module state. |
| 0x8 | 0x2 | Unused |
| 0xA | 0x1 | Size of the above UID, must match a NFC module state field(value 0x7). |
| 0xB | 0x15 | Unused |

# Description
This is used to write to the Amiibo app-data stored in memory, when the app-data was already setup for the user application. When the size is <0xD8-bytes, the remaining app-data in memory has data from a "PRNG" written to it.

Besides the usual NFC module state checks, this command can only be used when a certain state u8 field is non-zero, otherwise an error is returned.
