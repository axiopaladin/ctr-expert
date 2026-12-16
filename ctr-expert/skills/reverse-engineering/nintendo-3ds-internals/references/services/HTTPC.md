# HTTPC — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 45 command pages, 18858 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## Aliases / redirects

- HTTPC:AddRequestFormEntry → HTTPC:AddPostDataAscii
- HTTPC:GetResponseHeaderDelay → HTTPC:GetResponseHeaderTimeout
- HTTPC:GetResponseStatusCodeDelay → HTTPC:GetResponseStatusCodeTimeout
- HTTPC:ReceiveDataDelay → HTTPC:ReceiveDataTimeout
- HTTPC:SendPOSTDataDelay → HTTPC:SendPOSTDataTimeout
- HTTPC:SetRootCACert → HTTPC:AddTrustedRootCA


## HTTPC:AddCrlToCrlStore

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00400082] |
| 1 | CrlStore context handle |
| 2 | Crl buffer size |
| 4 | (Size<<4) \| 10 |
| 5 | Pointer to Crl data |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u32, unknown. |


## HTTPC:AddDefaultCert

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00250080] |
| 1 | HTTP context handle |
| 2 | CertID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
HTTP module uses command SSLC:RootCertChainAddDefaultCert, for handling this HTTPC command.


## HTTPC:AddPostDataAscii

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001200C4] |
| 1 | HTTP context handle |
| 2 | Form name buffer size, including null-terminator. |
| 3 | Form value buffer size, including null-terminator. |
| 4 | (FormNameSize<<14) \| 0xC02 |
| 5 | Form name data pointer |
| 6 | (FormValueSize<<4) \| 10 |
| 7 | Form value data pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This URL-encodes the specified "name=value" data, then adds it to the POST data which will be uploaded once the request is sent. When using this command, HTTPC:AddRequestHeader must be used to add a "Content-Type: application/x-www-form-urlencoded" header.


## HTTPC:AddPostDataBinary

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001300C4] |
| 1 | HTTP context handle |
| 2 | Form name buffer size, including null-terminator. |
| 3 | Binary data size. |
| 4 | (FormNameSize<<14) \| 0xC02 |
| 5 | Form name data pointer |
| 6 | (BinaryDataSize<<4) \| 10 |
| 7 | Binary data pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This URL-encodes the specified "name=value" with binary data, then adds it to the POST data which will be uploaded once the request is sent.


## HTTPC:AddPostDataRaw

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00140082] |
| 1 | HTTP context handle |
| 2 | Length of raw data passed in buffer |
| 3 | (BufferLength<<14) \| 0xC02 |
| 4 | Raw data pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Passes the raw data from the buffer into the body of the HTTP POST request.


## HTTPC:AddRequestHeader

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001100C4] |
| 1 | HTTP context handle |
| 2 | Header name buffer size, including null-terminator. |
| 3 | Header value buffer size, including null-terminator. |
| 4 | (HeaderNameSize<<14) \| 0xC02 |
| 5 | Header name data pointer |
| 6 | (HeaderValueSize<<4) \| 10 |
| 7 | Header value data pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## HTTPC:AddTrustedRootCA

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00240082] |
| 1 | HTTP context handle |
| 2 | Root CA cert buffer size |
| 3 | (Size<<4) \| 10 |
| 4 | Pointer to input root CA cert data |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
HTTP module uses command SSLC:AddTrustedRootCA, for handling this HTTPC command.


## HTTPC:BeginRequest

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00090040] |
| 1 | HTTP context handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This command triggers sending the HTTP request over the network, this will return before the request is finished.


## HTTPC:BeginRequestAsync

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000A0040] |
| 1 | HTTP context handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This command triggers sending the HTTP request over the network, this will return before the request is finished. Unlike BeginRequest, this performs the operation asynchronously.


## HTTPC:CancelConnection

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00040040] |
| 1 | HTTP context handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## HTTPC:CloseClientCertContext

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00340040] |
| 1 | ClientCert context handle. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This closes the specified ClientCert context handle(SSLC:CloseClientCertContext is used internally).


## HTTPC:CloseContext

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00030040] |
| 1 | HTTP context handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## HTTPC:CreateContext

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00020082] |
| 1 | URL buffer size, including null-terminator. |
| 2 | u8 RequestMethod |
| 3 | (URLSize<<4) \| 10 |
| 4 | URL data pointer |

# enum RequestMethod

| Memory state flags | Value |
|---|---|
| NONE (this causes an error) | 0 |
| GET | 1 |
| POST | 2 |
| HEAD | 3 |
| PUT | 4 |
| DELETE | 5 |
| POST | 6 |
| PUT | 7 |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | HTTP context handle |


## HTTPC:CreateRootCertChain

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002D0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | RootCertChain context handle |

# Description
This uses SSLC:CreateRootCertChain internally. The context handle returned by the SSLC command is separate from the one returned by this HTTPC command.


