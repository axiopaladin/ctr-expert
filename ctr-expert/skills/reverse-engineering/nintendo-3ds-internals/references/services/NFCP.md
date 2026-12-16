# NFCP — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 1 command pages, 886 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## NFCP:SendTagCommand

# Request

- Header code [0x000500C2]
- u32 inputsize
- u32 outputsize
- u32 timing value. This is the raw version of the NFC:SendTagCommand timing field.
- static buffer descriptor (id 0) + pointer word: Input buffer address with static_buf_id=0

The handler expects 0x100 bytes of static buffer data after the beginning of the command buffer:

- static buffer descriptor (id 0) + pointer word: Output buffer address

# Response

- Header code
- Result code
- u32 actual_output_size
- static buffer descriptor (id 0) + pointer word: Output data pointer with static_buf_id=0

# Description
This is about the same as NFCS:SendTagCommand, except that this verifies that the input/output buffer ptrs are not NULL. This also clears the output buffer before calling the cmd-sending func. A state field(probably TagState?) must match 3.

outputsize value 0x800 will be used when it's >=0x800.
