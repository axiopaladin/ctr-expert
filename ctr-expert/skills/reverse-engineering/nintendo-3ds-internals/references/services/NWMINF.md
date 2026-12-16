# NWMINF — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 3 command pages, 1587 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## NWMINF:ConnectToAP

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x0008....] |
| 1-8 | SSID |
| 9 | SSID length |
| 10-11 | 6-byte AP MAC address |
| 12 | AP channel |
| 13 | ? |
| 14 | Event handle. This is probably signaled once the system finishes connecting to the AP? |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Calls same code as NWMINF:ConnectToEncryptedAP but with an all-zero encryption struct.


## NWMINF:ConnectToEncryptedAP

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00070742] |
| 1-8 | SSID |
| 9 | SSID length |
| 10-11 | 6-byte AP MAC address |
| 12 | AP channel |
| 13-29 | 0x44-byte encryption structure |
| 30 | Value 0x0 |
| 31 | Event handle. This is probably signaled once the system finishes connecting to the AP? |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Encryption structure

| Offset | Size | Description |
|---|---|---|
| 0x0 | 0x1 | ? |
| 0x1 | 0x1 | ? |
| 0x2 | 0x1 | ? |
| 0x3 | 0x1 | ? |
| 0x4 | 0x20 | This is the WPA PSK / network encryption key. |
| 0x24 | 0x20 | Usually zero. |


## NWMINF:RecvBeaconBroadcastData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000603C4] |
| 1 | Output buffer max size |
| 2-14 | Input ScanInputStruct. |
| 15 | u32, unknown |
| 16 | Value 0x0 |
| 17 | Input handle |
| 18 | (Size<<4) \| 12 |
| 19 | Output BeaconDataReply buffer ptr |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This returns beacon data for all wifi beacons received by this system.