## HTTPC:DestroyRootCertChain

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002E0040] |
| 1 | RootCertChain context handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This uses command SSLC:DestroyRootCertChain, then removes the context from the internal HTTP-module list.


## HTTPC:GetDownloadSizeState

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00060040] |
| 1 | HTTP context handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Total content data downloaded so far |
| 3 | Total content size from the "Content-Length" response header |


## HTTPC:GetRequestError

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00070040] |
| 1 | HTTP context handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Error code |

# Description
This returns the error that occurred from the request.


## HTTPC:GetRequestState

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00050040] |
| 1 | HTTP context handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Output state |

# States

| Value | Description |
|---|---|
| 0x0 | Request has not started yet, initializing context. |
| 0x1 | Request has not started yet, context has been initialized. |
| 0x2 | Request has not started yet, waiting to be scheduled. |
| 0x3 | Request has not started yet, scheduling. |
| 0x4 | Request has not started yet, scheduled, waiting for http thread. |
| 0x5 | Request in progress, connecting to server. |
| 0x6 | Request in progress, sending HTTP request. |
| 0x7 | Request in progress, receiving HTTP response. |
| 0x8 | Ready to download the content. |
| 0x9 | Request finished successfully, closing context. |
| 0xA | Request finished, either due to an error or end of body. |

# Description
This returns the request state, this is used to determine when to download the content.


## HTTPC:GetResponseData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00200082] |
| 1 | HTTP context handle |
| 2 | Max buffer size |
| 3 | (OutSize<<4) \| 12 |
| 4 | Output data pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Output total response size |

# Description
This obtains the raw HTTP response data, prior to the received content.

NOTE: Named GetHeaderAll by Nintendo


## HTTPC:GetResponseHeader

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001E00C4] |
| 1 | HTTP context handle |
| 2 | Header name buffer size, including null-terminator. |
| 3 | Header value buffer max size, including null-terminator. |
| 4 | (HeaderNameSize<<14) \| 0xC02 |
| 5 | Header name input data pointer |
| 6 | (HeaderValueSize<<4) \| 12 |
| 7 | Header value output data pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Total header value buffer size |

# Description
This is the same as HTTPC:GetResponseHeaderDelay, without the delay.


## HTTPC:GetResponseHeaderTimeout

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001F0144] |
| 1 | HTTP context handle |
| 2 | Header name buffer size, including null-terminator. |
| 3 | Header value buffer max size, including null-terminator. |
| 4-5 | u64 nanoseconds timeout |
| 6 | (HeaderNameSize<<14) \| 0xC02 |
| 7 | Header name input data pointer |
| 8 | (HeaderValueSize<<4) \| 12 |
| 9 | Header value output data pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Total header value buffer size |

# Description
This obtains the string value for the specified HTTP response header. This returns error-code 0xD8A0A028 when the specified header doesn't exist in the received response.


## HTTPC:GetResponseStatusCode

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00220040] |
| 1 | HTTP context handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | HTTP response status code |


## HTTPC:GetResponseStatusCodeTimeout

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002300C0] |
| 1 | HTTP context handle |
| 2-3 | u64 nanoseconds timeout |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | HTTP response status code |


## HTTPC:Initialize

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00010044] |
| 1 | POST buffer size. |
| 2 | 0x20 |
| 3 | 0x0 (Filled with process ID by ARM11 Kernel) |
| 4 | 0x0 |
| 5 | POST buffer memory block handle. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This initializes the HTTPC service, preparing it for requests. The provided POST buffer must be page-aligned (0x1000).


## HTTPC:NotifyFinishSendPostData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001D0040] |
| 1 | HTTP context handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This must be used after all data has been uploaded via the SendPostData* HTTPC command(s), if those commands were used at all.


## HTTPC:OpenClientCertContext

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00320084] |
| 1 | Cert size |
| 2 | Key size |
| 3 | (CertSize<<4) \| 10 |
| 4 | Pointer to input cert |
| 5 | (KeySize<<4) \| 10 |
| 6 | Pointer to input key |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | ClientCert context handle. |

# Description
This uses SSLC:OpenClientCertContext internally.


## HTTPC:OpenDefaultClientCertContext

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00330040] |
| 1 | u8 certID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | ClientCert context handle. |

# Description
This uses SSLC:OpenDefaultClientCertContext internally.


## HTTPC:ReceiveData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000B0082] |
| 1 | HTTP context handle |
| 2 | Buffer size |
| 3 | (OutSize<<4) \| 12 |
| 4 | Output data pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is the same as HTTPC:ReceiveDataDelay, without the delay. This returns error 0xd8a0a066 if the context handle is wrong.


## HTTPC:ReceiveDataTimeout

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000C0102] |
| 1 | HTTP context handle |
| 2 | Buffer size |
| 3-4 | u64 nanoseconds delay, this specifies the maximum length of time to wait for the server to reply/send data before returning a time-out error |
| 5 | (OutSize<<4) \| 12 |
| 6 | Output data pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This writes the downloaded content(after the HTTP headers) to the output buffer.
Returns error code 0xd840a02b if the buffer is too small.


