# SRV:UnregisterService (service overview)

Source: 3dbrew wiki page(s) 'SRV:UnregisterService', dump wiki-www.3dbrew.org_w-20260127. Exact cleaned wiki text; command layouts in `../<PREFIX>.md`.

## SRV:UnregisterService

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000400C0] |
| 1-2 | 8-byte UTF-8 service name |
| 3 | Name length |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


