# APT — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 92 command pages, 40808 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## Aliases / redirects

- APT:A → NS_and_APT Services#APT:A
- APT:CheckNew3DSApp → APT:GetTargetPlatform
- APT:GetScreencapPostPermission → APT:GetScreenCapturePostPermission
- APT:GetSignalType → APT:InquireNotification
- APT:S → NS_and_APT Services#APT:S
- APT:SetScreencapPostPermission → APT:SetScreenCapturePostPermission
- APT:U → NS_and_APT Services#APT:U


## APT:AppletUtility

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x004B00C2] |
| 1 | Utility |
| 2 | Input Size |
| 3 | Output Size |
| 4 | Translation descriptor: (Input Size << 14) |
| 5 | void*, Input |

The following is located 0x100-bytes after the beginning of the above command buffer:

| Index Word | Description |
|---|---|
| 0 | (Output Size << 14) \| 2 |
| 1 | void*, Output |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Applet Result |

# Utility

| ID | Description |
|---|---|
| 0 | void ClearPowerButtonState() |
| 1 | ? |
| 2 | Sets current applet slot to Home Menu? |
| 3 | void ClearExclusiveControl() |
| 4 | void SleepIfShellClosed() |
| 5 | void LockTransition(u32 transition) |
| 6 | bool TryLockTransition(u32 transition) |
| 7 | void UnlockTransition(u32 transition) |
| 10 | void StartExitTask() |
| 11 | void SetInitialSenderId(u32 id) |
| 12 | void SetPowerButtonClick() |
| 16 | void UnlockCartAndSdSlot(bool unlocked) (Prevents a "card removed" error when passing true) |
| 17 | ? |
| 18 | ? |


## APT:CancelApplication

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001D0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## APT:CancelLibraryApplet

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x003B0040] |
| 1 | u8, Application Exiting (0 = not exiting, 1 = exiting) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## APT:CancelParameter

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000F0100] |
| 1 | u8, Check Sender (0 = don't check, 1 = check) |
| 2 | Sender AppID |
| 3 | u8, Check Receiver (0 = don't check, 1 = check) |
| 4 | Receiver AppID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8, Status (0 = failure due to no parameter data being available, or the above enabled fields don't match the fields in NS state, 1 = success) |

# Description
When parameter data is available, and when the above specified fields match the ones in NS state (for the ones where the checks are enabled), this clears the flag which indicates that parameter data is available (same flag cleared by APT:ReceiveParameter).


## APT:CheckNew3DS

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x01020000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8, Status (0 = Old 3DS, 1 = New 3DS) |

# Description
Wrapper for PTMSYSM:CheckNew3DS.


## APT:CloseApplication

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00270044] |
| 1 | Parameters Size |
| 2 | 0x0 |
| 3 | Handle Parameter |
| 4 | (Parameters Size << 14) \| 2 |
| 5 | void*, Parameters |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## APT:CloseLibraryApplet

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00280044] |
| 1 | Parameters Size |
| 2 | 0x0 |
| 3 | Handle Parameter |
| 4 | (Parameters Size << 14) \| 2 |
| 5 | void*, Parameters |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## APT:CloseSystemApplet

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00290044] |
| 1 | Parameters Size |
| 2 | 0x0 |
| 3 | Handle Parameter |
| 4 | (Parameters Size << 14) \| 2 |
| 5 | void*, Parameters |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## APT:CountRegisteredApplet

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00080000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Registered Applet Count |


## APT:DebugFunc

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001000C2] |
| 1 | Function |
| 2 | Input Size |
| 3 | Output Size |
| 4 | (Input Size << 14) \| 0x402 |
| 5 | void*, Input |

The following is located 0x100-bytes after the beginning of the above command buffer:

| Index Word | Description |
|---|---|
| 0 | (Output Size << 14) \| 2 |
| 1 | void*, Output |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Debug Result |


