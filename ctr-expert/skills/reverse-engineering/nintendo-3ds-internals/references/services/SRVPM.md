# SRVPM — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 4 command pages, 1362 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## Aliases / redirects

- SRVPM:Initialize → SRVPM:PublishToProcess


## SRVPM:PublishToAll

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04020040 pre-7.0.0-13, 0x00020040 currently] |
| 1 | Notification ID, see Notifications |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## SRVPM:PublishToProcess

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04010042 pre-7.0.0-13, 0x00010042 currently] |
| 1 | Notification ID, see Notifications |
| 2 | 0x0 |
| 3 | Process Handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## SRVPM:RegisterProcess

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04030082 pre-7.0.0-13, 0x00030082 currently] |
| 1 | Process ID |
| 2 | Service count |
| 3 | ((count * 4) << 14) \| 0x2 |
| 4 | Pointer to service access control data |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This command registers a process with the service-manager, which includes registering the serviceaccesscontrol for the process which normally originates from the exheader.


## SRVPM:UnregisterProcess

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04040040 pre-7.0.0-13, 0x00040040 currently] |
| 1 | Process ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This command unregisters a process with the service-manager.
