# MCUHWC — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 10 command pages, 3225 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## Aliases / redirects

- MCUHWC:CommandCameraLED → MCUHWC:SetCameraLEDPattern
- MCUHWC:CommandPowerLED → MCUHWC:SetPowerLEDPattern


## MCUHWC:GetBatteryLevel

# Request

- Header code [0x00050000]

# Response

- Header code
- Result code
- u8 battery_level

# Description
Returns the battery percentage (max 100 (0x64))


## MCUHWC:GetBatteryVoltage

# Request

- Header code [0x00040000]

# Response

- Header code
- Result code
- u8 value

# Description
Returns a number which can be used to calculate the voltage using Vref * (value / 256) where Vref seems to be 5.0v.

When the charger is plugged into a fully charged old3DS, the value will be around 0xD1 (~4.1v)

Unplugging the charger will make the value go down to 0xCE (~4v)

The voltage at 5% battery percentage just after the LEDs start flashing is 0xAF (~3.4v)

Plugging in the charger at this point will make the voltage go up to 0xB9 (~3.6v)


## MCUHWC:GetInfoRegisters

# Request

- Header code [0x00030042]
- size (was set to 5)
- mapped buffer descriptor ( bytes) + pointer word: output data pointer

# Response

- Header code
- Result code

# Description
This function reads hardware information from the MCU:
* console type
* PMIC vendor code
* battery vendor code
* MGIC version(8) (?)
* MGIC version(9) (?)


## MCUHWC:GetSoundVolume

# Request

- Header code [0x000B0000]

# Response

- Header code
- Result code
- u8 volume_slider_state


## MCUHWC:ReadRegister

# Request

- Header code [0x00010082]
- u8 register
- size
- mapped buffer descriptor ( bytes) + pointer word: data pointer

# Response

- Header code
- Result code

# Description
This is just a wrapper for I2C command 0x001200C2 with DeviceID 3

# Registers
This table has been merged to the I2C Registers page.


## MCUHWC:Set3DLEDState

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00090040] |
| 1 | LED state (0 = off, 1 = on) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is used for controlling the 3D LED.


## MCUHWC:SetCameraLEDPattern

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00080040] |
| 1 | LED state (0 = off, 1 = slowly blinking, 2 = on, 3 = "TWL" mode, 4 = flash once, 5 = delay before turning on) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is used for controlling the camera LED.


## MCUHWC:SetPowerLEDPattern

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00060040] |
| 1 | LED state (0 = auto mode, 1 = forced default "on" mode, 2 = sleep mode, 3 = off, 4 = forced red, 5 = foreced blue, 6 = blinking "battery empty" red) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is used for controlling the power LED.
Please note, that modes 2, 4, and 5 aren't affected by LED dimming, and will be at full brightness. Modes 0 and 1 are affected by LED dimming. Mode 3 isn't affected, since the LED is powered off regardless of any other setting.


## MCUHWC:SetWifiLEDState

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00070040] |
| 1 | LED state (0 = off, 1 = on) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is used for controlling the WiFi LED.


## MCUHWC:WriteRegister

# Request

- Header code [0x00020082]
- u8 register(???)
- size
- mapped buffer descriptor ( bytes) + pointer word: data pointer

# Response

- Header code
- Result code

# Description
This is just a wrapper for I2C command 0x001100C2 with DeviceID 3
