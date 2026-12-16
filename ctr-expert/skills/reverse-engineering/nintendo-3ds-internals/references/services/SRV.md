# SRV — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 14 command pages, 5121 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## Aliases / redirects

- SRV:GetNotificationSemaphore → SRV:EnableNotification
- SRV:GetServiceSession → SRV:GetServiceHandle
- SRV:HasAccessToService → SRV:IsServiceRegistered
- SRV:Initialize → SRV:RegisterClient


## SRV:EnableNotification

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00020000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Translation descriptor: Copy handle 0x0 |
| 3 | Handle to semaphore signaled on process notification |

# Description
This creates and returns a semaphore handle which is released each time a notification is sent to the process.

Called from processes launched directly by the kernel, this also registers the process with an empty (and anyways irrelevant) service access control list.


## SRV:GetPort

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00080100] |
| 1-2 | 8-byte UTF-8 port name |
| 3 | Name length |
| 4 | Flags (non-zero: block until port is found, then return 0 instead of port handle) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 3 | Port handle |


## SRV:GetServiceHandle

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00050100] |
| 1-2 | 8-byte UTF-8 service name |
| 3 | Name length |
| 4 | Flags (bit0: if set, return an error immediately if the port is full, otherwise wait until it becomes available again) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 3 | Service handle |


## SRV:IsServiceRegistered

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000E00C0] |
| 1-2 | 8-byte UTF-8 service name |
| 3 | Name length |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8, 0 = not registered, 1 = registered |


## SRV:PublishAndGetSubscriber

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000D0040] |
| 1 | Notification ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Process ID Count |
| 3-62 | Subscriber Process IDs |

# Description
This fires a notification to subscribed processes, returning a list of up to 60 process IDs of subscribers that received the notification.


## SRV:PublishToSubscriber

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000C0080] |
| 1 | Notification ID, see Notifications |
| 2 | Flags (bit0: only fire if not already pending, bit1: do not report an error if there are more than 16 pending notifications) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This fires a notification to subscribed processes.


## SRV:ReceiveNotification

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000B0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Notification ID |

# Description
This returns the notificationID which was triggered, if any (see GetNotificationSemaphore).


## SRV:RegisterClient

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00010002] |
| 1 | Must be translate-header value 0x20. |
| 2 | The kernel writes the PID of the current process here. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description

Registers the given process ID for use of other srv: commands. Based on the process ID, srv: performs some rudimentary access control.

Internally sm-module just writes the input PID into the object associated with the user-process session-handle.


## SRV:RegisterPort

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000600C2] |
| 1-2 | 8-byte UTF-8 port name |
| 3 | Name length |
| 4 | 0x0 |
| 5 | Client port handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## SRV:RegisterService

# Request

  Header: Cmd=0x0003, Param=4, Xlat=0
- [2 words] 8-byte UTF-8 service name
- Name length
- Maximum sessions

# Response

  Header: Cmd=0x0003, Param=1, Xlat=2
- Result code
- handle descriptor for moving 1 handle(s)
- Handle<KServerPort> which will receive incoming connections to the service.

This function registers a new service which can be accessed using SRV:GetServiceHandle. The service manager will create a new client-server port pair, registering the client endpoint under the given name, and returning the server endpoint for the service to listen on for incoming connections.


## SRV:Subscribe

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00090040] |
| 1 | Notification ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This enables the specified notificationID for the current process.


## SRV:UnregisterPort

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000700C0] |
| 1-2 | 8-byte UTF-8 port name |
| 3 | Name length |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## SRV:UnregisterService

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000400C0] |
| 1-2 | 8-byte UTF-8 service name |
| 3 | Name length |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## SRV:Unsubscribe

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000A0040] |
| 1 | Notification ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This disables the specified notificationID for the current process.
