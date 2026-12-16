# PMDbg — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 3 command pages, 1348 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## Aliases / redirects

- PMDbg:LaunchTitle → PMDbg:LaunchApp
- PMDbg:LaunchTitleDebug → PMDbg:LaunchAppDebug


## PMDbg:LaunchApp

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00020140] |
| 1-4 | Program Info |
| 5 | Process launch flags (Internally orred with 0x3) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Wrapper for PMApp:LaunchTitle.


## PMDbg:LaunchAppDebug

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00010140] |
| 1-4 | Program Info |
| 5 | Process launch flags (Internally ORed with 0x1) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | N/A |
| 3 | Debug handle for the launched process from svcDebugActiveProcess |

# Description
This launches a title and opens a debug handle to its process. If a process is currently queued from launch flag 0x8, this will instead call and return the handle from RunQueuedProcess.

This returns result code 0xC8A05BF0 if an application is already running.


## PMDbg:RunQueuedProcess

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00030000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 3 | Debug handle for the launched process from svcDebugActiveProcess |

# Description
This starts the process last queued using launch flag 0x8.

This returns result code 0xD8A05804 if no process is queued or the queued process was terminated before launch.