## APT:DoApplicationJump

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00320084] |
| 1 | Parameter Size (capped to 0x300) |
| 2 | HMAC Size (capped to 0x20) |
| 3 | (Parameter Size << 14) \| 2 |
| 4 | void*, Parameter |
| 5 | (HMAC Size << 14) \| 0x802 |
| 6 | void*, HMAC |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
The input buffers are handled the same way as APT:StartApplication. This also terminates the currently running application/applet.


## APT:Enable

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00030040] |
| 1 | AppletAttr |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## APT:Finalize

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00040040] |
| 1 | AppID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## APT:FinishPreloadingLibraryApplet

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00170040] |
| 1 | AppID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## APT:GetAppletInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00060040] |
| 1 | AppID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-3 | u64, Title ID |
| 4 | MediaType |
| 5 | u8, Registered (0 = not registered, 1 = registered) |
| 6 | u8, Loaded (0 = not loaded, 1 = loaded) |
| 7 | AppletAttr |

# Description
This returns info for the specified app(let). It seems when the app(let) for the specified AppID isn't running, error 0xC880CFFA is returned.


## APT:GetAppletManInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00050040] |
| 1 | AppletPos |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | AppletPos |
| 3 | Requested AppID |
| 4 | Home Menu AppID |
| 5 | Current AppID |


## APT:GetAppletProgramInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x004D0080] |
| 1 | AppID / Program ID Low |
| 2 | Flags |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u16, Title Version (from AMNet:ListTitles, only returns version & 0xFC00 as of the NS title-version for 9.3.0-X) |

# Flags

| Bit Mask | Description |
|---|---|
| 0x1 | When set, this enables using AMNet:ListTitles with MediaType = NAND. |
| 0x2 | When set, this enables using AMNet:ListTitles with MediaType = SD. |
| 0x4 | When set, this enables using AMNet:ListTitles with MediaType = gamecard. |
| 0x10 | When set, the Program ID is determined via the input AppID. When clear, Program ID Low = input cmdword[1], with the Program ID High determined by the following bit masks. |
| 0x20 | This bit mask must be set when bit mask 0x10 is not set, otherwise an error is returned. |
| 0x100 | This is used when bit mask 0x10 is clear and bit mask 0x20 is set. When this is clear, Program ID High = 0x00040000, otherwise Program ID High = 0x00040010. |

# Description
This returns the title-version for the specified applet/application. NS will attempt to use AMNet:ListTitles for each MediaType when the bit mask for the MediaType is enabled, in the following order: NAND, SD, and Gamecard.


## APT:GetApplicationCpuTimeLimit

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00500040] |
| 1 | 1 (see here) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Syscore CPU time percentage |

# Description
This gets the amount of syscore CPU time available to the running application, see here.


## APT:GetApplicationRunningMode

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x01030000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8, Application Running Mode |

# Description
This outputs a value based on whether the system is running using New 3DS CPU speed and whether the application is registered with APT (see APT:Enable).

Using New 3DS CPU speed (i.e. modes 2 and 4) seems to be known as running as an "ext application" (probably for "extended application").

# Application Running Mode

| Value | Description |
|---|---|
| 0 | No application is running |
| 1 | Old 3DS CPU speed, registered with APT |
| 2 | New 3DS CPU speed, registered with APT |
| 3 | Old 3DS CPU speed, not registered with APT |
| 4 | New 3DS CPU speed, not registered with APT |


## APT:GetAttribute

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000A0040] |
| 1 | AppID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | AppletAttr |


## APT:GetCaptureInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x004A0040] |
| 1 | Size |

The following is located 0x100-bytes after the beginning of the above command buffer:

| Index Word | Description |
|---|---|
| 0 | (Size << 14) \| 2 |
| 1 | void*, CaptureBufferInfo |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This command loads the data set by APT:SendCaptureBufferInfo, this command is similar to APT:ReceiveCaptureBufferInfo. The input size is clamped to 0x20-bytes by NS. The NS state buffer data is then copied to the output buffer.


## APT:GetLastSignaledAppletId

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00070000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | AppID |


## APT:GetLockHandle

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00010040] |
| 1 | Flags |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | AppletAttr |
| 3 | APT State (bit0 = Power Button State, bit1 = Order To Close State) |
| 4 | 0x0 (translation descriptor) |
| 5 | Lock Handle |


