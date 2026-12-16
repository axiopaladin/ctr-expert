# PMApp — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 13 command pages, 6632 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## Aliases / redirects

- PMApp:GetResourceLimitMax → PMApp:GetAppResourceLimit
- PMApp:GetTitleProgramID → PMApp:GetTitleExheaderFlags
- PMApp:LaunchFIRMSetParams → PMApp:LaunchFIRM
- PMApp:SetResourceLimit → PMApp:SetAppResourceLimit
- PMApp:TerminateAll → PMApp:TerminateLastLaunched
- PMApp:TerminateLastLaunched → PMApp:TerminateApplication
- PMApp:TerminateNonEssential → PMApp:PrepareForReboot
- PMApp:TerminateProcessId → PMApp:TerminateProcess
- PMApp:TerminateProcessTID → PMApp:TerminateTitle


## PMApp:GetAppResourceLimit

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000B0140] |
| 1 | 0 |
| 2 | Resource limit type (9) |
| 3 | 0 |
| 4-5 | u64, 0 |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-3 | s64, Resource limit value. |

# Description
Interface for svcGetResourceLimitLimitValues. Resource limit type must be set to 9, meaning "Max CPU time" (see KResourceLimit). If the parameters are not set exactly as listed, the command will return the not-implemented result code 0xD8E05BF4.


## PMApp:GetFIRMLaunchParams

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00070042] |
| 1 | Size |
| 2 | (Size << 4) \| 0xC |
| 3 | FIRM Parameters Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
The size is clamped to 0x1000-bytes, then the mapped buffer for FIRM launch parameters is copied to the output buffer.


## PMApp:GetTitleExheaderFlags

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00080100] |
| 1-4 | Program Info |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-3 | ARM11 Local System Capabilities bytes 0x8-0xF |
| 4-5 | System Control Info bytes 0x8-0xF |

# Description
This outputs the ARM11 Local System Capabilities "Core Version", "Flag1 and Flag2", "Flag0", and "Priority" fields. In newer PM-module versions, this also outputs the System Control Info "Reserved", "Flag", and "Remaster Version" fields.

This returns result code 0xC8A05801 if PMApp:PrepareForReboot has been called.


## PMApp:LaunchFIRM

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00020082] |
| 1 | FIRM Title ID Low |
| 2 | Size |
| 3 | (Size << 4) \| 0xA |
| 4 | FIRM Parameters Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is the same as SetFIRMLaunchParams, except this also triggers launching FIRM via svcKernelSetState after copying the parameter data.


## PMApp:LaunchTitle

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00010140] |
| 1-4 | Program Info |
| 5 | Process launch flags |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Process ID (set only if flag 0x1 not set) |

# Description
This launches the specified title.

This returns result code 0xC8A05801 if PMApp:PrepareForReboot has been called, and 0xC8A05BF0 if the application flag is set and an application is already running.

# Launch Flags

| Bit | Bit Mask | Description |
|---|---|---|
| 0 | 0x1 | Normal application. |
| 1 | 0x2 | Load exheader dependencies. |
| 2 | 0x4 | On termination, publish SRV notification "0x110 + (value in bits 4-7)". |
| 3 | 0x8 | Queue execution until RunQueuedProcess call. |
| 4-7 | 0xF0 | Variation of signal 0x110 to send if bit 2 (0x4) is set. |
| 16 | 0x10000 | Use update title if through LaunchTitleUpdate. Otherwise has no use. |


## PMApp:LaunchTitleUpdate

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000D0240] |
| 1-4 | Program Info for main title |
| 5-8 | Program Info for update title |
| 9 | Process launch flags (ORed with 0x10000 internally) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This launches a title, also applying an update patch title.

This returns result code 0xC8A05801 if PMApp:PrepareForReboot has been called, 0xC8A05BF0 if an application is already running, and 0xD8E05802 if flag 0x1 is not set.


## PMApp:PrepareForReboot

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00060082] |
| 1-2 | u64, Timeout |
| 3 | 0x20 |
| 4 | Process ID (Filled automatically by ARM11 kernel) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This terminates the process with ID 4 (PXI) and all other processes that are not FIRM sysmodules or depended on by the calling process. It then sends SRV notification 0x179 to the calling process.

This returns result code 0xC8A05801 if it has already been called.


## PMApp:SetAppResourceLimit

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000A0140] |
| 1 | 0 |
| 2 | Resource limit type (9) |
| 3 | Resource limit value. |
| 4-5 | u64, 0 |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Interface for svcSetResourceLimitValues. Resource limit type must be set to 9, meaning "Max CPU time" (see KResourceLimit). If the parameters are not set exactly as listed, or when the input reslimit-value is higher than the maximum allowed value(from PM-module state), the command will return result code 0xD8E05BF4.


## PMApp:SetFIRMLaunchParams

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00090042] |
| 1 | Size |
| 2 | (Size << 4) \| 0xA |
| 3 | FIRM Parameters Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
The size is clamped to 0x1000-bytes, then the input buffer is copied to the mapped buffer for FIRM launch parameters. When the size is less than 0x1000-bytes, then the remainder of the mapped buffer which was not copied to is cleared.


## PMApp:TerminateApplication

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00030080] |
| 1-2 | u64, Timeout |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This terminates the currently running application, marked by launch flag 0x1.

This returns result code 0xC8A05801 if PMApp:PrepareForReboot has been called.


## PMApp:TerminateProcess

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000500C0] |
| 1 | Process ID |
| 2-3 | u64, Timeout |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This terminates the process with the specified process ID. If the timeout value is not 0 and PMApp:PrepareForReboot has been called, the command returns error 0xC8A05801.


## PMApp:TerminateTitle

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00040100] |
| 1-2 | u64, Program ID |
| 3-4 | u64, Timeout |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This terminates all processes which have the specified titleID. If the timeout value is not 0 and PMApp:PrepareForReboot has been called, the command returns error 0xC8A05801.


## PMApp:UnregisterProcess

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000C0080] |
| 1-2 | u64, Program ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This unregisters the process from PM, internally closing its handle to the process and removing the process's data entry.
