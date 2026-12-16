# PDN Services (service overview)

Source: 3dbrew wiki page(s) 'PDN Services', dump wiki-www.3dbrew.org_w-20260127. Exact cleaned wiki text; command layouts in `../<PREFIX>.md`.

## PDN Services

Category:Services

# PDN PTM Service "pdn:s"

| Command Header | Description |
|---|---|
| 0x00010000 | GetWakeStatus |
| 0x00020080 | ConfigureWakeEvents |
| 0x00030040 | Acknowledge |

# PDN DSP Service "pdn:d"

| Command Header | Description |
|---|---|
| 0x000100C0 | Control |

# PDN I2S Service "pdn:i"

| Command Header | Description |
|---|---|
| 0x00010040 | Control1 |
| 0x00020040 | Control2 |

Used by Codec Services.

# PDN GSP service "pdn:g"

| Command Header | Description |
|---|---|
| 0x000100C0 | Control |

# PDN Camera Service "pdn:c"

| Command Header | Description |
|---|---|
| 0x00010040 | Control |
| 0x000200000 | IsEnabled |