## APT:GetPreparationState

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00130000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | AppletPreparationState |


## APT:GetProgramID

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00580002] |
| 1 | 0x20 |
| 2 | Process ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-3 | u64, Program ID |

# Description
This calls FS:GetProgramLaunchInfo and returns the Program ID if found. If not, this returns 0.


## APT:GetProgramIdOnApplicationJump

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00330000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-3 | u64, Current Program ID |
| 4 | Current MediaType |
| 5-6 | u64, Target Program ID |
| 7 | Target MediaType |


## APT:GetProgramInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00480100] |
| 1-4 | Program Info |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8, System Mode |
| 3 | FIRM Program ID Low |

# Description
This obtains info mainly used for launching FIRM. For TWL titles, the output Program ID Low is 0x102 for TWL_FIRM, however for CTR titles this is loaded from the first 4-bytes of the exheader_arm11systemlocalcaps.flags("Core Version"). For non-TWL titles when a certain NS state flag is set, the output flag is the value from config-mem APPMEMTYPE.


## APT:GetScreenCapturePostPermission

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00560000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | The screenshot posting permission |

# Description
This returns whether or not screenshots may be posted on Miiverse.

| Value | Description |
|---|---|
| 1 | the user has no explicit setting |
| 2 | screenshot posting to Miiverse is enabled |
| 3 | screenshot posting to Miiverse is disabled |


## APT:GetSharedFont

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00440000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Map Address |
| 4 | Shared Memory Handle |


## APT:GetStartupArgument

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00510080] |
| 1 | Parameter Size (capped to 0x300 or 0x1000 depending on different system version) |
| 2 | StartupArgumentType |

The following is located 0x100-bytes after the beginning of the above command buffer:

| Index Word | Description |
|---|---|
| 0 | (Parameter Size << 14) \| 2 |
| 1 | void*, Parameter |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8, Exists (0 = does not exist, 1 = exists) |


## APT:GetTargetPlatform

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x01010000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8, Target Platform (0 = Old 3DS, 1 = New 3DS) |

# Description
This writes an output u8 to cmdreply indexword[2]. This uses PTMSYSM:CheckNew3DS. When a certain NS state field is non-zero, the output value is zero, otherwise the output is from PTMSYSM:CheckNew3DS. Normally this NS state field is zero, however this state field is set to 1 when APT:PrepareToStartApplication is used with flags bit8 is set.


## APT:GetWirelessRebootInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00450040] |
| 1 | Size |

The following is located 0x100-bytes after the beginning of the above command buffer:

| Index Word | Description |
|---|---|
| 0 | (Size << 14) \| 2 |
| 1 | Output Buffer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Same as NSS:SetWirelessRebootInfo except this loads the data instead. The state flag set by NSS:SetWirelessRebootInfo must have bit0 set, otherwise the output buffer is just cleared without copying any data.

This is used by DLP-child titles.


## APT:GlanceParameter

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000E0080] |
| 1 | AppID |
| 2 | Parameter Size (max is 0x1000) |

The following is located 0x100-bytes after the beginning of the above command buffer, as a static buffer descriptor receiving the static buffer in the response: 

| Index Word | Description |
|---|---|
| 0 | (Parameter Size << 14) \| 2 |
| 1 | void*, Parameter Output |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x000E0104] |
| 1 | Result code |
| 2 | Sender AppID |
| 3 | Command |
| 4 | Actual Parameter Size |
| 5 | 0x0 |
| 6 | Handle Parameter |
| 7 | (Actual Parameter Size << 14) \| 2 (static buffer descriptor) |
| 8 | void*, Parameter to send |

# Description
This is exactly the same as APT:ReceiveParameter (except for the word value prior to the output handle), except this will not clear the flag (except when responseword[3] == 8 || responseword[3] == 9) in NS state. Thus, the parameter data can still be loaded via APT:ReceiveParameter/APT:GlanceParameter after using this command, except when responseword[3] is one of the above values.


