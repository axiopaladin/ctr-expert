# CECDU — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 15 command pages, 5847 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## Aliases / redirects

- CECDU:ReadSavedData → CECDU:OpenAndRead


## CECDU:Delete

# Request

- Header code [0x00080102]
- NCCH Program ID
- Path type
- bool is_out_box?
- message ID size (unused)
- mapped buffer descriptor ( bytes) + pointer word: message ID address

# Response

- Header code [0x00080042]
- Result code
- mapped buffer descriptor ( bytes) + pointer word: message ID address


## CECDU:GetEventLog

# Request

  Header: Cmd=0x001E, Param=2, Xlat=2
- Offset
- Buffer size (0x20 * entry count)
- mapped buffer descriptor ( bytes) + pointer word: Buffer address

# Response

  Header: Cmd=0x001E, Param=2, Xlat=2
- Result code
- Number of entries read
- mapped buffer descriptor ( bytes) + pointer word: Buffer address


## CECDU:GetEventLogEntryCount

# Request

  Header: Cmd=0x0020, Param=0, Xlat=0

# Response

  Header: Cmd=0x0020, Param=2, Xlat=0
- Result code
- Amount of event log entries


## CECDU:GetEventLogStart

# Request

  Header: Cmd=0x001F, Param=0, Xlat=0

# Response

  Header: Cmd=0x001F, Param=2, Xlat=0
- Result code
- Event log start offset


## CECDU:GetSystemInfo

# Request

- Header code [0x000A00C4]
- Destination buffer size (unused)
- Info type
- Param buffer size (unused)
- mapped buffer descriptor ( bytes) + pointer word: Param buffer address
- mapped buffer descriptor ( bytes) + pointer word: Destination buffer address

# Response

- Header code [0x000A0044]
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Param buffer address
- mapped buffer descriptor ( bytes) + pointer word: Destination buffer address

# Info Type

| Type | Description | Param | Output in buffer |
|---|---|---|---|
| 0 | ? | Ignore? | size=8, ? |
| 1 | EULA version, a wrapper of GetConfigInfoBlk8 with BlkID=0xD0000 | Ignore | size=2, version of agreed EULA |
| 2 | EULA, a wrapper of GetConfigInfoBlk8 with BlkID=0xD0000 | Ignore | size=1, bool is_eula_agreed |
| 3 | Parent Control, a wrapper of GetConfigInfoBlk8 with BlkID=0xC0000 | Ignore | size=1, bool has_parent_control |
| 6 | ? | size=13? struct{u32 ncch_program_id; bool is_out_box; u8 message_id[8];} | ? |
| 7 | ? | size=13? struct{u32 ncch_program_id; bool is_out_box; u8 message_id[8];} | ? |
| 8 | ? | Ignore | size=4? |


## CECDU:OpenAndRead

# Request

- Header code [0x00120104]
- buffer size (unused)
- NCCH Program ID
- Path type
- file open flag?
- process ID descriptor (0x20) + placeholder process ID word
- mapped buffer descriptor ( bytes) + pointer word: buffer address

# Response

- Header code [0x00120082]
- Result code
- Total bytes read
- mapped buffer descriptor ( bytes) + pointer word: buffer address


## CECDU:OpenAndWrite

# Request

- Header code [0x00110104]
- buffer size (unused)
- NCCH Program ID
- Path type
- file open flag?
- process ID descriptor (0x20) + placeholder process ID word
- mapped buffer descriptor ( bytes) + pointer word: buffer address

# Response

- Header code [0x00110042]
- Result code
- mapped buffer descriptor ( bytes) + pointer word: buffer address


## CECDU:OpenRawFile

# Request

- Header code [0x000100C2]
- NCCH Program ID
- Path type
- 1=file open flag (0x2=R, 0x4=W, ...)
- process ID descriptor (0x20) + placeholder process ID word

# Response

- Header code [0x00010080]
- Result code
- File size?


## CECDU:ReadMessage

# Request

- Header code [0x00030104]
- NCCH Program ID
- bool is_out_box?
- message ID size (unused, always 8)
- buffer size (unused)
- mapped buffer descriptor ( bytes) + pointer word: message ID address
- mapped buffer descriptor ( bytes) + pointer word: buffer address

# Response

- Header code [0x00030084]
- Result code
- Read size
- mapped buffer descriptor ( bytes) + pointer word: message ID address
- mapped buffer descriptor ( bytes) + pointer word: buffer address


## CECDU:ReadMessageWithHMAC

# Request

- Header code [0x00040106]
- NCCH Program ID
- bool is_out_box?
- message ID size (unused, always 8)
- buffer size (unused)
- mapped buffer descriptor ( bytes) + pointer word: message ID address
- mapped buffer descriptor ( bytes) + pointer word: HMAC key address
- mapped buffer descriptor ( bytes) + pointer word: buffer address

# Response

- Header code [0x00040086]
- Result code
- Read size
- mapped buffer descriptor ( bytes) + pointer word: message ID address
- mapped buffer descriptor ( bytes) + pointer word: HMAC key address
- mapped buffer descriptor ( bytes) + pointer word: buffer address


## CECDU:ReadRawFile

# Request

- Header code [0x00020042]
- buffer size (unused)
- mapped buffer descriptor ( bytes) + pointer word: buffer address

# Response

- Header code [0x00020082]
- Result code
- Read size
- mapped buffer descriptor ( bytes) + pointer word: buffer address


## CECDU:Start

# Request

- Header code [0x000B0040]
- Command

# Response

- Header code [0x000B0040]
- Result code

# Description
Executes the given commmand.

Available commands can be found here.


## CECDU:WriteMessage

# Request

- Header code [0x00060104]
- NCCH Program ID
- bool is_out_box?
- message ID size (unused, always 8)
- buffer size (unused)
- mapped buffer descriptor ( bytes) + pointer word: buffer address
- mapped buffer descriptor ( bytes) + pointer word: message ID address

# Response

- Header code [0x00060044]
- Result code
- mapped buffer descriptor ( bytes) + pointer word: buffer address
- mapped buffer descriptor ( bytes) + pointer word: message ID address


## CECDU:WriteMessageWithHMAC

# Request

- Header code [0x00070106]
- NCCH Program ID
- bool is_out_box?
- message ID size (unused, always 8)
- buffer size (unused)
- mapped buffer descriptor ( bytes) + pointer word: buffer address
- mapped buffer descriptor ( bytes) + pointer word: HMAC key address
- mapped buffer descriptor ( bytes) + pointer word: message ID address

# Response

- Header code [0x00070046]
- Result code
- mapped buffer descriptor ( bytes) + pointer word: buffer address
- mapped buffer descriptor ( bytes) + pointer word: HMAC key address
- mapped buffer descriptor ( bytes) + pointer word: message ID address


## CECDU:WriteRawFile

# Request

- Header code [0x00050042]
- buffer size (unused)
- mapped buffer descriptor ( bytes) + pointer word: buffer address

# Response

- Header code [0x00050042]
- Result code
- mapped buffer descriptor ( bytes) + pointer word: buffer address
