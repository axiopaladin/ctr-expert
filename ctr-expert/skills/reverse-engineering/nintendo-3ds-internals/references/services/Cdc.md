# Cdc — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 1 command pages, 270 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## Aliases / redirects

- Cdc:HID:GetTouchData → Cdc:HID:GetData


## Cdc:HID:GetData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00010000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x000100C0] |
| 1 | Result code [0xD8603BEF if no data available] |
| 2 | Touchscreen data |
| 3 | Circle pad data |