## APT:HardwareResetAsync

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x004E0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## APT:Initialize

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00020080] |
| 1 | AppID |
| 2 | AppletAttr |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | 0x04000000 (translation descriptor) |
| 3 | Notification Event Handle (call APT:InquireNotification when triggered) |
| 4 | Resume Event Handle (triggered at start of execution and when returning to app from home menu) |

# Description
The AppletAttr AppletPos must not be larger than 6, otherwise NS calls svcBreak. AppletAttr bitmask 0x20000000 must not be set when the AppletAttr AppletPos == POS_SYS and using this command via APT:U, otherwise NS calls svcBreak.


## APT:InquireNotification

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000B0040] |
| 1 | AppID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Notification |


## APT:IsRegistered

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00090040] |
| 1 | AppID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8 output: 0 = not registered, 1 = registered. |

# Description
This returns whether the specified AppID is registered with NS yet. An AppID is "registered" once the process associated with the AppID uses APT:Enable. Home-menu uses this command to determine when the launched process is running and to determine when to stop using GSP etc, while displaying the "Nintendo 3DS" loading screen.


## APT:IsStandardMemoryLayout

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x01040000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8, Standard Memory Layout (0 = non-standard, 1 = standard) |

# Description
On Old3DS, this returns 1 if the current APPMEMTYPE is 0, for 64MB mode. On New3DS, this returns 1 if the current APPMEMTYPE isn't 7, for 178MB mode.


## APT:IsTitleAllowed

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x01050100] |
| 1-4 | ProgramInfo |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code, hard-coded to always return 0 with 10.4.0-X. |
| 2 | u8, Allowed (0 = not allowed, 1 = allowed) |

# Description
Gets whether a title is allowed for launch.

As of 10.4.0-29, USA+EUR IronFall v1.0 and v1.1 are the only titles to be blocked. See here for implementation details. The table used with this as of 10.4.0-29 just contains , with value 0x1 at entry+4 for each one.

11.1.0-34 added a minimum version requirement to "SmileBasic" (7 for JPN, 2 for USA); and a special case for "Animal Crossing New Leaf", to prevent the game from being run without the major "Welcome Amiibo" update installed if the save is already converted to the Welcome Amiibo format.

11.6.0-39 added all three regions of "Flipnote Studio 3D".

If this command returns an error, Home Menu will handle that the exact same way as if the output u8 was value 0(one way this could happen is if v10.4 Home Menu is installed with a pre-v10.4 NS).


## APT:JumpToApplication

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00240044] |
| 1 | Parameters Size |
| 2 | 0x0 |
| 3 | Handle Parameter |
| 4 | (Parameters Size << 14) \| 2 |
| 5 | void*, Parameters |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## APT:JumpToHomeMenu

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002C0044] |
| 1 | Parameters Size |
| 2 | 0x0 |
| 3 | Handle Parameter |
| 4 | (Parameters Size << 14) \| 2 |
| 5 | void*, Parameters |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## APT:LeaveHomeMenu

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002E0044] |
| 1 | Parameters Size |
| 2 | 0x0 |
| 3 | Handle Parameter |
| 4 | (Parameters Size << 14) \| 2 |
| 5 | void*, Parameters |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## APT:LeaveResidentApplet

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00300044] |
| 1 | Parameters Size |
| 2 | 0x0 |
| 3 | Handle Parameter |
| 4 | (Parameters Size << 14) \| 2 |
| 5 | void*, Parameters |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is stubbed: this just returns 0 after verifying the cmd/translate headers.


## APT:LoadSysMenuArg

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00360040] |
| 1 | Output Size |

The following is located 0x100-bytes after the beginning of the above command buffer:

| Index Word | Description |
|---|---|
| 0 | (Output Size << 14) \| 2 |
| 1 | void*, Output Buffer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Same as APT:StoreSysMenuArg except for reading the data from the FIRM-launch param-buf in NS state.


## APT:MapProgramIdForDebug

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001100C0] |
| 1 | AppID |
| 2-3 | u64, Program ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This writes the specified programID to a NS programID array, to the entry which has the specified AppID. This also sets a NS mediatype field to value zero for NAND.


