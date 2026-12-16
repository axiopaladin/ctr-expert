# NWMUDS — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 22 command pages, 14615 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## Aliases / redirects

- NWMUDS:BeginHostingNetwork → NWMUDS:CreateNetwork2
- NWMUDS:ConnectToNetwork → NWMUDS:ConnectNetwork2
- NWMUDS:DecryptBeaconData → NWMUDS:GetNodeInformationList
- NWMUDS:Initialize → NWMUDS:InitializeWithVersion
- NWMUDS:RecvBeaconBroadcastData → NWMUDS:StartScan
- NWMUDS:RecvBroadcastDataFrame → NWMUDS:PullPacket
- NWMUDS:SetBeaconAdditionalData → NWMUDS:SetApplicationData
- NWMUDS:Shutdown → NWMUDS:Finalize


## NWMUDS:Bind

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00120100] |
| 1 | BindNodeID |
| 2 | u32 recv_buffer_size. Official user-processes require this to be >=0x646. This is the exact size of the buffer allocated under sharedmem used for storing the received data which can then be loaded via NWMUDS:PullPacket(this includes header data). NWM-module itself only requires this size to be >=0x5F4(this is only checked after allocating the buffer). |
| 3 | u8 data_channel |
| 4 | u16 NetworkNodeID probably. Likely for controlling which device this BindNodeID can communicate with, or all of them when the broadcast alias is used. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Value 0x0, handle transfer translate-header. |
| 3 | Output event handle. This is signaled every time data becomes available via NWMUDS:PullPacket. |

# Data Channel
This is an arbitrary value to use for data-frame filtering. This bind will only receive data frames which contain a matching data_channel value. The input data_channel value for this command must be non-zero, otherwise error 0xE10113EA is returned.

# Description
This initializes a BindNodeID for use on this device, etc. This can be done multiple times for initializing different BindNodeIDs.


## NWMUDS:ConnectNetwork2

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001E0084] |
| 1 | u8 Connection type: 0x1 = Client, 0x2 = Spectator. |
| 2 | Passphrase buffer size |
| 3 | (NetworkStructSize<<12) \| 0x402 |
| 4 | Input network struct buffer ptr |
| 5 | (PassphraseSize<<12) \| 2 |
| 6 | Input passphrase buffer ptr |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This connects to the specified network.

Before using this command official user-processes verify that the passphrase_buf is not NULL, and that PassphraseSize is >=8 and <=0xFF. On fail that user-process code returns 0xE10113FD for that. That user-process code also checks the network attributes bitmask 0x1, see here.


## NWMUDS:CreateNetwork2

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001D0044] |
| 1 | Passphrase buffer size |
| 2 | (NetworkStructSize<<12) \| 0x402 |
| 3 | Input network struct buffer ptr |
| 4 | (PassphraseSize<<12) \| 2 |
| 5 | Input passphrase buffer ptr |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This begins hosting an UDS local-WLAN AP. NWM-module itself throws a fatal-error if the max_nodes field in the NetworkStruct is set to 0x1.


## NWMUDS:DestroyNetwork

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00080000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is used by the host device to shutdown the UDS network.


## NWMUDS:DisconnectNetwork

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000A0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This disconnects this device from the network.


## NWMUDS:EjectClient

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00050040] |
| 1 | u16 NetworkNodeID. The broadcast alias can be used to disconnect all clients. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This can be used by the host to force-disconnect client(s). On the wifi network side this is done by just sending 802.11 deauthentication frame(s).


## NWMUDS:EjectSpectator

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00060000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This can be used by the host to force-disconnect the spectator(s). After sending the network msg, this calls the same code used by NWMUDS:UpdateNetworkAttribute internally, with bitmask=0x1 and flag=1. New spectator connections will not be accepted any more after using this command, until that attribute bit is cleared.

This sends a broadcast data packet to channel 0x104 with a single 0 byte as data.


## NWMUDS:Finalize

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00030000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## NWMUDS:GetApplicationData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00110040] |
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
| 2 | Actual data size. |

# Description
This loads the appdata from the current beacon. This can only be used while connected to the network(host/client).

If the input size is larger than 0x300, NWM-module uses size 0x300 instead. The actual appdata-copying code just verifies that appdata_size is <= input_size, on failure result-code 0x0 is returned with output actual_size=0(since no data was copied).


