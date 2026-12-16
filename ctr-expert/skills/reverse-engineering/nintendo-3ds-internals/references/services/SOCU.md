# SOCU — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 29 command pages, 19764 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## SOCU:accept

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00040082] |
| 1 | Socket descriptor |
| 2 | Max addrlen |
| 3 | Value 0x20 (processID header) |
| 4 | ProcessID set by the ARM11 kernel. |

The following is located 0x100-bytes after the beginning of the above command buffer:

| Index Word | Description |
|---|---|
| 0 | (maxaddrlen<<14) \| 2 |
| 1 | Pointer to the output addr structure (must be a valid address, even when unused) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | POSIX return value |


## SOCU:AddGlobalSocket

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00230040] |
| 1 | int sockfd |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Normally each socket is only accessible to the user-process which created it. Once this command finishes the specified socket will be accessible to all processes(or at least more than just the process which created it). This is required by SSL_Services, for example.


## SOCU:bind

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00050084] |
| 1 | Socket descriptor |
| 2 | socklen_t addrlen |
| 3 | Value 0x20 (processID header) |
| 4 | ProcessID set by the ARM11 kernel. |
| 5 | (addrlen<<14) \| 2 |
| 6 | Pointer to input sockaddr structure |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | POSIX return value |


## SOCU:close

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000B0042] |
| 1 | Socket descriptor |
| 2 | Value 0x20 (processID header) |
| 3 | ProcessID set by the ARM11 kernel. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | POSIX return value |


## SOCU:connect

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00060084] |
| 1 | Socket descriptor |
| 2 | socklen_t addrlen |
| 3 | Value 0x20 (processID header) |
| 4 | ProcessID set by the ARM11 kernel. |
| 5 | (addrlen<<14) \| 2 |
| 6 | Pointer to input sockaddr structure |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | POSIX return value |


## SOCU:fcntl

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001300C2] |
| 1 | Socket descriptor |
| 2 | int cmd |
| 3 | arg |
| 4 | Value 0x20 (processID header) |
| 5 | ProcessID set by the ARM11 kernel. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | POSIX return value |

# Description
The input cmd must be either F_GETFL(3)/F_SETFL(4), otherwise an error is returned. For fd-flags, O_NONBLOCK is bitmask value 0x4.


## SOCU:getaddrinfo

int socu_getaddrinfo(const char *node, const char *service, const struct addrinfo *hints, struct addrinfo **res, addrinfo_3ds_t *info, s32 info_count, s32 * count)

This function will store each result entry in the form of the following structure :

 struct addrinfo_3ds_t
 {
 	s32                     ai_flags;
 	s32                     ai_family;
 	s32                     ai_socktype;
 	s32                     ai_protocol;
 	u32                     ai_addrlen;
 	char                    ai_canonname[256];
 	struct sockaddr_storage ai_addr;
 };

Its size is 0x130.

Note that the command will simply fill whatever it can, but never issue any error if there isn't enough memory provided to store those entries. However, the count of entries will always hold the correct value, that way you can reallocate memory and call the function again.

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00F0106] |
| 1 | 0 if node is NULL, strlen(node)+1 otherwise |
| 2 | 0 if service is NULL, strlen(service)+1 otherwise |
| 3 | 0 if hints is NULL, sizeof(struct addrinfo) otherwise |
| 4 | sizeof(addrinfo_3ds_t) * info_count |
| 5 | (value used for word 1) <<14 \| 5 << 10 \| 2 // IPC_Desc_StaticBuffer(cmdbuf[1], 5) |
| 6 | node |
| 7 | (value used for word 2) <<14 \| 6 << 10 \| 2 // IPC_Desc_StaticBuffer(cmdbuf[2], 6) |
| 8 | service |
| 9 | (value used for word 3) <<14 \| 7 << 10 \| 2 // IPC_Desc_StaticBuffer(cmdbuf[3], 7) |
| 10 | hints |

# Thread Static Buffers

| Index Word | Description |
|---|---|
| 0 | (sizeof(addrinfo_3ds_t) * info_count) <<14 // IPC_Desc_StaticBuffer(sizeof(addrinfo_3ds_t) * info_count, 0) |
| 1 | info |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | POSIX return value |
| 3 | count (number of entries available) |

# Known error codes

| Error name | Value |
|---|---|
| EAI_FAMILY | -303 |
| EAI_MEMORY | -304 |
| EAI_NONAME | -305 |
| EAI_SOCKTYPE | -307 |