## APT:NotifyToWait

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00430040] |
| 1 | AppID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This function is a stub in the NS module. It does nothing and always returns 0.


## APT:OrderToCloseApplication

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00210000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## APT:OrderToCloseSystemApplet

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002A0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## APT:PreloadLibraryApplet

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00160040] |
| 1 | AppID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## APT:PreloadResidentApplet

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00380040] |
| 1 | AppID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is stubbed: this just returns 0.


## APT:PrepareToCloseApplication

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00220040] |
| 1 | u8, Cancel Preload (0 = don't cancel, 1 = cancel) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## APT:PrepareToCloseLibraryApplet

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002500C0] |
| 1 | u8, ? |
| 2 | u8, Caller Exiting (0 = not exiting, 1 = exiting) |
| 3 | u8, Jump to Home (0 = don't jump, 1 = jump) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## APT:PrepareToCloseSystemApplet

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00260000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## APT:PrepareToDoApplicationJump

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00310100] |
| 1 | u8, Flags |
| 2-3 | u64, Program ID |
| 4 | MediaType |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Flags

| Value | Description |
|---|---|
| 0 | The input parameters are used. |
| 1 | The parameters from the NS state are used. |
| 2 | The parameters already set for the application AppID (0x300) are used. |

# Description
After initializing Program ID/MediaType fields/etc, this then uses PTMSYSM:NotifyPlayEvent and PMApp:LaunchTitle (in some cases these two commands aren't used however).


## APT:PrepareToJumpToApplication

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00230040] |
| 1 | u8, Applet Exiting (0 = not exiting, 1 = exiting) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## APT:PrepareToJumpToHomeMenu

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002B0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## APT:PrepareToLeaveHomeMenu

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002D0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## APT:PrepareToLeaveResidentApplet

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002F0040] |
| 1 | u8, Caller Exiting (0 = not exiting, 1 = exiting) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is stubbed: this just returns 0.


## APT:PrepareToStartApplication

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00150140] |
| 1-4 | Program Info |
| 5 | u8 (changed to u32 with 8.0.0-18), Flags (usually zero, when zero, NS writes a title-info struct with Program ID = ~0 and MediaType = NAND to the FIRM parameters structure) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
When the input title-info programID is zero, NS will load the actual programID via AMNet:GetTitleIDList. After doing some checks with the programID, NS will then set a NS state flag to value 1, then set the programID for AppID 0x300(application) to the input programID(or the one from GetTitleIDList). A mediatype field in NS state is also set to the input mediatype value(other state fields are set at this point as well).

With 8.0.0-18, NS will set an u8 NS state field to value 1 when input flags bit8 is set. This is used with the PTMSYSM 0x040A0000 command code in NS, mentioned here. Note that the value of that NS state field is unreliable: as of the Home Menu version for system-version 9.8.0-25 the Home Menu code still writes to the flags field for this APT:PrepareToStartApplication command with an u8. Hence, the bit8 value that gets sent to NS is whatever was previously stored in the Home Menu thread-local-storage.


## APT:PrepareToStartLibraryApplet

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00180040] |
| 1 | AppID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## APT:PrepareToStartNewestHomeMenu

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001A0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## APT:PrepareToStartResidentApplet

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00390040] |
| 1 | AppID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is stubbed: this just returns 0.


## APT:PrepareToStartSystemApplet

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00190040] |
| 1 | AppID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## APT:Reboot

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00490180] |
| 1-4 | Program Info for the title which will be run under the launched FIRM. |
| 5 | u8, FIRM Launch Memory Flags |
| 6 | FIRM Title ID Low |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This triggers a FIRM launch. Normally the input Title ID from the 0x10-byte structure is written to the FIRM parameter buffer, however this is skipped when this Title ID matches the TIDs for AppID 0x101, 0x103, or 0x104 (AppID 0x104 is only checked here on older NS versions however).


## APT:ReceiveCaptureBufferInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00410040] |
| 1 | Size |

The following is located 0x100-bytes after the beginning of the above command buffer:

