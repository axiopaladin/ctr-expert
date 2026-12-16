# DLPSRVR — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 15 command pages, 5826 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## DLPSRVR:AcceptClient

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00090040] |
| 1 | Node ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This accepts the client with the given node ID into the network.


## DLPSRVR:DisconnectClient

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000A0040] |
| 1 | Node ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This disconnects the client with the given node ID from the network.


## DLPSRVR:EndAccepting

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
This destroys the UDS network used for distributing the DLP child with NWMUDS:DestroyNetwork


## DLPSRVR:Finalize

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00020000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This finalizes the DLP server.


## DLPSRVR:GetClientInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000C0040] |
| 1 | Node ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-11 | NodeInfo structure |

# Description
This gets the node information for a client with the given node ID.


## DLPSRVR:GetClientState

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000D0040] |
| 1 | Node ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-4 | ClientStatus structure |

# Description
This gets the state information for a client with the given node ID.

# ClientStatus structure
The "units" seem to be the number of fragments to send the DLP child CIA to the client, as they correlate to the size of the CIA divided by the MTU.

| Offset | Size | Description |
|---|---|---|
| 0x0 | 0x2 | u16 Node ID |
| 0x2 | 0x1 | u8 Unknown |
| 0x3 | 0x1 | u8 Client state |
| 0x4 | 0x4 | u32 Total units to be transfered |
| 0x8 | 0x4 | u32 Units that have been sent |


## DLPSRVR:GetConnectingClients

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000B0042] |
| 1 | Nodes array buffer length |
| 2 | (nodes_array_size << 4) \| 0xC |
| 3 | Nodes array buffer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Returned length |

# Description
This writes a list of incoming node IDs (u16) that are trying to connect to the network. The length refers to the number of nodes that fit in the array.


## DLPSRVR:GetDupNoticeNeed

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00100000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | bool Unknown |

# Description
This returns a bool whose value depends on internal state and config block 0x00130000


## DLPSRVR:GetServerState

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00030000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8 Server state |

# Description
This gets the internal server state.


## DLPSRVR:Initialize

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00010183] |
| 1 | Sharedmem size. |
| 2 | u8 Max number of clients. |
| 3 | Process Id |
| 4 | u8 Child index |
| 5 | Block buffer size? 0x40000 |
| 6 | Block buffer num? 0x2 |
| 7 | MoveHandleDescriptor for 2 handles |
| 8 | Shared mem handle |
| 9 | Event handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This initializes the DLP server. The DLP child to be used is selected based on the process title ID and the child index given. The high title ID must be "00040001" and the low title ID must be: low_title_id & 0xFF == child_index


## DLPSRVR:InitializeWithName

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000F0303] |
| 1 | Sharedmem size. |
| 2 | u8 Max number of clients. |
| 3 | Process Id |
| 4 | u8 Child index |
| 5 | Block buffer size? 0x40000 |
| 6 | Block buffer num? 0x2 |
| 7-12 | UTF-16 username |
| 13 | MoveHandleDescriptor for 2 handles |
| 14 | Shared mem handle |
| 15 | Event handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Same as Initialize, but also specifies a 0x18-byte long username to be used


## DLPSRVR:IsChild

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000E0040] |
| 1 | Process ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | bool, is a DLP child |

# Description
This uses command FS:GetProgramLaunchInfo to get the title ID of the given process ID. Then it checks that (high_title_id & 0xFFFFC000 == 0x40000) && (high_title_id & 0xFFFF == 0x1) (in other words, the high title ID must match 0x40001). If it matches, then it returns true, otherwise it returns false.


## DLPSRVR:SendWirelessRebootPassphrase

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000800C0] |
| 1-3 | 9-byte passphrase |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This sends the specified passphrase over the DLP UDS network to the clients.


## DLPSRVR:StartAccepting

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00050080] |
| 1 | bool, Is manual accept |
| 2 | u8 channel |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This creates the UDS network where the DLP child will be shared using NWMUDS:CreateNetwork2 (using the input channel, id8=0x55, local_comm_id=0x2710, max_nodes=max_clients+1) and NWMUDS:Bind (node_id=0xFFFF, data_channel=0x2)


## DLPSRVR:StartDistribution

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00070000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This begins distribution of the DLP child.
