# PDNS — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 3 command pages, 1115 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## PDNS:Acknowledge

# Request

  Header: Cmd=0x0003, Param=1, Xlat=0
- Wake events to clear/acknowledge

# Response

  Header: Cmd=0x0003, Param=1, Xlat=0
- Result code

# Description
Acknowledges the specified wake events.

This writes to PDN_WAKE_REASON to acknowledge the specified set of wake events.


## PDNS:ConfigureWakeEvents

# Request

  Header: Cmd=0x0002, Param=2, Xlat=0
- Wake events to enable
- Wake events to clear/acknowledge

# Response

  Header: Cmd=0x0002, Param=1, Xlat=0
- Result code

# Description
Configures events that will wake the system, and acknowledges specified wake events.

First, wake events that should be enabled are acknowledged (because they occurred before this policy change) using PDN_WAKE_REASON. Then, PDN_WAKE_ENABLE is updated to the given set of events to enable. Finally, all wake events other than the enabled ones are cleared/acknowledged in PDN_WAKE_REASON.


## PDNS:GetWakeStatus

# Request

  Header: Cmd=0x0001, Param=0, Xlat=0

# Response

  Header: Cmd=0x0001, Param=3, Xlat=0
- Result code
- PDN_WAKE_ENABLE value
- PDN_WAKE_REASON value

# Description
Returns the current values of the PDN_WAKE_REASON and PDN_WAKE_ENABLE registers.