| Index Word | Description |
|---|---|
| 0 | (Size << 14) \| 2 |
| 1 | void*, CaptureBufferInfo |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Actual Size |

# Description
This command loads the data set by APT:SendCaptureBufferInfo. The input size is clamped to 0x20-bytes by NS, then this size is clamped to the size for the NS state buffer. The NS state buffer data is copied to the output buffer, (when the clamped size is not zero) then the size field for the state buffer is set 0.


## APT:ReceiveDeliverArg

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00350080] |
| 1 | Parameter Size (capped to 0x300) |
| 2 | HMAC Size (capped to 0x20) |

The following is located 0x100-bytes after the beginning of the above command buffer:

| Index Word | Description |
|---|---|
| 0 | (Parameter Size << 14) \| 2 |
| 1 | void*, Parameter |
| 2 | (HMAC Size << 14) \| 0x802 |
| 3 | void*, HMAC |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-3 | u64, Source Program ID |
| 4 | u8, Received (0 = not received, 1 = received) |


## APT:ReceiveParameter

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000D0080] |
| 1 | AppID |
| 2 | Parameter Size (max is 0x1000) |

The following is located 0x100-bytes after the beginning of the above command buffer, as a static buffer descriptor receiving the static buffer in the response:

| Index Word | Description |
|---|---|
| 0 | (Parameter Size << 14) \| 2 |
| 1 | void*, Parameter Output |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x000D0104] |
| 1 | Result code |
| 2 | Sender AppID |
| 3 | Command |
| 4 | Actual Parameter Size |
| 5 | 0x10 (Move handle descriptor) |
| 6 | Handle Parameter |
| 7 | (Actual Parameter Size << 14) \| 2 (static buffer descriptor) |
| 8 | void*, Parameter to send |

# Description
This returns the current parameter data from NS state, from the source process which set the parameters. Once finished, NS will clear a flag in the NS state so that this command will return an error if this command is used again if parameters were not set again.
This is called when the second APT:Initialize event is triggered. It returns a signal type indicating why it was triggered.


## APT:ReplySleepNotificationComplete

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x003F0040] |
| 1 | AppID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Signals APT that the given AppID has prepared and is ready for the system to go into sleep mode.


## APT:ReplySleepQuery

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x003E0080] |
| 1 | AppID |
| 2 | QueryReply |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## APT:SendCaptureBufferInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00400042] |
| 1 | Size |
| 2 | (Size << 14) \| 2 |
| 3 | void*, CaptureBufferInfo |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
The input size is clamped to 0x20-bytes by NS. The input buffer with the clamped size is then copied to a NS state buffer. The size field for this state buffer is also set to this clamped size.


## APT:SendDeliverArg

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00340084] |
| 1 | Parameter Size (capped to 0x300) |
| 2 | HMAC Size (capped to 0x20) |
| 3 | (Parameter Size << 14) \| 2 |
| 4 | void*, Parameter |
| 5 | (HMAC Size << 14) \| 0x802 |
| 6 | void*, HMAC |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This executes the same code which APT:StartApplication also uses for the input buffers.


## APT:SendDspSleep

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x003C0042] |
| 1 | Source AppID |
| 2 | 0x0 |
| 3 | Handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## APT:SendDspWakeUp

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x003D0042] |
| 1 | Source AppID |
| 2 | 0x0 |
| 3 | Handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## APT:SendParameter

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000C0104] |
| 1 | Source AppID |
| 2 | Destination AppID |
| 3 | Command |
| 4 | Parameter Size (max is 0x1000) |
| 5 | 0x0 |
| 6 | Handle Parameter |
| 7 | (Parameter Size << 14) \| 2 |
| 8 | void*, Parameter |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This sets the parameter data state.


## APT:SetApplicationCpuTimeLimit

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x004F0080] |
| 1 | Must be value 1(even with 9.0.0-20). |
| 2 | Percentage of CPU time from 5 to 89 (passing 5 would be 5%) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This sets the amount of syscore CPU time available to the running application. It can range from 5% to 89%. Maximum value depends on the ExHeader.
Setting a value higher than 30% does not seem to improve performance on Old 3DS, however it definitely does on New 3DS.

