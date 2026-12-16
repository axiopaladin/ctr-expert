# NDMU — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 22 command pages, 4845 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## NDMU:ClearHalfAwakeMacFilter

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00170000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## NDMU:EnterExclusiveState

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00010042] |
| 1 | Exclusive State (see here for values) |
| 2 | 0x20 |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## NDMU:GetCurrentState

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000A0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Current NDM State (see here for values) |


## NDMU:GetDaemonDisableCount

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000E0040] |
| 1 | Daemon (see here for values) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Current process disable count |
| 3 | Total disable count |


## NDMU:GetDefaultDaemons

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00160000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Daemon bit mask (see here for mask values) |

# Description
Gets the current default daemon bit mask. The default value is (DAEMONMASK_CEC | DAEMONMASK_FRIENDS)


## NDMU:GetRetryInterval

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00130000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Interval (default = 10) |


## NDMU:GetScanInterval

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00110000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Interval (default = 30) |


## NDMU:GetSchedulerDisableCount

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000F0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Current process disable count |
| 3 | Total disable count |


## NDMU:GetTargetState

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000B0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Target NDM State (see here for values) |


## NDMU:LeaveExclusiveState

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00020002] |
| 1 | 0x20 (process id) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## NDMU:LockState

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00040002] |
| 1 | 0x20 |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## NDMU:OverrideDefaultDaemons

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00140040] |
| 1 | Daemon bit mask (see here for mask values) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## NDMU:QueryExclusiveMode

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00030000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Current Exclusive State (see here for values) |


## NDMU:QueryStatus

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000D0040] |
| 1 | Daemon (see here for values) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Daemon status (see here for values) |


## NDMU:ResetDefaultDaemons

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00150000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## NDMU:ResumeDaemons

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00070040] |
| 1 | Daemon bit mask (see here for mask values) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## NDMU:ResumeScheduler

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00090000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## NDMU:SetRetryInterval

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00120040] |
| 1 | Interval (default = 10) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## NDMU:SetScanInterval

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00100040] |
| 1 | Interval (default = 30) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## NDMU:SuspendDaemons

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00060040] |
| 1 | Daemon bit mask (see here for mask values) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## NDMU:SuspendScheduler

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00080040] |
| 1 | 0 = Wait for completion, 1 = Perform in background |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## NDMU:UnlockState

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00050002] |
| 1 | 0x20 |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
