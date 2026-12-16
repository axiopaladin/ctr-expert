# MCUHID — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 1 command pages, 304 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## MCUHID:GetSoundVolume

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000E0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8 output value |

# Description
This reads the u8 value from I2C MCU register 0x09, via I2CMCU service command 0x000D00C0.
