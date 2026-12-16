# MP — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 8 command pages, 3040 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## MP:Bind

# Request

- Header code [0x000400C0]
- u32 nodeID
- s8, bool flag.
- u32 val

# Response

- Header code
- Result code

# Description
This probably binds the input nodeID to the specified val, the latter is likely then used with the data frames(?). This command is used before MP:SetBeaconData.

nodeID must be <16 and val must be <4.

When flag is zero, each buffer for the ring-buffer is freed, if there is any.

Before returning, that flag is written into state.


## MP:GetHandle

# Request

- Header code [0x00010040]
- s32 index

# Response

- Header code
- Result code
- 0x0 Translate header for handle-transfer
- Output handle

# Description
This loads a handle from MP-sysmodule state.

* When the index is <16, the handle is loaded from an array of event handles. When eventhandle[nodeID] is signaled, this indicates that data is available via MP:RecvDataFrame with that same nodeID.
* When the index is 16, the handle is loaded from stateptrother+{someoffset}.
* When the index is >16(accessed via 17 by the user-process normally), the handle is loaded from stateptrother+{someoffsetother}. This is 0x3000-byte sharedmem, the user-process maps it with mypermissions=read-only and otherpermission=DONTCARE.


## MP:Initialize

# Request

- Header code [0x00020000]

# Response

- Header code
- Result code

# Description
This is the first command used by the system-transfer application after loading the handles.


## MP:RecvDataFrame

# Request

  Header: Cmd=0x0011, Param=2, Xlat=0
- Size
- u32 nodeID

The handler expects 0x100 bytes of static buffer data after the beginning of the command buffer:

- static buffer descriptor (id 0) + pointer word: Output buffer address

# Response

- Header code
- Result code
- static buffer descriptor (id 0) + pointer word: Output data pointer

# Description
This loads a data frame from a ring-buffer in memory for the specified nodeID, the actual size it uses is fixed to 0x2BC-bytes.


## MP:SendDataFrame

# Request

- Header code [0x001400C2]
- u32 nodeID
- Size
- s8, bool flag.
- static buffer descriptor (id 5) + pointer word: Input buffer address. static_buffer_id=5.

# Response

- Header code
- Result code

# Description
This seems to be for sending data frames. The input size is unused.

When flag is non-zero, a ring-buffer is used. Otherwise, the data is written into storage which can only contain one frame.


## MP:SetAppData

# Request

- Header code [0x00070042]
- Size
- static buffer descriptor (id 1) + pointer word: Input appdata pointer. static_buffer_id=1.

# Response

- Header code
- Result code

# Description
Same as MP:SetBeaconData, except this only sets the beacon appdata and size. Size must be <=0x70. This is the application-specific data in the Nintendo vendor beacon tag.


## MP:SetBeaconData

# Request

- Header code [0x00050042]
- Size
- static buffer descriptor (id 0) + pointer word: Input data pointer. static_buffer_id=0.

# Response

- Header code
- Result code

# Description
Input buffer format is unknown. The input data is copied into another buffer for the Nintendo vendor beacon tag data.


## MP:Shutdown

# Request

- Header code [0x00030000]

# Response

- Header code
- Result code
