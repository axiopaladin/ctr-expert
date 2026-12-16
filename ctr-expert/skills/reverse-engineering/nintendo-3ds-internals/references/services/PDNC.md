# PDNC — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 2 command pages, 419 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## Aliases / redirects

- PDNC:Control → PDNC:Enable


## PDNC:Enable

# Request

  Header: Cmd=0x0001, Param=1, Xlat=0
- bool, enable clock

# Response

  Header: Cmd=0x0001, Param=1, Xlat=0
- Result code

# Description
Enables or disables the camera clock using PDN_CAMERA_CNT.


## PDNC:IsEnabled

# Request

  Header: Cmd=0x0001, Param=1, Xlat=0

# Response

  Header: Cmd=0x0001, Param=2, Xlat=0
- Result code
- bool, whether or not the camera clock is enabled

# Description
Returns bit0 of PDN_CAMERA_CNT.