## HTTPC:RootCertChainAddCert

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002F0082] |
| 1 | RootCertChain context handle |
| 2 | Root CA cert buffer size |
| 4 | (Size<<4) \| 10 |
| 5 | Pointer to input root CA cert data |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u32, unknown. |

# Description
This is the RootCertChain version of HTTPC:AddTrustedRootCA. This uses SSLC:AddTrustedRootCA internally.


## HTTPC:RootCertChainAddDefaultCert

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00300080] |
| 1 | RootCertChain context handle |
| 2 | CertID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Cert context handle. |

# Description
HTTP module uses command SSLC:RootCertChainAddDefaultCert, for handling this HTTPC command.


## HTTPC:RootCertChainRemoveCert

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00310080] |
| 1 | RootCertChain context handle |
| 2 | Cert context handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
HTTP module uses command SSLC:RootCertChainRemoveCert, for handling this HTTPC command. There doesn't seem to be any HTTP-context-specific version of this HTTPC command.


## HTTPC:SelectRootCertChain

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00260080] |
| 1 | HTTP context handle |
| 2 | RootCertChain context handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This sets the RootCertChain to use with the specified HTTP context. This can only be used if no RootCertChain was already set for this context, including the one which automatically gets created when using the context-specific RootCA commands such as HTTPC:AddTrustedRootCA.


## HTTPC:SendPOSTDataTimeout

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x001B0102] |
| 1 | HTTP context handle |
| 2 | Buffer size |
| 3-4 | u64 nanoseconds timeout |
| 5 | (Size<<4) \| 10 |
| 6 | Input data pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This uploads the specified raw POST data content.


## HTTPC:SetBasicAuthorization

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000F00C4] |
| 1 | HTTP context handle |
| 2 | Username Length |
| 3 | Password Length |
| 4 | (usernameLength << 14) \| 0x402 |
| 5 | char* Username |
| 6 | (passwordLength << 14) \| 0x802 |
| 7 | char* Password |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## HTTPC:SetClientCert

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002700C4] |
| 1 | HTTP context handle |
| 2 | Client cert buffer size |
| 3 | Cert private key buffer size |
| 4 | (Client cert buffer size<<4) \| 10 |
| 5 | Client cert buffer |
| 6 | (Cert private key buffer size<<4) \| 10 |
| 7 | Cert private key buffer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## HTTPC:SetClientCertContext

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00290080] |
| 1 | HTTP context handle |
| 2 | ClientCert context handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This sets the ClientCert context to use with the specified HTTP context. This can only be used if no ClientCert-context was already set for this context, including the one which automatically gets created when using the context-specific ClientCert commands such as HTTPC:SetClientCert.


## HTTPC:SetClientCertDefault

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00280080] |
| 1 | HTTP context handle |
| 2 | u8 certID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Similar to HTTPC:SetClientCert, except this uses SSLC:OpenDefaultClientCertContext instead of SSLC:OpenClientCertContext.


## HTTPC:SetCrl

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x003B0082] |
| 1 | HTTP context handle |
| 2 | Crl buffer size |
| 4 | (Size<<4) \| 10 |
| 5 | Pointer to Crl data |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## HTTPC:SetPostDataType

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00150080] |
| 1 | HTTP context handle |
| 2 | type |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Types

| Value | Description |
|---|---|
| 0x0 | Use the application/x-www-form-urlencoded encoding. |
| 0x1 | Use the multipart/form-data encoding. |
| 0x2 | Don't use any encoding, send the raw data. |

# Description
This indicates you want to use the Send* post body api and sets the encoding that will be used. Note that HTTP:C will use chunk encoding unless you use SetPostDataTypeSize instead.


## HTTPC:SetProxy

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000D0146] |
| 1 | HTTP context handle |
| 2 | Proxy Length |
| 3 | u16, Port |
| 4 | Username Length |
| 5 | Password Length |
| 6 | (proxyLength << 14) \| 0x2 |
| 7 | char* Proxy |
| 8 | (usernameLength << 14) \| 0x402 |
| 9 | char* Username |
| 10 | (passwordLength << 14) \| 0x802 |
| 11 | char* Password |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## HTTPC:SetProxyDefault

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000E0040] |
| 1 | HTTP context handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## HTTPC:SetSocketBufferSize

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00100080] |
| 1 | HTTP context handle |
| 2 | u32 val |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This just returns 0 when the input context handle is valid for this service-session.


## HTTPC:SetSSLClearOpt

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002C0080] |
| 1 | HTTP context handle |
| 2 | u32 bitmask |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This sets the value which can be passed to SSLC:ContextClearOpt later. By default this value is 0x0 in the context. The SSLC:ContextClearOpt command is only used when this value is non-zero in the context.


## HTTPC:SetSSLOpt

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002B0080] |
| 1 | HTTP context handle |
| 2 | u32 input_opt |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This sets the input_opt value which is later passed to SSLC:CreateContext. The default setting is value 0x0 when this command is never used with the context.