## NWMUDS:GetChannel

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001A0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8 Wifi channel |

# Description
This returns the wifi channel of the current network. This returns 0 when not connected to any network(host/client).


## NWMUDS:GetConnectionStatus

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000B0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-13 | Output 0x30-byte structure. |

# Output structure

| Offset | Size | Description |
|---|---|---|
| 0x0 | 0x4 | u32 status |
| 0x4 | 0x4 | Unknown u32. Official user-processes check for values: 0x0, 0x1, and non-zero. |
| 0x8 | 0x2 | u16 NetworkNodeID for this device. This is the broadcast alias when connected as a spectator. |
| 0xA | 0x2 | u16, changed_nodes. This is a bitmask of the nodes that changed and triggered the update. |
| 0xC | 0x20 | u16 nodes[16]. Array of NetworkNodeIds, the values inside this array is what's passed to NWMUDS:GetNodeInformation. |
| 0x2C | 0x1 | u8 total_nodes. |
| 0x2D | 0x1 | u8 max_nodes, originally from the NetworkStruct. |
| 0x2E | 0x2 | u16 node_bitmask. This is a bitmask of NetworkNodeIDs: bit0 for NetworkNodeID 0x1(host), bit1 for NetworkNodeID 0x2(first original client), and so on. |

Right after initializing, this structure is all-zero except for the status which is value 0x3.

# Status values

| Type | Description |
|---|---|
| 0x3 | Not connected to any network as a host/client, or just initialized. |
| 0x6 | Connected to a network as a host. |
| 0x9 | Connected to a network as a client. |
| 0xA | Connected to a network as a spectator. |
| 0xB | For this value official user-processes use NWMUDS:UpdateNetworkAttribute to clear attributes bitmask 0x6. |

# Description
This is mainly used when the event handle from NWMUDS:Initialize is signaled. This is also used before using NWMUDS:Bind. For certain user-processes this may be used during NWMUDS initialization as well.

The event is not signaled when using NWMUDS:DestroyNetwork or NWMUDS:DisconnectNetwork. However the event does get signaled when creating or connecting to a network.


## NWMUDS:GetNodeInformation

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000D0040] |
| 1 | NetworkNodeID, this must not be the broadcast alias. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-11 | Output NodeInfo structure. |

# Description
This returns the node structure for the specified NetworkNodeID.


## NWMUDS:GetNodeInformationList

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001F0006] |
| 1 | (NetworkStructSize<<12) \| 0x402 |
| 2 | Input network struct buffer ptr |
| 3 | (Tag0BufSize<<12) \| 0x802 |
| 4 | Tag0 data buffer ptr |
| 5 | (Tag1BufSize<<12) \| 0xC02 |
| 6 | Tag1 data buffer ptr |

The following is located 0x100-bytes after the beginning of the above command buffer:

| Index Word | Description |
|---|---|
| 0 | (Size<<14) \| 2 |
| 1 | Ptr to output buffer, size is hard-coded to 0x280. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
The sizes of the input/output buffers are hard-coded. The tag-data buffers begin at the OUI field in the tags(this data is from NWMUDS:StartScan). Normally tag1buf is unused(all-zero), tag1 is only used when the crypt-size is larger than 0xFA. The decrypted data is byte-swapped to little-endian when copying to the output buffer.

While the input tag-data can be from arbitrary tags, the user-process normally uses OUI type 24/0x18 for tag0 and type 25/0x19 for tag1(when it exists).


## NWMUDS:InitializeWithVersion

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001B0302] |
| 1 | Sharedmem size. |
| 2-11 | Input NodeInfo structure. |
| 12 | u16 version. 0x400 is the latest one as of the latest NWM-module from 9.0.0-X. |
| 13 | Value 0x0 |
| 14 | Sharedmem handle. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Value 0x0 |
| 3 | Output event handle. NWMUDS:GetConnectionStatus is used once this event is signaled for determining the event cause, etc. |

# Description
This initializes NWMUDS.

The sharedmem is created with mypermission=0x0, otherpermission=0x3. The only buffer(s) that are allocated under this sharedmem is the recv_buffer allocated by NWMUDS:Bind.


