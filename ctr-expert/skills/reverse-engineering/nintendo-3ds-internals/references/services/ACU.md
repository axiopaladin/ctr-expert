# ACU — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 9 command pages, 4923 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## ACU:GetAPSSIDList

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x003C0042] |
| 1 | Size |
| 2 | (Size<<4) \| 12 |
| 3 | Pointer to output structure |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Output Structure

| Offset | Size | Description |
|---|---|---|
| 0x0 | 0x2 | Total AP entries |
| 0x2 | 0x2 | ? |
| 0x4 | Totalentries*0x24 | This is the AP entries: entry+0 = unknown, +4 = 0x20-byte SSID field. |

The APs from the wifi configuration is listed first, following those APs is the hotspot.conf APs.


## ACU:GetConnectingSecurityMode

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00330000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | SecurityMode: 0 = Open Authentication, 1 = WEP 40-bit, 2 = WEP 104-bit, 3 = WEP 128-bit, 4 = WPA TKIP, 5 = WPA2 TKIP, 6 = WPA AES, 7 = WPA2 AES |

# Description
Gets the security mode of the wifi the 3ds is currently connected to.


## ACU:GetConnectingSsidLength

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00350000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Length |

# Description
Gets the length of the SSID of the WiFi the 3DS is currently connected to.


## ACU:GetCurrentAPInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000E0042] |
| 1 | Size |
| 2 | Value 0x20 (processID header) |
| 3 | ProcessID set by the ARM11 kernel. |

The following is located 0x100-bytes after the beginning of the above command buffer:

| Index Word | Description |
|---|---|
| 0 | (Size<<14) \| 2 |
| 1 | Pointer to output AP info structure |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# AP info structure

| Offset | Size | Description |
|---|---|---|
| 0x0 | 0x4 | SSID length |
| 0x4 | 0x20 | SSID |
| 0x24 | 0x6 | BSSID |
| 0x2A | 0x2 | Padding? |
| 0x2C | 0x2 | ? |
| 0x2E | 0x2 | ? |
| 0x30 | 0x1 | ? |
| 0x31 | 0x1 | ? |
| 0x32 | 0x2 | ? |

# Description
This obtains info for the wifi AP which the system is currently connected to.


## ACU:GetCurrentNZoneInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00100042] |
| 1 | Size |
| 2 | Value 0x20 (processID header) |
| 3 | ProcessID set by the ARM11 kernel. |

The following is located 0x100-bytes after the beginning of the above command buffer:

| Index Word | Description |
|---|---|
| 0 | (Size<<14) \| 2 |
| 1 | Pointer to output Nintendo Zone info structure |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Output NZone Structure

| Offset | Size | Description |
|---|---|---|
| 0x0 | 0x34 | AP info from ACU:GetCurrentAPInfo |
| 0x34 | 0x4 | SSID length? |
| 0x38 | 0x20 | SSID |
| 0x58 | 0xA | ApNum |
| 0x62 | 0x1 | ? |
| 0x63 | 0x5 | ? |
| 0x68 | 0x18 | UTF-8 ServiceName? |
| 0x80 | 0x20 | Network encryption key |
| 0xA0 | 0x1 | ? |
| 0xA1 | 0x1 | ? |
| 0xA2 | 0x1 | ? |
| 0xA3 | 0x1 | ? |


## ACU:GetNZoneApNumService

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00110042] |
| 1 | Size |
| 2 | Value 0x20 (processID header) |
| 3 | ProcessID set by the ARM11 kernel. |

The following is located 0x100-bytes after the beginning of the above command buffer:

| Index Word | Description |
|---|---|
| 0 | (Size<<14) \| 2 |
| 1 | Pointer to output info structure |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Output NZone Info Structure

| Offset | Size | Description |
|---|---|---|
| 0x0 | 0xA | ApNum |
| 0xA | 0x2 | Padding? |
| 0xC | 0x18 | UTF-8 ServiceName? |


## ACU:GetWifiStatus

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000D0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Output connection type: 0 = none, 1 = Slot 1, 2 = Slot 2, 4 = Slot 3, 16 = Nintendo Zone AP |

# Description
This obtains whether the system is using wifi(Internet/local). When the hardware wifi switch is set to off, or when the system is connecting to the Internet, this returns error-code 0xE0A09D2E.


## ACU:IsConnected

# Request

- Header code [0x003E0042]
- Process ID of target process to check (or zero, see description)
- process ID descriptor (0x20) + placeholder process ID word

# Response

- Header code [0x003E0080]
- Result code
- bool, target process is connected

# Description
Checks whether or not the target process has connected via ACU:ConnectAsync. If a specific process ID is specified, this checks if the associated process has connected. When the input process ID is zero, this performs the same check for the current process.


## ACU:SetClientVersion

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00400042] |
| 1 | The client version |
| 2 | Must be translate-header value 0x20. |
| 3 | The kernel writes the PID of the current process here. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Sets the ACU Client Version.
