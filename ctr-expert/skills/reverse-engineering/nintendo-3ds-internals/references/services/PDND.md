# PDND — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 1 command pages, 263 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## PDND:Control

# Request

  Header: Cmd=0x0001, Param=3, Xlat=0
- bool, enable
- bool, reset
- bool, resetRegisters

# Response

  Header: Cmd=0x0001, Param=1, Xlat=0
- Result code

# Description
Controls the DSP by enabling, resetting, or holding it in reset using PDN_DSP_CNT.