## NWMUDS:PullPacket

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001400C0] |
| 1 | u32 BindNodeID. |
| 2 | 4-byte aligned MaxOutBufSize >> 2 |
| 3 | MaxOutBufSize |

The following is located 0x100-bytes after the beginning of the above command buffer:

| Index Word | Description |
|---|---|
| 0 | (OutBufSize<<14) \| 2 |
| 1 | Pointer to the output buffer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Actual data size |
| 3 | u16, source NetworkNodeID. |
| 4 | (OutBufSize<<14) \| 2 |
| 5 | Pointer to the output buffer |

# Description
This loads a previously received individual data frame from state, while connected to the UDS network. This includes all frames received from a node before the node disconnected. The input size must be >= frame_size, otherwise error 0xE10113E9 is returned.

The MaxOutBufSize_wordsize is clamped to 0x172(aka 0x5C8-bytes), but this field isn't really used after that. Instead it just uses MaxOutBufSize, without a size limit.


## NWMUDS:ScanOnConnection

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00220402] |
| 1 | Output buffer max size |
| 2-14 | Input ScanInputStruct. |
| 15 | wlancommID |
| 16 | This is the ID also located at offset 0xE in the CTR-generation structure. |
| 17 | (Size<<4) \| 12 |
| 28 | Output BeaconDataReply buffer ptr |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is about the same as NWMUDS:StartScan except this only returns already received beacon data, and it can only be used when connected to a network.


## NWMUDS:SendTo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00170182] |
| 1 | Unused u32. Normally 0x1. |
| 2 | u16 destination NetworkNodeID. |
| 3 | u8 data_channel |
| 4 | BufSize >> 2 |
| 5 | Actual data size |
| 6 | u8 flags |
| 7 | (BufSize<<14) \| 0x402 |
| 8 | Pointer to the input buffer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Flags

| Bit | Description |
|---|---|
| 0 | Unknown, normally set. |
| 1 | When set, broadcast the data frame via the destination MAC address, even when the NetworkNodeID isn't set for broadcast. |

This command only uses the input flags field for checking the above 2 bits, nothing more.

# Description
This sends a data frame, while connected to the UDS network. This is the sending version of NWMUDS:PullPacket. BufSize is 4-byte aligned version of "Actual data size". The actual_datasize must be <= 0x5C6.


## NWMUDS:SetApplicationData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00100042] |
| 1 | Size |
| 2 | (Size<<14) \| 0x1002 |
| 3 | Input buffer ptr |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This sets the appdata in the beacon, see here. By default this is not set(size=0). This command doesn't need to be used when the appdata is not used. This is used on the host 3DS to update the beacon data used for broadcasting. NWM module will automatically broadcast the updated beacon at the next beacon broadcast interval.

This returns error 0xE10113E9 when the u32 input size is larger than 0xC8.


## NWMUDS:SetProbeResponseParam

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00210080] |
| 1 | 3-byte OUI followed by the the u8 OUI type(type0 normally). Hence, this field is normally 0x00321F00. |
| 2 | s8 data, can be zero. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Used before using NWMUDS:CreateNetwork2.


## NWMUDS:StartScan

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000F0404] |
| 1 | Output buffer max size |
| 2-14 | Input ScanInputStruct. |
| 15 | wlancommID |
| 16 | This is the ID also located at offset 0xE in the CTR-generation structure. |
| 17 | Value 0x0 |
| 18 | Input event handle |
| 19 | (Size<<4) \| 12 |
| 20 | Output BeaconDataReply buffer ptr |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This returns beacon data for all UDS wifi beacons received by this system, with the specified wlancommID+ID8. See also the scaninput struct.

Official user processes create a new event handle which is then passed to this command. However, those user processes don't save that handle anywhere afterwards.

This command can only be used when not connected to a network.


## NWMUDS:Unbind

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00130040] |
| 1 | BindNodeID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-5 | ? |

# Description
This is the inverse of NWMUDS:Bind.


## NWMUDS:UpdateNetworkAttribute

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00070080] |
| 1 | u16 bitmask |
| 2 | u8 flag |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
When flag is zero, an u16 state field is cleared using the input bitmask. When flag is non-zero, it's ORRed using the input bitmask instead. If bitmask 0x4 is clear in the input bitmask, this clears that bit in the value before actually writing the value into state.

This seems to be used by the host device for updating networkstruct+0x16.
