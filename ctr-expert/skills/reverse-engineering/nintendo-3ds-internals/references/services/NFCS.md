# NFCS — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 1 command pages, 851 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## NFCS:SendTagCommand

# Request

  Header: Cmd=0x0013, Param=4, Xlat=2
- u32, Unknown. inr1 for send_nfctag_cmd().
- u32 inputsize
- u32 outputsize
- u8 timing value. This is the raw version of the NFC:SendTagCommand timing field.
- static buffer descriptor (id 1) + pointer word: Input buffer address with static_buf_id=1

The handler expects 0x100 bytes of static buffer data after the beginning of the command buffer:

- static buffer descriptor (id 0) + pointer word: Output buffer address

# Response

  Header: Cmd=0x0013, Param=2, Xlat=2
- Result code
- u32 actual_output_size
- static buffer descriptor (id 0) + pointer word: Output data pointer with static_buf_id=0

# Description
This is similar to NFC:SendTagCommand, except this just calls send_nfctag_cmd() directly without calling a bunch of other code.

outputsize value 0x800 will be used when it's >=0x800.
