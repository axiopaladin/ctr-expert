# CSND — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 12 command pages, 4470 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## CSND:AcquireCapUnit

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00070000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Capture unit |

# Description
This function tries to acquire one capture device (max: 2). Returns index of which capture device was acquired.


## CSND:AcquireSoundChannels

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00050000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Available channel bit mask |

# Description
This function tries to acquire sound channels. Response cmdbuf[2] holds a bitmask to which channels were allocated to this process.


## CSND:ExecuteCommands

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00030040] |
| 1 | Command offset in shared memory. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CSND:FlushDataCache

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00090082] |
| 1 | Address |
| 2 | Size |
| 3 | Value zero |
| 4 | KProcess handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This calls svcFlushProcessDataCache with the specified KProcess handle, address, and size. The address(+size) must be within LINEAR virtual memory.


## CSND:Initialize

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00010140] |
| 1 | Shared memory block size, for mem-block creation. |
| 2 | Offset0 located in the shared-memory, region size=8, used for dumping some DSP flags with type0 cmd 0x300. |
| 3 | Offset1 located in the shared-memory, region size=12*num_channels, used for dumping sound channel states with type0 cmd 0x300. |
| 4 | Offset2 located in the shared-memory, region size=8*num_capturedevices, used for dumping capture device states with type0 cmd 0x300. |
| 5 | Offset3 located in the shared-memory. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Handle-list header, value is: 0x4000000 |
| 3 | Mutex handle |
| 4 | Shared memory block handle |


## CSND:InvalidateDataCache

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000B0082] |
| 1 | Address |
| 2 | Size |
| 3 | Value zero |
| 4 | KProcess handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This calls svcInvalidateProcessDataCache with the specified KProcess handle, address, and size. The address(+size) must be within LINEAR virtual memory.


## CSND:PlaySoundDirectly

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00040080] |
| 1 | Channel ID (Range [0-3]) |
| 2 | Priority (Range [0-31]) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This function plays a sound from the info stored in the CSND shared memory (Offset3). The Channel ID argument decides which channel the sound will play in (4 channels available). If the specified channel is already playing, the Priority argument defines the priority of the sound. If the priority is higher, the playing sound will stop and the new one will start playing (smaller value means higher priority). Passing an out of bounds value to the Channel ID argument makes the CSND module become unstable or crash.


## CSND:ReleaseCapUnit

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00080040] |
| 1 | Capture unit |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This function tries to release the capture device given in cmdbuf[1].


## CSND:ReleaseSoundChannels

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00060000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CSND:Reset

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000C0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CSND:Shutdown

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00020000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CSND:StoreDataCache

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000A0082] |
| 1 | Address |
| 2 | Size |
| 3 | Value zero |
| 4 | KProcess handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This calls svcStoreProcessDataCache with the specified KProcess handle, address, and size. The address(+size) must be within LINEAR virtual memory.
