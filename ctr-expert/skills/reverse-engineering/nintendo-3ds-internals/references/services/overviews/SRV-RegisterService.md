# SRV:RegisterService (service overview)

Source: 3dbrew wiki page(s) 'SRV:RegisterService', dump wiki-www.3dbrew.org_w-20260127. Exact cleaned wiki text; command layouts in `../<PREFIX>.md`.

## SRV:RegisterService

# Request

  Header: Cmd=0x0003, Param=4, Xlat=0
- [2 words] 8-byte UTF-8 service name
- Name length
- Maximum sessions

# Response

  Header: Cmd=0x0003, Param=1, Xlat=2
- Result code
- handle descriptor for moving 1 handle(s)
- Handle<KServerPort> which will receive incoming connections to the service.

This function registers a new service which can be accessed using SRV:GetServiceHandle. The service manager will create a new client-server port pair, registering the client endpoint under the given name, and returning the server endpoint for the service to listen on for incoming connections.


