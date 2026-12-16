# NFCM — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 6 command pages, 1922 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## Aliases / redirects

- NFCM:SetAmiiboSettings → NFCM:SetRegisterInfoPrivate
- NFCM:SetRegisterInfoPrivate → NFCM:SetRegisterInfo


## NFCM:DeleteApplicationArea

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04060000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x04060040] |
| 1 | Result code |

# Description
This deletes the amiibo application area.


## NFCM:DeleteRegisterInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04050000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x04050040] |
| 1 | Result code |

# Description
This deletes the amiibo registration info, including related data like the application area.


## NFCM:ExistsApplicationArea

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04070000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x04070080] |
| 1 | Result code |
| 2 | bool Exists |

# Description
This checks whether the amiibo application area exists.


## NFCM:GetAdminInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04020000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x04020440] |
| 1 | Result code |
| 2-17 | AdminInfo |

# Description
This returns the NFC Amiibo admin info, from data already stored in memory.


## NFCM:GetEmptyRegisterInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04030000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x04030A80] |
| 1 | Result code |
| 2-42 | RegisterInfo truncated to 0xA4 bytes, filled with 0s |

# Description
This returns a RegisterInfo, minus the last 4 bytes, filled with 0s.


## NFCM:SetRegisterInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04040A40] |
| 1-41 | RegisterInfo truncated to 0xA4 bytes |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x04040040] |
| 1 | Result code |

# Description
This writes the provided RegisterInfo to the Amiibo data stored in memory, this is the writing version of GetRegisterInfo except with a truncated structure. Note that the font region and creation date seem to be ignored.
