# MIC — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 2 command pages, 644 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## MIC:MapSharedMem

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00010042] |
| 1 | Shared-mem size |
| 2 | Value 0x0 |
| 3 | Shared-mem handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This maps the specified shared-memory under the MIC-module process, and does state initialization for that.


## MIC:UnmapSharedMem

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00020000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This unmaps the shared-memory under the MIC-module process, and updates MIC-module state.
