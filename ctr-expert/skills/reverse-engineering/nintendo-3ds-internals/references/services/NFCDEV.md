# NFCDEV — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 2 command pages, 1049 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## NFCDEV:ReadRawPages

# Request

- Header code [0x00110100]
- u32, Unknown. inr1 for send_nfctag_cmd().
- u32 outputsize
- u8 pageaddr
- u8 totalpages

The handler expects 0x100 bytes of static buffer data after the beginning of the command buffer:

- static buffer descriptor (id 0) + pointer word: Output buffer address with static_buf_id=0

# Response

- Header code
- Result code
- static buffer descriptor (id 0) + pointer word: Output data pointer with static_buf_id=0

# Description
This reads raw NFC tag pages by calling send_nfctag_cmd() with cmd 0x3A("FAST_READ"). The output-data is stored on stack, which is copied to the specified output-buffer afterwards using the actual_output_size. An error is returned if actual_output_size is larger than outputsize.

outputsize 0x800 is used when it's >=0x800.


## NFCDEV:WriteRawPage

# Request

- Header code [0x001200C0]
- u32, Unknown. inr1 for send_nfctag_cmd().
- u32 pageaddr
- 4-byte page-data

# Response

- Header code
- Result code

# Description
This writes to a single NFC page by calling send_nfctag_cmd() with cmd 0xA2("WRITE").
