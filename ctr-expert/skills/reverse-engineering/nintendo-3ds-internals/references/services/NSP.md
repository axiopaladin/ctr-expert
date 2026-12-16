# NSP — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 1 command pages, 366 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## NSP:RebootSystem

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00010040] |
| 1 | u8, Launch Title (0 = don't launch, 1 = launch) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This calls the same code as NSS:RebootSystem, rebooting into the current application if the launch argument is set to 1.
