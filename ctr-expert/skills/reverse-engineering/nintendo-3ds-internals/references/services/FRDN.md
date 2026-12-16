# FRDN — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 4 command pages, 1402 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## FRDN:GetHandleOfNdmStatusChangedEvent

# Request

  Header: Cmd=0x0001, Param=0, Xlat=0

# Response

  Header: Cmd=0x0001, Param=1, Xlat=2
- Result code
- handle descriptor for copying 1 handle(s)
- Daemon state change event handle

# Description
Returns an event handle that will be signaled every time the friends service daemon changes its daemon status.

The new daemon status can be retrieved using FRDN:QueryStatus.


## FRDN:QueryStatus

# Request

  Header: Cmd=0x0004, Param=0, Xlat=0

# Response

  Header: Cmd=0x0004, Param=2, Xlat=0
- Result code
- u8, Daemon status

# Description
Retrieves the current friends service Daemon status.


## FRDN:Resume

# Request

  Header: Cmd=0x0002, Param=0, Xlat=0

# Response

  Header: Cmd=0x0002, Param=1, Xlat=0
- Result code

# Description
Resumes the friends service daemon. This does nothing if the EULA version read from the Config Savegame is zero.

The caller is notified when the action is completed using the handle retrieved with FRDN:GetHandleOfNdmStatusChangedEvent.


## FRDN:SuspendAsync

# Request

  Header: Cmd=0x0003, Param=1, Xlat=0
- bool, Immediately

# Response

  Header: Cmd=0x0003, Param=1, Xlat=0
- Result code

# Description
Suspends the friends service daemon.

If immediately is set to true, the suspend performed forcefully, otherwise it is performed gracefully.

This function is async in the sense that the caller is notified when the action is completed using the handle retrieved with FRDN:GetHandleOfNdmStatusChangedEvent.
