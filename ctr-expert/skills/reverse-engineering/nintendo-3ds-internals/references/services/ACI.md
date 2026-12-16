# ACI — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 6 command pages, 2532 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## ACI:FlushNetworkSetting

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04040000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Flush the network settings. To be called after ACI:UpdateNetworkSetting or ACI:RemoveNetworkSetting.


## ACI:GetConnectingNetworkEnableUPnP(bool)

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04A10000] |

# Response

| Index Word | Description |
|---|---|
| 1 | Result code |
| 2 | 0 = Disabled, 1 = Enabled(?). |

# Description
If disabled UPnP return 0.
If enabled UPnP return 1.(?)
# Example

Handle share_ac_handle;

u32* cache_buffer = getThreadCommandBuffer();

srvGetServiceHandle(&share_ac_handle, "ac:i");

cache_buffer[0] = IPC_MakeHeader(0x4A1, 0, 0); // 0x04A20000
		
svcSendSyncRequest(share_ac_handle);

printf("Result : 0x%lx", cache_buffer[1]);

printf("MTU value : %ld", cache_buffer[2]);

svcCloseHandle(share_ac_handle);


## ACI:GetConnectingNetworkMtu

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04A20000] |

# Response

| Index Word | Description |
|---|---|
| 1 | Result code |
| 2 | MTU value. |

# Description
Return the current access point to MTU value.
If the 3DS is connected to the internet, return the current access point's MTU value.
If the 3DS isn't connected to the internet, return the last connected access point's MTU value.
(If the 3DS has never connected to any access point return to 0)

# Example

Handle share_ac_handle;

u32* cache_buffer = getThreadCommandBuffer();

srvGetServiceHandle(&share_ac_handle, "ac:i");

cache_buffer[0] = IPC_MakeHeader(0x4A2, 0, 0); // 0x04A20000
		
svcSendSyncRequest(share_ac_handle);

printf("Result : 0x%lx", cache_buffer[1]);

printf("MTU value : %ld", cache_buffer[2]);

svcCloseHandle(share_ac_handle);


## ACI:GetNetworkProxyEnable

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x045F0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | 1 if the proxy is enabled |

# Description
Gets if the proxy is enabled for the loaded network


## ACI:GetNetworkSetting Crc

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04090000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | The network CRC |

# Description
Gets the loaded network's CRC.


## ACI:RemoveNetworkSetting

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x4030040] |
| 1 | Network setting ID (0x0-0x2) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Deletes connection settings in given slot.
