# NWMSOC — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 1 command pages, 654 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## NWMSOC:GetMACAddress

# Request

- Header code [0x00080040]
- s32 size

The handler expects 0x100 bytes of static buffer data after the beginning of the command buffer:

- static buffer descriptor (id 0) + pointer word: Output buffer address

# Response

- Header code
- Result code
- static buffer descriptor (id 0) + pointer word: Output data pointer

# Description
Uses size=6 internally unless the input is <=6. Uses an ipc static_buffer(static_buf_id=0) for output with the specified size. The size is not used afterwards except for writing the static_buf translate-hdr to the cmdreply. This just copies 6-bytes from state(system MAC address) to the outbuf and returns 0.