This uses pmapp command 0x000A0140.


## APT:SetFatalErrDispMode

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x004C0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## APT:SetHomeMenuAppletIdForDebug

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00120040] |
| 1 | AppID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## APT:SetPreparationState

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00140040] |
| 1 | AppletPreparationState |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## APT:SetScreenCapturePostPermission

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00550040] |
| 1 | Permission to post screenshots to Miiverse |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This sets whether or not screenshots may be posted on Miiverse.

| Value | Description |
|---|---|
| 1 | the user has no explicit setting |
| 2 | screenshot posting to Miiverse is enabled |
| 3 | screenshot posting to Miiverse is disabled |


## APT:SleepSystem

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00420080] |
| 1-2 | u64, Time? |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## APT:StartApplication

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001B00C4] |
| 1 | Parameter Size (capped to 0x300) |
| 2 | HMAC Size (capped to 0x20) |
| 3 | u8, Paused (0 = not paused, 1 = paused) |
| 4 | (Parameter Size << 14) \| 2 |
| 5 | void*, Parameter |
| 6 | (HMAC Size << 14) \| 0x802 |
| 7 | void*, HMAC |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
The parameter buffer is copied to NS FIRMparams+0x0, then the HMAC buffer is copied to NS FIRMparams+0x480. Then the application is launched.


## APT:StartLibraryApplet

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001E0084] |
| 1 | AppID |
| 2 | Parameters Size |
| 3 | 0x0 |
| 4 | Handle Parameter |
| 5 | (Parameters Size << 14) \| 2 |
| 6 | void*, Parameters |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## APT:StartNewestHomeMenu

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00200044] |
| 1 | Parameters Size |
| 2 | 0x0 |
| 3 | Handle Parameter |
| 4 | (Parameters Size << 14) \| 2 |
| 5 | void*, Parameters |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
None of the input parameters are used by NS. APT:PrepareToStartNewestHomeMenu must be used prior to using this command. After initializing FIRM params and setting the FIRM params, this uses command PTMSYSM:LaunchFIRMRebootSystem with timeout 1000000000*4.


## APT:StartResidentApplet

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x003A0044] |
| 1 | Parameters Size |
| 2 | 0x0 |
| 3 | Handle Parameter |
| 4 | (Parameters Size << 14) \| 2 |
| 5 | void*, Parameters |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is stubbed: this just returns 0 after verifying the cmd/translate headers.


## APT:StartSystemApplet

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001F0084] |
| 1 | AppID |
| 2 | Parameters Size |
| 3 | 0x0 |
| 4 | Handle Parameter |
| 5 | (Parameters Size << 14) \| 2 |
| 6 | void*, Parameters |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This starts the applet with the specified AppID, and sets the parameter data for this applet to the specified buffer data (the size for this can be zero). This also terminates the currently running application/applet, in some cases.


## APT:StoreSysMenuArg

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00370042] |
| 1 | Size (capped to 0x40) |
| 2 | (Size << 14) \| 2 |
| 3 | void*, Input Buffer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Structure

| Offset | Size | Description |
|---|---|---|
| 0x0 | 0x4 | Type? |
| 0x4 | 0x4 | Title Unique ID of the applet which set this SysMenuArg structure |
| 0x8 | 0x8 | u64, Program ID of the title to launch |
| 0x10 | 0x4 | Media Type |
| 0x14 | 0x4 | 1 + |

The above is the structure of the 0x18-byte buffer used with Home Menu for StoreSysMenuArg/LoadSysMenuArg. The uniqueID is for a NAND title with tid-high 000400030, this title must be installed in NAND. Only certain uniqueIDs can be used here.

# Description
This copies the input buffer to FIRM-launch params+0x500, in NS state.


