# PTMSYSM — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 9 command pages, 3716 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## Aliases / redirects

- PTMSYSM:CheckNew3DS → PTM:CheckNew3DS


## PTMSYSM:ClearSoftwareClosedFlag

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08100000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is an abstraction for MCURTC:SetSoftwareClosedFlag, used by Home Menu after the "Software closed" dialog has been displayed to clear the flag.

See also PTMSYSM:GetSoftwareClosedFlag.


## PTMSYSM:ConfigureNew3DSCPU

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08180040] |
| 1 | u8 value |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This just uses svcKernelSetState with Type10 where Param0=.

This command is implemented in the Old3DS PTM sysmodule too, but the above type is only implemented in the New3DS ARM11-kernel.

This is used by NS.


## PTMSYSM:GetInfoLEDStatus

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08030000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8 output notification LED status |

# Description
This is a wrapper for MCURTC:GetInfoLEDStatus.


## PTMSYSM:GetSoftwareClosedFlag

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x080F0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | bool flag |

# Description
This is an abstraction for MCURTC:GetSoftwareClosedFlag, used by Home Menu to determine if "Software closed" dialog was requested by the last FIRM and should now be displayed. This screen looks similar to the normal power off screen (HOME to return to menu, POWER to continue shutdown).


## PTMSYSM:LaunchFIRMRebootSystem

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04090080] |
| 1-2 | u64, timeout passed to PMApp:TerminateNonEssential. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This uses PMApp:PrepareForReboot with the input timeout. This then uses svcKernelSetState with Type1 and Param0-Param3 = 0. Then this uses svcKernelSetState with Type3 where Param0=1 to trigger copying the ARM11 kernel FIRM parameters buffer to FCRAM+0, then svcKernelSetState with Type7 is used to trigger a hardware system reboot via the MCU.


## PTMSYSM:NotifyPlayEvent

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x080E0140] |
| 1 | Type? |
| 2-3 | u64 ProgramID |
| 4-5 | u64 Timestamp |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This updates the play-log stored in the PTM Savegame PlayHistory.dat. This is used when applications/applets are launched/closed.


## PTMSYSM:SetBatteryEmptyLEDPattern

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08040040] |
| 1 | Parameter data passed to MCURTC:SetBatteryEmptyLEDPattern. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is a wrapper for MCURTC:SetBatteryEmptyLEDPattern.


## PTMSYSM:SetInfoLEDPattern

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08010640] |
| 1-26 | These parameters are passed to MCURTC:SetInfoLEDPattern. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is a wrapper for command MCURTC:SetInfoLEDPattern. The news module uses this PTM command for controlling the notification LED, the news module doesn't use any of the other PTMSYSM LED commands. The news module uses this command during initialization, prior to handling any service commands.


## PTMSYSM:SetInfoLEDPatternHeader

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08020040] |
| 1 | Parameter data passed to MCURTC:SetInfoLEDPatternHeader. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is a wrapper for MCURTC:SetInfoLEDPatternHeader.