## SOCU:gethostbyaddr

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000E00C2] |
| 1 | Input address buffer size. |
| 2 | Type (should be AF_INET) |
| 3 | Output buffer size, normally 0x1A88-bytes. |
| 4 | (insize<<14) \| 0x1002 |
| 5 | Pointer to input address buffer |

The following is located 0x100-bytes after the beginning of the above command buffer:

| Index Word | Description |
|---|---|
| 0 | (outsize<<14) \| 2 |
| 1 | Pointer to output buf |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | POSIX return value |

# struct hostent
Internally the sysmodule uses the standard hostent struct, but using s16 for h_addrtype and h_length:

 struct hostent {
 	char*  h_name;
 	char** h_aliases;
 	s16    h_addrtype;
 	s16    h_length;
 	char** h_addr_list;
 };

However, the struct returned is different from the internal one:

 struct hostent_3ds_t {
 	s16           h_addrtype;    //< Host address type
 	s16           h_length;      //< Length of address. Maximum of 16 for IPV6
 	s16           h_addr_count;  //< Number of addresses returned. Maximum of 24
 	s16           h_alias_count; //< Number of aliases returned. Maximum of 24
 	char[256]     h_name;        //< Official name of host
 	char[256][24] h_aliases;     //< Alias list
 	char[16][24]  h_addr_list;   //< List of addresses from name server
 };

Its size is of 0x1A88 bytes.


## SOCU:gethostbyname

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000D0082] |
| 1 | Input hostname buffer size, including null-terminator. |
| 2 | Output buffer size, normally 0x1A88-bytes. |
| 3 | (insize<<14) \| 0xC02 |
| 4 | Pointer to input hostname buffer |

The following is located 0x100-bytes after the beginning of the above command buffer:

| Index Word | Description |
|---|---|
| 0 | (outsize<<14) \| 2 |
| 1 | Pointer to output buf |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | POSIX return value |

# struct hostent
Internally the sysmodule uses the standard hostent struct, but using s16 for h_addrtype and h_length:

 struct hostent {
 	char*  h_name;
 	char** h_aliases;
 	s16    h_addrtype;
 	s16    h_length;
 	char** h_addr_list;
 };

However, the struct returned is different from the internal one:

 struct hostent_3ds_t {
 	s16           h_addrtype;    //< Host address type
 	s16           h_length;      //< Length of address. Maximum of 16 for IPV6
 	s16           h_addr_count;  //< Number of addresses returned. Maximum of 24
 	s16           h_alias_count; //< Number of aliases returned. Maximum of 24
 	char[256]     h_name;        //< Official name of host
 	char[256][24] h_aliases;     //< Alias list
 	char[16][24]  h_addr_list;   //< List of addresses from name server
 };

Its size is of 0x1A88 bytes.


## SOCU:gethostid

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00160000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | POSIX return value (32-bit output LAN IP address) |


## SOCU:getnameinfo

int getnameinfo(const struct sockaddr *sa, socklen_t salen, char *host, socklen_t hostlen, char *serv, socklen_t servlen, int flags)

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00100102] |
| 1 | value 0x1C // size of sockaddr_in6 |
| 2 | socklen_t hostlen |
| 3 | socklen_t servlen |
| 4 | int flags |
| 5 | 0x1C <<14 \| 8 << 10 \| 2 // IPC_Desc_StaticBuffer(0x1C,8); |
| 6 | const struct sockaddr *sa |

# Thread Static Buffers

| Index Word | Description |
|---|---|
| 0 | hostlen<<14 // IPC_Desc_StaticBuffer(hostlen,0); |
| 1 | host |
| 2 | servlen<<14 // IPC_Desc_StaticBuffer(servlen,0); |
| 3 | serv |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | POSIX return value |

Notes : some of the 0x1C values could possibly be replaced by salen, but the module seems to accept only 0x1C.


## SOCU:GetNetworkOpt

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001A00C0] |
| 1 | int level (Must be value 0xfffe, otherwise an error is returned) |
| 2 | int optname |
| 3 | socklen_t optlen |

The following is located 0x100-bytes after the beginning of the above command buffer:

| Index Word | Description |
|---|---|
| 0 | (optlen<<14) \| 2 |
| 1 | Pointer to the output optval buffer. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | POSIX return value |
| 3 | Output optlen |

# Description
This seems to be similar to Wii sockets GetInterfaceOpt?(same optnames / optvals, for optname 0x4003, etc)


## SOCU:getpeername

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00180082] |
| 1 | Socket descriptor |
| 2 | Max addrlen (the output addrlen must be determined by the user process) |
| 3 | Value 0x20 (processID header) |
| 4 | ProcessID set by the ARM11 kernel. |