## APT:Unwrap

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00470104] |
| 1 | Output Size |
| 2 | Input Size |
| 3 | Nonce offset in the output buffer |
| 4 | Nonce Size (capped to 12) |
| 5 | (Input Size << 4) \| 0xA |
| 6 | void*, Input |
| 7 | (Output Size << 4) \| 0xC |
| 8 | void*, Output |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This decrypts the input data with AES-CCM using keytype2, when the input noncesize is <12 the low 2-bits are cleared in the noncesize. The 12-byte nonce buffer used by NS is cleared to all-zero, then the nonce from inputbuf+0 with the noncesize is copied to this nonce buffer. NS then uses PS:EncryptSignDecryptVerifyAesCcm with keytype2 and with the above nonce buffer, where the inputptr is inputbuf+noncesize, outputptr is outputbuf+0, and size is inputbuffersize - noncesize - 16.

After decryption, NS copies the data at outbuf+nonceoffset to outbuf+nonceoffset+noncesize, with size inputbuffersize-nonceoffset-16. NS then copies the nonce from inputbuf+0 with the noncesize, to outbuf+nonceoffset.

In other words, the data begin from inputbuffer+noncesize is decrypted via PS:EncryptSignDecryptVerifyAesCcm using the nonce located at the beginning of the input buffer (with the size padded or capped to 12). Then the decrypted data is split into two parts, of which the first one is with size nonceoffset. The nonce is then inserted between the two parts, and written to the output buffer together with decrypted data.


## APT:Unwrap1

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00530104] |
| 1 | Output Size |
| 2 | Input Size |
| 3 | Nonce Offset |
| 4 | Nonce Size (capped to 12) |
| 5 | (Input Size << 4) \| 0xA |
| 6 | void*, Input |
| 7 | (Output Size << 4) \| 0xC |
| 8 | void*, Output |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Similar to APT:Unwrap, but using a software AES-CCM implementation with a different key stored in the NS module. This is probably to avoid a bug in the hardware implementation.


## APT:WakeupApplication

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001C0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## APT:WakeupApplication2

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00570044] |
| 1 | Parameter Size (max is 0x1000) |
| 2 | 0x0 |
| 3 | Handle Parameter |
| 4 | (Parameter Size << 14) \| 2 |
| 5 | void*, Parameter |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description

This is the same as APT:WakeupApplication, except parameters can be passed to the application in the wake up message.


## APT:Wrap

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00460104] |
| 1 | Output Size |
| 2 | Input Size |
| 3 | Nonce Offset |
| 4 | Nonce Size (capped to 12) |
| 5 | (Input Size << 4) \| 0xA |
| 6 | void*, Input |
| 7 | (Output Size << 4) \| 0xC |
| 8 | void*, Output |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This encrypts the input data with AES-CCM using keytype2, when the input noncesize is <12 the low 2-bits are cleared in the noncesize. The 12-byte nonce buffer used by NS is cleared to all-zero, then the nonce from inputbuf+nonceoffset with the noncesize is copied to this nonce buffer. NS then copies the data at inputbuf+0 to outbuf+noncesize, with the nonceoffset.

NS then copies the data at inbuf+nonceoffset+noncesize to outbuf+nonceoffset+noncesize, with size inputbuffersize-nonceoffset-noncesize. NS then uses PS:EncryptSignDecryptVerifyAesCcm with keytype2 and with the above nonce buffer, where the input/output buffer ptrs are outbuf+noncesize, with size nonceoffset+(inputbuffersize-nonceoffset-noncesize). NS then copies the the nonce from the nonce-buffer with the noncesize, to outbuf+0.

In other words, the nonce with noncesize located at nonceoffset in the input buffer is copied to the beginning of the output buffer. The rest of the input data are concatenated, encrypted via PS:EncryptSignDecryptVerifyAesCcm using the said nonce (padded or capped to 12 bytes), and then written to outbuf+noncesize.


## APT:Wrap1

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00520104] |
| 1 | Output Size |
| 2 | Input Size |
| 3 | Nonce Offset |
| 4 | Nonce Size (capped to 12) |
| 5 | (Input Size << 4) \| 0xA |
| 6 | void*, Input |
| 7 | (Output Size << 4) \| 0xC |
| 8 | void*, Output |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Similar to APT:Wrap, but using a software AES-CCM implementation with a different key stored in the NS module. This is probably to avoid a bug in the hardware implementation.
