# BOSSP — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 7 command pages, 2557 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## BOSSP:GetAppNewFlag

# Request

- Header code [0x04040080]
- [2 words] u64 programID

# Response

- Header code
- Result code
- u8 flag: 0 = nothing new, 1 = new content.

# Description
This returns whether any new SpotPass content is available for the specified programID.


## BOSSP:GetNsDataHeaderInfoPrivileged

# Request

- Header code [0x04160142]
- [2 words] u64 programID
- NsDataId
- u8 type
- Size
- mapped buffer descriptor ( bytes) + pointer word: Destination pointer

# Response

- Header code
- Result code

# Description
This is similar to BOSSU:GetNsDataHeaderInfo.


## BOSSP:GetNsDataIdListPrivileged

# Request

- Header code [0x040D0182]
- [2 words] programID
- [7 words] Identical to BOSSU:GetNsDataIdList.

# Response

- Header code
- Result code
- [2 words] Identical to BOSSU:GetNsDataIdList.

# Description
Identical to BOSSU:GetNsDataIdList, except the called function mentioned here is used with the following type parameters: 0, 2, 1. This also doesn't call the function following that like BOSSU:GetNsDataIdList.

Hence, this is almost exactly the same as BOSSU:GetNsDataIdList except that it uses the input programID(same type params for the ones that are used).


## BOSSP:GetNsDataIdListPrivileged1

# Request

- Header code [0x040E0182]
- [2 words] programID
- [7 words] Identical to BOSSU:GetNsDataIdList.

# Response

- Header code
- Result code
- [2 words] Identical to BOSSU:GetNsDataIdList.

# Description
Identical to BOSSP:GetNsDataIdListPrivileged, except the called function mentioned here is used with the following type parameters: 1, 2, 1.

Hence, this is almost exactly the same as BOSS:GetNsDataIdList2 except that it uses the input programID(same type params for the ones that are used).


## BOSSP:InitializeSessionPrivileged

# Request

- Header code [0x04010082]
- [2 words] programID, normally zero for using the programID determined from the below input PID.
- 0x20, ARM11-kernel processID translate-header.

# Response

- Header code
- Result code

# Description
Same as BOSSP InitializeSession except this calls an additional function when the programID is set.


## BOSSP:ReadNsDataPrivileged

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00280102] |
| 1-2 | u64 programID |
| 3 | NsDataId |
| 4-5 | u64 offset |
| 6 | Size |
| 7 | (Size << 4) \| 0xC |
| 8 | Data Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Actual read size |
| 3 | Unknown output u32. |

# Description
This is similar to BOSSU:ReadNsData.


## BOSSP:SendPropertyPrivileged

# Request

- Header code [0x04130082]
- u16 PropertyID
- Size
- mapped buffer descriptor ( bytes) + pointer word: Data Pointer

# Response

- Header code
- Result code

# Description
This is identical to BOSSU:SendProperty.
