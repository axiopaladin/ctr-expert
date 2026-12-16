# PDNI — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 2 command pages, 416 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## PDNI:Control1

# Request

  Header: Cmd=0x0001, Param=1, Xlat=0
- bool, enable I2S1 clock

# Response

  Header: Cmd=0x0001, Param=1, Xlat=0
- Result code

# Description
Enables or disables the I2S1 clock using PDN_I2S_CNT.


## PDNI:Control2

# Request

  Header: Cmd=0x0001, Param=1, Xlat=0
- bool, enable I2S2 clock

# Response

  Header: Cmd=0x0001, Param=1, Xlat=0
- Result code

# Description
Enables or disables the I2S2 clock using PDN_I2S_CNT.
