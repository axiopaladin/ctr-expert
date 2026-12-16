# NIMS — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 14 command pages, 6417 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## NIMS:AccountCheckBalanceSOAP

# Request

- Header code [0x00290000]

# Response

- Header code
- Result code
- [16 words] Output data

# Description
This sends ECommerceSOAP network request AccountCheckBalance. "Account" here seems to refer to the device account, not NNID.

Sample output data: all-zero except that [0]=0x30('0') and [8]=0x445355("USD").


## NIMS:CancelDownload

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00020000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This cancels downloading the current NIM download, which was started with NIMS:StartDownload or NIMS:StartDownloadSimple.


## NIMS:CheckSysupdateAvailableSOAP

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000A0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8 flag determining whether a system update is available (using data from a SOAP request) |


## NIMS:ConnectNoTicketDownload

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00570082] |
| 1 | Pointer to a buffer |
| 2 | Length of the buffer |
| 3 | Descriptor for mapping a write-only buffer in the target process |
| 4 | Pointer to a buffer (same as input word 1) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Connects NIM to the network for further use. This is required before any actual actions, such as NIMS:RegisterTask or NIMS:StartDownload can be taken.

The buffer is a scratch buffer for nim. eShop provides a buffer of 0x20000 bytes.

This command does not appear to affect tickets.


## NIMS:DownloadTickets

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x002D0042] |
| 1 | Total u64 little-endian ticketIDs contained in the buffer. |
| 8 | ((TotalTikIDs*0x8)<<14) \| 2 |
| 9 | TikIDs buffer ptr. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |

# Description
This sends a HTTP request for ECommerceSOAP AccountGetETickets. Then it uses AMNet:SetCertificates, followed by ticket installation starting with AMNet:OpenTicket.


## NIMS:GetProgress

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00030000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-7 | Title Download Progress struct |

# Description
Gets information about the current NIM download, which was started with NIMS:StartDownload or NIMS:StartDownloadSimple.


## NIMS:IsTaskRegistered

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00060080] |
| 1-2 | Title ID to query for |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | (u8) non-zero if there is a task for the given title ID |

# Description
Checks whether there is a task registered with NIMS:RegisterTask for the given title ID.


## NIMS:ListTitles

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x0016020A] |
| 1..18 | ? |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |

# Description
This sends a HTTP request for CatalogingSOAP ListTitlesEx, for getting attributes' values specified in the input buffers for the specified title(s).


## NIMS:RegisterSelf

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x003C0002] |
| 1 | Descriptor for process ID |
| 2 | 0x10 |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Registers the current process with NIM. This is required before any networking actions can be taken.


## NIMS:RegisterTask

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00550246] |
| 1-6 | Title Download Progress |
| 7-8 | Unknown, not written by the system eShop application service command code *at* *all*. |
| 9 | Unknown, eShop always writes 0 |
| 10 | Descriptor for process ID |
| 11 | Placeholder for process ID |
| 12 | Descriptor for static buffer (id 1) |
| 13 | Pointer to the name of the title in UTF-16LE |
| 14 | Descriptor for static buffer (id 5) |
| 15 | Pointer to the name of the developer of the title in UTF-16LE |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Registers a task for sleep mode downloading. A glowing, wrapped package with the information from input words 13 and 15 will be shown on the Home Menu.


## NIMS:SetAttribute

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000B0084] |
| 1 | Length of the attribute to set (including trailing NUL) |
| 2 | Length of the value to set (including trailing NUL if string) |
| 3 | Descriptor for static buffer (id 0) |
| 4 | Pointer to the name of the attribute in ASCII to set |
| 5 | Descriptor for static buffer (id 1) |
| 6 | Pointer to the value of the attribute to set |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Sets an attribute. The name of the attribute appears to be an ASCII string. The types of the attributes may vary (research required, only ASCII strings observed).

| Attribute | Value |
|---|---|
| TIN | TIN (?). eShop sets this to (string!) "56789". |


## NIMS:StartDownload

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00420240] |
| 1-6 | Title Download Config |
| 7-8 | Unknown, not written by the system eShop application service command code *at* *all*. |
| 9 | Installation Mode |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This starts downloading the specified eShop title in the given mode.

NIMS:GetProgress may be used to monitor the progress of installation. To abort the current download, see NIMS:CancelDownload.


## NIMS:StartDownloadSimple

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00010200] |
| 1-6 | Title Download Config |
| 7-8 | Unknown, not written by the system eShop application service command code *at* *all*. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This starts downloading the specified eShop title. The installation mode for NIMS:StartDownload appears to be automatically determined. See that page for further details.


## NIMS:UnregisterTask

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00050082] |
| 1-2 | Title ID of the title whose task to remove |
| 3 | Descriptor for process ID |
| 4 | Placeholder for process ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Removes a task registered with NIMS:RegisterTask.
