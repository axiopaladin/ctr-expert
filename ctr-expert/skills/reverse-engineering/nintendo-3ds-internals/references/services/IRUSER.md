# IRUSER — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 2 command pages, 985 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## IRUSER:InitializeIrnop

# Request

- Header code [0x00010182]
- shared memory size
- receive buffer size
- receive buffer package count
- send buffer size
- send buffer package count
- bitrate value
- handle descriptor for copying 1 handle(s)
- shared memory handle

# Response

- Header code [0x00010040]
- Result code

# Shared Memory
IR service uses the shared memory in non-shared mode (i.e. put less information in the shared memory). The shared memory size must be at least receive_buffer_size+send_buffer_size


## IRUSER:InitializeIrnopShared

# Request

- Header code [0x00180182]
- shared memory size
- receive buffer size
- receive buffer package count
- send buffer size
- send buffer package count
- bitrate value
- handle descriptor for copying 1 handle(s)
- shared memory handle

# Response

- Header code [0x00180040]
- Result code

# Shared Memory
IR service uses the shared memory in shared mode (i.e. put more information in the shared memory). The shared memory size must be at least receive_buffer_size+send_buffer_size+0x30
