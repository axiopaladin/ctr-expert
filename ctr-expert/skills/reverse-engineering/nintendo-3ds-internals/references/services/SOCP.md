# SOCP — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 1 command pages, 232 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## SOCP:gethostid

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00060000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | POSIX return value (32-bit output LAN IP address) |
