# MCURTC — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 15 command pages, 7721 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## MCURTC:GetBatteryLevel

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002D0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8 output battery level |

# Description
This reads the battery level from I2C MCU register 0xB, via I2CMCU service command 0x000D00C0.


## MCURTC:GetInfoLEDStatus

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x003D0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8 output notification LED status |

# Description
This reads the u8 notification LED status from I2C MCU register 0x2E, via I2CMCU service command 0x000D00C0.


## MCURTC:GetLegacyJumpProhibitedFlag

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x005A0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | bool flag |

# Description
See MCURTC:SetLegacyJumpProhibitedFlag.

This returns whether the LegacyJumpProhibited bit is set, in the MCU system-state buffer.


## MCURTC:GetRTC

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00020000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-3 u8 seconds, u8 minutes, u8 hours, u8 dayofweek, u8 dayofmonth, u8 month, u8 year, u8 leapcount |  |
| 3-4 | svcGetSystemTick value corresponding to when the RTC read was done |
| 5-9 | Uninitialized data |

# Description
This gets the RTC time from the MCU device.


## MCURTC:GetRTCAlarm

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00140000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-3 | u8 [5] param |

# Description
This reads the RTC alarm registers from the MCU device.


## MCURTC:GetSoftwareClosedFlag

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00520000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | bool flag |

# Description
See MCURTC:SetSoftwareClosedFlag.

This returns whether the SoftwareClosed bit is set, in the MCU system-state buffer.


## MCURTC:PublishNotifications

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x004E0040] |
| 1 | Interrupt bitmask |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This triggers a software MCU interrupt in the mcu sysmodule. Depending on the bitmask, the mcu sysmodule can publish srv notifications (using PublishToSubscriber).

If value 0xFFFFFFFF (-1) is passed, mcu sysmodule will instead read the MCU interrupt field.


## MCURTC:ReadInterrupt

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x004D0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Interrupt mask |

# Description
This reads the interrupt field from the MCU device.

Use EnterExclusiveInterruptMode (mcu::RTC 0x004C0000) to stop the internal event loop and gain exclusive access to the interrupt field. Please use TriggerInterrupt to deliver the interrupt mask to the mcu sysmodule unless you wanna filter MCU interrupts, otherwise things like HOME or Power button won't function. After you no longer need exclusive access and/or exiting the program, use ExitExclusiveInterruptMode (mcu::RTC 0x004B0000) to unfreeze the internal event loop.

Use svcBindInterrupt with InterruptID 0x71 to create a handle on which you can wait for an MCU interrupt.


## MCURTC:SetBatteryEmptyLEDPattern

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00420040] |
| 1 | 4 bytes of animation sequence. Read in the order they were sent, but their bits are read backwards to create the sequence (said sequence is read both on the power LED and the notification LED). 1 = On, 0 = Off, there is no way to change the color with this service call |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is used for controlling the notification LED when the power is below 5%. The changes made with this service call are immediate (doesn't need a console reboot, the new sequence will be read after the current sequence finishes a loop) and "permanent" (they will stay upon reboot, but they can be changed again with another call) To reset to default, you can send the byte 0x55 4 times (corresponds to the following bits : 01010101, which read backwards makes a simple blinking LED sequence)


## MCURTC:SetInfoLEDPattern

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x003B0640] |
| 1 | Animation |
| 2-9 | u8[32] Red pattern |
| 10-17 | u8[32] Green pattern |
| 18-25 | u8[32] Blue pattern |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is used for controlling (including blinking) the notification LED. MCU module uses I2C service command 0x001100C2 to write the input 0x64-bytes to MCU I2C register 0x2D.

# Animation

| u8 delay | u8 smoothing | u8 loop_delay | u8 blink_speed |
|---|---|---|---|
| delay = seconds * 0x10 Since this data is represented in a u8, the precision is 1/16th of a second (0x01) and the maximum delay time is 15.9375 seconds (0xFF). If set to 0x00, only the first value of the pattern is played. (?) | The lower the value is, the less smoothing is applied to the pattern. Here is a visual approximation of how the smoothing works: Smooth function. | loop_delay = seconds * 0x10 Since this data is represented in a u8, the precision is 1/16th of a second (0x01) and the maximum delay time is 15.875 seconds (0xFE). If set to 0x00, there is no loop delay. If set to 0xFF, the pattern is played only once. | if smoothing is nothing, this can set LED blink speed value. |


## MCURTC:SetInfoLEDPatternHeader

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x003C0040] |
| 1 | Animation |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is used for controlling the notification LED. This uses I2CMCU service command 0x000B00C2 to write the input 4-byte data to I2C MCU register 0x2D.


## MCURTC:SetLegacyJumpProhibitedFlag

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00590040] |
| 1 | bool |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This writes to the MCU system-state buffer and updates the LegacyJumpProhibited bit. 

This is set by LgyBg during title launch to deny the title of the rights to launch other titles via TWL Launcher (TLNC) block.

This is read by NS when handling the TLNC block. If this flag is set, NS ignores and memclears the TLNC block.


## MCURTC:SetRTC

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00010080] |
| 1-2 u8 seconds, u8 minutes, u8 hours, u8 dayofweek, u8 dayofmonth, u8 month, u8 year, u8 leapcount |  |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This sets the RTC time on the MCU device.


## MCURTC:SetRTCAlarm

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00130080] |
| 1-2 | u8 [5] param |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This sets the RTC alarm register on the MCU device.


## MCURTC:SetSoftwareClosedFlag

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00510040] |
| 1 | bool |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This writes to the MCU system-state buffer and updates the SoftwareClosed (formerly LegacyPoweroff) bit. 

This is set by LgyBg during graceful reboot (power not *held*) to prompt a "Software closed" screen when the system returns to NATIVE_FIRM. If power was held during a LGY fatal error, this flag is not set.

This is also set when power is pressed in System Settings (as a reboot is enforced there), hence no longer being called "LegacyPoweroff".
