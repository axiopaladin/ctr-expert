# CECDS — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 12 command pages, 4198 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## CECDS:GenHashConsoleUnique

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04150000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-3 | 64-bit hash |

# Description
This internally calls Cfg:GenHashConsoleUnique with a salt of 0


## CECDS:SprAddSlot

# Request

  Header: Cmd=0x0412, Param=3, Xlat=2
- title id
- 0xFF (flags?)
- buffer size
- mapped buffer descriptor ( bytes) + pointer word: buffer address

# Response

- Header code
- Result code

# Description
This adds a slot to be received.

Requires the Cec Spr Status to be CEC_SPR_RECEIVE_READY.


## CECDS:SprCreate

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x040A0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This creates the data needed to start an SPR exchange. Sets the Cec Spr Status to CEC_SPR_SEND_RECV_START and then to CEC_SPR_SEND_RECV_INIT upon success.


## CECDS:SprDone

# Request

  Header: Cmd=0x0414, Param=1, Xlat=0
- (bool) success

# Response

- Header code
- Result code

# Description
Indicates that a cecd spr exchange is completely done. Based on success the changes to the cec data re committed or rolled back.

Sets the Cec Spr Status to CEC_SPR_CONNECTION_FINISHED.


## CECDS:SprFinaliseRecv

# Request

  Header: Cmd=0x0413, Param=0, Xlat=0

# Response

- Header code
- Result code

# Description
Tells the cecd service that it is done receiving data for the spr exchange now.

Requires the Cec Spr Status to be CEC_SPR_RECEIVE_READY and sets it to CEC_SPR_RECEIVE.


## CECDS:SprFinaliseSend

# Request

  Header: Cmd=0x040F, Param=0, Xlat=0

# Response

- Header code
- Result code

# Description
Tells the cecd service that fetching data for sending is done now. After this the implementation is expected to actually send the data to the remote provider.

Requires the Cec Spr Status to be CEC_SPR_SEND_READY and sets it to CEC_SPR_SEND.


## CECDS:SprGetSendSlotsMetadata

# Request

  Header: Cmd=0x040C, Param=1, Xlat=2
- buffer size
- mapped buffer descriptor ( bytes) + pointer word: buffer address

# Response

- Header code
- Result code
- Amount of slots read

# Description
This copies the metadata for all slots that need to be sent into the specified buffer.
Each metadata object consists out of a tuple of three words: send method, title_id, size whereas the size is the size in bytes of the corresponding spr slot. Copies up to buffer size / (4*3) slots into the buffer.

Returns the amount of slots read, not the amount of bytes read.

Requires the Cec Spr Status to be CEC_SPR_SEND_READY.


## CECDS:SprGetSlot

# Request

  Header: Cmd=0x040D, Param=2, Xlat=2
- title id
- buffer size
- mapped buffer descriptor ( bytes) + pointer word: buffer address

# Response

- Header code
- Result code

# Description
This copies a slot to be sent into the specified buffer.

Requires the Cec Spr Status to be CEC_SPR_SEND_READY.


## CECDS:SprInitialise

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x040B0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This initialises the data needed to start an SPR exchange. Requires the Cec Spr Status to be CEC_SPR_SEND_RECV_INIT and sets it to CEC_SPR_SEND_READY upon success.


## CECDS:SprSetRecvSlotsMetadata

# Request

  Header: Cmd=0x0411, Param=1, Xlat=2
- buffer size
- mapped buffer descriptor ( bytes) + pointer word: buffer address

# Response

- Header code
- Result code

# Description
This notifies the cec service of the slots that it will receive shortly by sending it metadata objects for each title.
Each metadata object consists out of a tuple of three words: send method, title_id, size whereas the size is the size in bytes of the corresponding spr slot.

Requires the Cec Spr Status to be CEC_SPR_RECEIVE_READY.


## CECDS:SprSetTitleSent

# Request

  Header: Cmd=0x040E, Param=2, Xlat=0
- title id
- (bool) success

# Response

- Header code
- Result code

# Description
Sets weather a title was successfully sent for the SPR connection.

Requires the Cec Spr Status to be CEC_SPR_SEND_READY, CEC_SPR_SEND or CEC_SPR_RECEIVE_READY.


## CECDS:SprStartRecv

# Request

  Header: Cmd=0x0410, Param=0, Xlat=0

# Response

- Header code
- Result code

# Description
Sets the cecd service start expecting received spr data.

Requires the Cec Spr Status to be CEC_SPR_SEND and sets it to CEC_SPR_RECEIVE_READY.