The following is located 0x100-bytes after the beginning of the above command buffer:

| Index Word | Description |
|---|---|
| 0 | (max_addrlen<<14) \| 2 |
| 1 | Pointer to the output struct sockaddr buffer. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | POSIX return value |


## SOCU:GetResolverInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001F0040] |
| 1 | Output size, normally 0x150-bytes. |

The following is located 0x100-bytes after the beginning of the above command buffer:

| Index Word | Description |
|---|---|
| 0 | (size<<14) \| 2 |
| 1 | Pointer to the output buffer. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | POSIX return value |


## SOCU:getsockname

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00170082] |
| 1 | Socket descriptor |
| 2 | Max addrlen (the output addrlen must be determined by the user process) |
| 3 | Value 0x20 (processID header) |
| 4 | ProcessID set by the ARM11 kernel. |

The following is located 0x100-bytes after the beginning of the above command buffer:

| Index Word | Description |
|---|---|
| 0 | (max_addrlen<<14) \| 2 |
| 1 | Pointer to the output struct sockaddr buffer. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | POSIX return value |


## SOCU:getsockopt

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00110102] |
| 1 | Socket descriptor |
| 2 | int level (SOL_SOCKET=0xffff) |
| 3 | int optname |
| 4 | socklen_t optlen |
| 5 | Value 0x20 (processID header) |
| 6 | ProcessID set by the ARM11 kernel. |

The following is located 0x100-bytes after the beginning of the above command buffer:

| Index Word | Description |
|---|---|
| 0 | (optlen<<14) \| 2 |
| 1 | Pointer to the output optval buffer. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | POSIX return value |
| 3 | Output optlen |


## SOCU:InitializeSockets

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00010044] |
| 1 | Memory block size |
| 2 | Value 0x20 (processID header) |
| 3 | ProcessID set by the ARM11 kernel. |
| 4 | Value 0x0 |
| 5 | Shared memory handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## SOCU:listen

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00030082] |
| 1 | Socket descriptor |
| 2 | int backlog |
| 3 | Value 0x20 (processID header) |
| 4 | ProcessID set by the ARM11 kernel. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | POSIX return value |


## SOCU:poll

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00140084] |
| 1 | nfds_t nfds |
| 2 | int timeout |
| 3 | Value 0x20 (processID header) |
| 4 | ProcessID set by the ARM11 kernel. |
| 5 | (insize<<14) \| 0x2802 |
| 6 | Pointer to input pollfd struct array |

The following is located 0x100-bytes after the beginning of the above command buffer:

| Index Word | Description |
|---|---|
| 0 | (outsize<<14) \| 2 |
| 1 | Pointer to output pollfd struct array |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | POSIX return value |

# pollfd struct

| Type | Name | Description |
|---|---|---|
| u32 | fd | Socket handle |
| u32 | events | Events to poll for (input) |
| u32 | revents | Events received (output) |

# Events
Events are a bitwise set of these flags. These flags don't exactly match the Wii flags, even though the sockets sysmodule uses the same codebase.

| Value | Name | Description |
|---|---|---|
| 0x01 | POLLIN | Data can be read. |
| 0x02 | POLLPRI | Urgent data can be read. |
| 0x08 | POLLWRNORM | Normal data can be written. |
| 0x10 | POLLWRBAND | Priority data can be written. |
| 0x20 | POLLNVAL | Invalid socket handle. |
| POLLWRNORM | POLLOUT | Data can be written. |

Flag 0x4 isn't ever assigned in the code. Flags 0x40 and 0x80 are also not used, even though they are assgined in the input events by default along with 0x20. This is likely because that code section was inherited from the Wii, where these flags are used for poll errors.

Contrary to the Wii sockets, the 3DS doesn't have POLLERR or POLLHUP, so poll shouldn't be relied on when checking for socket errors.


## SOCU:recvfrom

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00080102] |
| 1 | Socket descriptor |
| 2 | size_t len |
| 3 | int flags |
| 4 | socklen_t addrlen |
| 5 | Value 0x20 (processID header) |
| 6 | ProcessID set by the ARM11 kernel. |

The following is located 0x100-bytes after the beginning of the above command buffer:

| Index Word | Description |
|---|---|
| 0 | (len<<14) \| 2 |
| 1 | Pointer to output buf |
| 2 | (addrlen<<14) \| 2 |
| 3 | Pointer to the output src_addr structure (must be a valid address, even when unused) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | POSIX return value |
| 3 | Total received data, from the above return-value when no error was returned. |

# Description
This receives data from the socket. The max length for the len field is 0x2000, the socket module will use length 0x2000 when this field is >0x2000.


