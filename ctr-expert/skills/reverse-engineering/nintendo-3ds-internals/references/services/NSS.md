# NSS — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 15 command pages, 7977 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## Aliases / redirects

- NSS:SetFIRMParams4A0 → NSS:SetWirelessRebootInfo
- NSS:SetFIRMParams4B0 → NSS:SetTWLBannerHMAC
- NSS:TerminateProcessTID → NSS:TerminateTitle


## NSS:CardUpdateInitialize

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00070042] |
| 1 | Shared-mem size |
| 2 | Value 0 |
| 3 | Shared-mem handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This does initialization for the gamecard system update. Then this checks whether this gamecard system-update needs to be installed, by comparing the title-version of the CVer CIA stored in the system-update CFA with the title-version of the CVer title already installed in NAND. When the gamecard update doesn't need to be installed(NAND CVer title-version >= gamecard CVer title-version), this returns 0xc821180b. Error 0xd8e1180c is returned when NS can't find the CVer titleID for the current system region, in the gamecard-sysupdate CFA cup_list.


## NSS:CardUpdateShutdown

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00080000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This shuts down the gamecard system update interface: the shared memory is unmapped, the CFA archive is closed, state is cleared, etc.


## NSS:LaunchApplication

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00150140] |
| 1-4 | Program Info |
| 5 | Launch Flags |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Unlike LaunchTitle, this will do a "proper" app launch, using the update title if present. It seems to set proper internal states, like APT:PrepareToStartApplication and APT:StartApplication would.


## NSS:LaunchApplicationFIRM

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000500C0] |
| 1-2 | u64, Title ID |
| 3 | Flags |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This triggers a FIRM launch, where the title run by this FIRM is specified with the input titleID. The FIRM titleID-low is determined by the input application titleID. When the input TID is all-zero, the application is launched from the gamecard by the launched FIRM.

Flags bit0 is set when launching a FIRM which requires an application title-info structure to be specified via FIRM parameters. Otherwise when not specifying FIRM parameters, bit0 is clear. When flags bit1 is clear, NS will check certain Configuration Memory fields and will return an error if these checks fail. This Configuration Memory field checks seems to always pass on retail however.

See here for how the FIRM programID-low is determined.


## NSS:LaunchFIRM

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000100C0] |
| 1-2 | u64, Application Title ID |
| 3 | Unused |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
When this TID is zero, the gamecard TID is obtained via AM. If the TID is the JPN System Settings titleID, the TID used for applet entry initialization is loaded from an array of System Settings titleIDs, where the array-index is determined by the region. This command then initializes the titleID+mediatype field for appletID 0x300, in the titleID applet array using the TID. This is mostly the same as NSS:LaunchApplicationFIRM without the Configuration Memory checks. This calls the same code which NSS:LaunchApplicationFIRM uses for flags bit0=1.

When the required FIRM for the specified title matches the already running FIRM, NS will skip FIRM-launch and just do a normal title launch.


## NSS:LaunchTitle

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000200C0] |
| 1-2 | u64, Title ID |
| 3 | Launch Flags |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Process ID |

# Description
This is a wrapper for PMApp:LaunchTitle. The MediaType is determined by the input title ID. The Game Card MediaType is used when the input title ID is zero. The NAND MediaType is used when the input title ID has the content category system flag set, otherwise the SD MediaType is used.

The launch flags passed to PMApp:LaunchTitle have bit 0 cleared (normal application) and bit 1 set (load dependencies)

Home Menu only uses this command for launching system modules.

This won't relaunch titles which are already running(PID won't change), hence this can also be used to get the PID of already running processes.


## NSS:RebootSystem

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00100180] |
| 1 | u8, Launch Title (0 = don't launch, 1 = launch) |
| 2-5 | Title ProgramInfo |
| 6 | u8, Launch APPMEMTYPE |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
When set to launch the provided title, the input ProgramInfo is written to the FIRM parameter buffer. Otherwise, the ProgramInfo stored in the parameter buffer is cleared. The rest of the code executed here is the same as APT:StartNewestHomeMenu, without the APT:PrepareToStartNewestHomeMenu-related code.


## NSS:RebootSystemClean

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00160000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This calls the same code as NSS:RebootSystem does when not launching a title, with the APPMEMTYPE argument set to the system default (O3DS = 0, N3DS = 6).


## NSS:SetApplicationCpuTimeLimit

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001200C0] |
| 1 | Must be 1 (even with 9.0.0-20) |
| 2 | Percentage of CPU time from 0 to 80 (passing 0 would be 0%) |
| 3 | u8, Lock (0 = don't lock, 1 = lock) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This sets the amount of syscore CPU time available to the running application. It can range from 0% to 80%.

When lock is set to 1, APT:SetApplicationCpuTimeLimit is prevented from changing this value.


## NSS:SetTWLBannerHMAC

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000D0140] |
| 1-5 | TWL Banner SHA1-HMAC |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
The input 20-byte data is copied to the NS FIRM parameter buffer at offset 0x4B0.

This is used by Home Menu during TWL title-launch to pass a HMAC-SHA1 of the banner (size varies based on the banner version, etc.) to TWL_FIRM using the TWL and NTR SRL HMAC keys. This is presumably used for comparing against the HMAC stored in the whitelist for titles without RSA.


## NSS:SetWirelessRebootInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00060042] |
| 1 | Size |
| 2 | (Size << 14) \| 2 |
| 3 | Data Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
The input buffer data is copied to the NS FIRM parameter buffer at offset 0x4A0, the size used by NS is clamped to 0x10-bytes. A state flag is also set to 0x3.

This data can then be loaded via APT:GetWirelessRebootInfo later.

This command is used by the dlplay system-application.


## NSS:ShutdownAsync

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000E0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Performs a call to PTM:ShutdownAsync with a timeout value of 14 seconds.


## NSS:TerminateApplication

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00030000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Calls PMApp:TerminateApplication with timeout value 0xB2D05E00.


## NSS:TerminateProcess

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00040040] |
| 1 | Process ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Calls PMApp:TerminateProcess with timeout value 0xB2D05E00.


## NSS:TerminateTitle

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00110100] |
| 1-2 | u64, Program ID |
| 3-4 | u64, Timeout |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Wrapper for PMApp:TerminateTitle.