## SOCU:recvfrom other

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00070104] |
| 1 | Socket descriptor |
| 2 | size_t len |
| 3 | int flags |
| 4 | socklen_t addrlen |
| 5 | Value 0x20 (processID header) |
| 6 | ProcessID set by the ARM11 kernel. |
| 7 | (len<<4) \| 12 |
| 8 | Pointer to output buf |

The following is located 0x100-bytes after the beginning of the above command buffer:

| Index Word | Description |
|---|---|
| 0 | (addrlen<<14) \| 2 |
| 1 | Pointer to the output src_addr structure (must be a valid address, even when unused) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | POSIX return value |

# Description
This is the same as SOCU:recvfrom, except this doesn't have the size restriction, and this uses the "(outsize<<4) | 12" header instead of the "| 2" header. This also doesn't have the extra "total received data" field in the response which recvfrom has.


## SOCU:sendto

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000A0106] |
| 1 | Socket descriptor |
| 2 | size_t len |
| 3 | int flags |
| 4 | socklen_t addrlen |
| 5 | Value 0x20 (processID header) |
| 6 | ProcessID set by the ARM11 kernel. |
| 7 | (len<<14) \| 0x802 |
| 8 | Pointer to input buf |
| 9 | (addrlen<<14) \| 0x402 |
| 10 | Pointer to input dest_addr structure (must be a valid address, even when unused) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | POSIX return value |


## SOCU:sendto other

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00090106] |
| 1 | Socket descriptor |
| 2 | size_t len |
| 3 | int flags |
| 4 | socklen_t addrlen |
| 5 | Value 0x20 (processID header) |
| 6 | ProcessID set by the ARM11 kernel. |
| 7 | (addrlen<<14) \| 0x402 |
| 8 | Pointer to input dest_addr structure (must be a valid address, even when unused) |
| 9 | (len<<4) \| 10 |
| 10 | Pointer to input buf |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | POSIX return value |

# Description
This is the same as SOCU:sendto, except for the "(insize<<X) | val" headers.


## SOCU:SendToMultiple

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00200146] |
| 1 | Socket descriptor |
| 2 | size_t input buf len |
| 3 | int flags |
| 4 | socklen_t addrlen |
| 5 | input sockaddr buffer size |
| 6 | Value 0x20 (processID header) |
| 7 | ProcessID set by the ARM11 kernel. |
| 8 | (input buf len<<14) \| 0x3002 |
| 9 | Pointer to input buf |
| 10 | (input sockaddr buffer size<<14) \| 0x3402 |
| 11 | Pointer to input dest_addr structures |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | POSIX return value |

# Description
This is the same as SOCU:sendto, but instead of one sockaddr being passed in, multiple are allowed.
As with SOCU:sendto, the total input data size is limited to 0x2000. In FRD module, the input data must not be greater than 0x1E00 and the sockaddr buffer size must not exceed 0x200.


## SOCU:setsockopt

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00120104] |
| 1 | Socket descriptor |
| 2 | int level (SOL_SOCKET=0xffff) |
| 3 | int optname |
| 4 | socklen_t optlen |
| 5 | Value 0x20 (processID header) |
| 6 | ProcessID set by the ARM11 kernel. |
| 7 | (optlen<<14) \| 0x2402 |
| 8 | Pointer to input optval buffer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | POSIX return value |


## SOCU:shutdown

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000C0082] |
| 1 | Socket descriptor |
| 2 | int how (SHUT_RD=0, SHUT_WR=1, and SHUT_RDWR=2) |
| 3 | Value 0x20 (processID header) |
| 4 | ProcessID set by the ARM11 kernel. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | POSIX return value |


## SOCU:ShutdownSockets

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00190000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## SOCU:sockatmark

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00150042] |
| 1 | Socket descriptor |
| 2 | Value 0x20 (processID header) |
| 3 | ProcessID set by the ARM11 kernel. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | POSIX return value |


## SOCU:socket

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000200C2] |
| 1 | int domain |
| 2 | int type |
| 3 | int protocol |
| 4 | Value 0x20 (processID header) |
| 5 | ProcessID set by the ARM11 kernel. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Output socket descriptor |

# Description
The input domain must be value 2(AF_INET), otherwise an error is returned. The input protocol must be value 0, otherwise an error is returned. The input type must be either value 1(SOCK_STREAM) or value 2(SOCK_DGRAM), otherwise an error is returned. Due to this, bitmask flags(such as SOCK_NONBLOCK) for the type field are not supported, therefore the user process when using socket() must use SOCU:fcntl to support those flag(s).
