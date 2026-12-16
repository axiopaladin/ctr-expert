# AMNet — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 41 command pages, 15492 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## Aliases / redirects

- AMNet:ContentAbortInstall → AMNet:InstallContentAbort
- AMNet:ContentFinalizeInstall → AMNet:InstallContentFinalize
- AMNet:FinishInstallToMedia → AM:FinishInstallToMedia
- AMNet:GetCTCert → AMNet:GetDeviceCert
- AMNet:GetContentIndexes → AMNet:GetCurrentImportContentContextList
- AMNet:GetContentsInfo → AMNet:GetCurrentImportContentContexts
- AMNet:GetDeviceID → AM:GetDeviceID
- AMNet:GetPendingTitleList → AM:GetPendingTitleList
- AMNet:GetRightsOnlyTicketData → AMNet:ExportLicenseTicket
- AMNet:GetTitleIDList → AM:GetTitleList
- AMNet:GetTitleIDList2 → AMNet:GetPendingTitleList
- AMNet:GetTitleIDList3 → AM:GetTicketList
- AMNet:GetTotalContents → AMNet:GetNumCurrentImportContentContexts
- AMNet:InstallContentAbort → AMNet:StopImportContent
- AMNet:InstallContentBegin → AMNet:BeginImportContent
- AMNet:InstallContentFinalize → AMNet:InstallContentFinish
- AMNet:InstallContentFinish → AMNet:EndImportContent
- AMNet:InstallContentResume → AMNet:ResumeImportContent
- AMNet:InstallTicketAbort → AMNet:CancelImportTicket
- AMNet:InstallTicketBegin → AMNet:BeginImportTicket
- AMNet:InstallTicketFinalize → AMNet:InstallTicketFinish
- AMNet:InstallTicketFinish → AMNet:EndImportTicket
- AMNet:InstallTitleAbort → AMNet:StopImportTitle
- AMNet:InstallTitleAbortTMD → AMNet:CancelImportTitle
- AMNet:InstallTitleBegin → AMNet:BeginImportTitle
- AMNet:InstallTitleFinish → AMNet:EndImportTitle
- AMNet:InstallTitleResume → AMNet:ResumeImportTitle
- AMNet:InstallTitleSetContentIndices → AMNet:CreateImportContentContexts
- AMNet:InstallTitlesFinish → AMNet:CommitImportTitles
- AMNet:InstallTitlesFinishFIRM → AMNet:CommitImportTitlesAndUpdateFirmwareAuto
- AMNet:InstallTmdAbort → AMNet:CancelImportTmd
- AMNet:InstallTmdBegin → AMNet:BeginImportTmd
- AMNet:InstallTmdFinalize → AMNet:InstallTmdFinish
- AMNet:InstallTmdFinish → AMNet:EndImportTmd
- AMNet:ListTitles → AM:GetTitleInfo
- AMNet:ListTitles2 → AM:GetPendingTitleInfo
- AMNet:OpenContentDisc → AMNet:InstallContentResume
- AMNet:OpenContentEncrypted → AMNet:InstallContentBegin
- AMNet:OpenTMD → AMNet:InstallTmdBegin
- AMNet:OpenTicket → AMNet:InstallTicketBegin
- AMNet:SetCertificates → AMNet:ImportCertificates
- AMNet:TMDAbortInstall → AMNet:InstallTmdAbort
- AMNet:TMDFinalizeInstall → AMNet:InstallTmdFinalize
- AMNet:TicketAbortInstall → AMNet:InstallTicketAbort
- AMNet:TicketFinalizeInstall → AMNet:InstallTicketFinalize
- AMNet:TitleIDListGetTotal → AM:GetTitleCount
- AMNet:TitleIDListGetTotal2 → AM:GetPendingTitleCount
- AMNet:TitleIDListGetTotal3 → AM:GetTicketCount


## AMNet:BeginImportContent

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x080E0040] |
| 1 | u16, Content Index |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | 0x10 |
| 3 | Content Handle |

# Description
This is used to open a content, with the TMD content type encrypted flag. This is normally used for content installation. The data written to the opened file is the raw encrypted data from Nintendo's CDN servers.


## AMNet:BeginImportTicket

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08010000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | 0x10 |
| 3 | Ticket Handle |


## AMNet:BeginImportTitle

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08040100] |
| 1 | Media Type |
| 2-3 | u64, Title ID |
| 4 | u8, Database (0 = title.db, 1 = tmp*.db) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## AMNet:BeginImportTitleForOverWrite

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x082800C0] |
| 1 | Media Type |
| 2-3 | u64, Title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## AMNet:BeginImportTmd

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x080A0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | 0x10 |
| 3 | TMD Handle |


## AMNet:CalculateContextRequiredSize

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08250102] |
| 1 | Media Type |
| 2-3 | u64, Title ID |
| 4 | Content Count |
| 5 | ((Content Count * 2) << 4) \| 0xA |
| 6 | Content Indices Input Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-3 | u64, Required Size |


## AMNet:CancelImportContent

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08110002] |
| 1 | 0x10 |
| 2 | Content Handle (closed automatically) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## AMNet:CancelImportTicket

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08020002] |
| 1 | 0x10 |
| 2 | Ticket Handle (closed automatically) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## AMNet:CancelImportTitle

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08070000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is used to abort title installation when installing the TMD fails.


## AMNet:CancelImportTmd

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x080B0002] |
| 1 | 0x10 |
| 2 | TMD Handle (closed automatically) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## AMNet:CommitImportTitles

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x080900C2] |
| 1 | Media Type |
| 2 | Title count |
| 3 | u8, cleanup (0 = no cleanup, 1 = cleanup) |
| 4 | ((Title Count * 8) << 4) \| 0xA |
| 5 | Title IDs Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
See this for how the system finalizes title installation.


## AMNet:CommitImportTitlesAndUpdateFirmwareAuto

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x081B00C2] |
| 1 | Media Type |
| 2 | Title Count |
| 3 | u8, cleanup (0 = no cleanup, 1 = cleanup) |
| 4 | ((Title Count * 8) << 4) \| 0xA |
| 5 | Title IDs Input Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
See this for how the system finalizes title installation. When AM module handles this command, AM module will use AMPXI command 0x00420142 if a NATIVE_FIRM install is needed, regardless of whether the NATIVE_FIRM titleID was specified in the input buffer. If the NATIVE_FIRM titleID was specified in the input titleID list and the title-version from AMPXI:GetTitleList is the latest version, then if the version from AMPXI:GetTitleTemporaryInfo is newer than the current version AMPXI command 0x00420142 is used. Otherwise when a NATIVE_FIRM install is not needed, AMPXI command 0x002A00C2 is used instead.


## AMNet:CreateImportContentContexts

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x080D0042] |
| 1 | Content Index Count |
| 2 | ((Content Index Count * 2) << 4) \| 0xA |
| 3 | u16*, Content Indices Input Buffer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## AMNet:DeleteAllDemoLaunchInfos

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08270000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## AMNet:DeleteTicketId

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x081C0100] |
| 1-2 | u64, Ticket Title ID |
| 3-4 | u64, Ticket ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Wraps AMPXI:DeleteTicketId.


## AMNet:EndImportContent

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08120002] |
| 1 | 0x10 |
| 2 | Content Handle (closed automatically) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## AMNet:EndImportTicket

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08030002] |
| 1 | 0x10 |
| 2 | Ticket Handle (closed automatically) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## AMNet:EndImportTitle

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08080000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## AMNet:EndImportTmd

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x080C0042] |
| 1 | bool, ? (usually true) |
| 2 | 0x10 |
| 3 | TMD Handle (closed automatically) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## AMNet:ExportLicenseTicket

TID high value must be 0x0004000D, otherwise this will return 0xE0E0803C. 
# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08210142] |
| 1 | Ticket Data Size |
| 2-3 | u64, Ticket Title ID |
| 4-5 | u64, Ticket ID |
| 6 | (Ticket Data Size << 4) \| 0xC |
| 7 | Ticket Data Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Actual Ticket Data Size |

Wraps AMPXI:ExportLicenseTicket.


## AMNet:ExportTicketWrapped

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08290184] |
| 1 | Crypted ticket buffer length |
| 2 | 256 |
| 3-4 | u64, Title ID |
| 5-6 | u64, Ticket ID |
| 7 | (CryptedTicketBufferLength << 8) \| 0xC |
| 8 | Crypted ticket buffer output pointer |
| 9 | (256 << 8) \| 0x1C |
| 10 | Wrapped AES key/IV buffer (size 256) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x082900C1] |
| 1 | Result code |
| 2 | Output crypted ticket buffer length |
| 3 | Output wrapped AES key/IV length (should be 256) |

# Description
Wrapper for AMPXI:ExportTicketWrapped.

Before calling the AMPXI command, checks the input titleID-high, if it's 0x00048001 (TWL system), 0x00040001 (dlplay child),  or has category flag system (bit 4 set), then returns 0xE0E0803C.


## AMNet:FindCurrentContentInfos

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08230044] |
| 1 | Content Info Count |
| 2 | ((Content Info Count * 2) << 4) \| 0xA |
| 3 | Content Info Indices Input Pointer |
| 4 | ((Content Info Count * 0x18) << 4) \| 0xC |
| 5 | Content Infos Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## AMNet:GetCurrentImportContentContextList

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08140042] |
| 1 | Import Content Context Count |
| 2 | ((Import Content Context Count * 2) << 4) \| 0xC |
| 3 | Import Content Context Indices Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of Read Import Content Context Indices |

# Description
Wraps AMPXI:GetCurrentImportContentContextList.


## AMNet:GetCurrentImportContentContexts

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08150044] |
| 1 | Import Content Context Count |
| 2 | ((Import Content Context Count * 2) << 4) \| 0xA |
| 3 | Import Content Context Indices Input Pointer |
| 4 | ((Import Content Context Count * 0x18) << 4) \| 0xC |
| 5 | Import Content Contexts Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Wraps AMPXI:GetCurrentImportContentContexts.


## AMNet:GetDeviceCert

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08180042] |
| 1 | Size |
| 2 | (Size << 4) \| 0xC |
| 3 | Device Cert Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | s32, internal pxi:am9 result code. |

# Description
This is a wrapper for AMPXI:GetCTCert.


## AMNet:GetNumCurrentContentInfos

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08220000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of Content Infos |

Wraps AMPXI:GetNumCurrentContentInfos.


## AMNet:GetNumCurrentImportContentContexts

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08130000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of Current Import Content Contexts |

# Description
Wraps AMPXI:GetNumCurrentImportContentContexts.


## AMNet:GetNumTicketIds

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x081D0080] |
| 1-2 | u64, Ticket Title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of Ticket IDs |

# Description
Wraps AMPXI:GetNumTicketIds.


## AMNet:GetNumTicketsOfProgram

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x081F0080] |
| 1-2 | u64, Title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of Tickets |


## AMNet:GetTicketIdList

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x081E0102] |
| 1 | Ticket ID Count |
| 2-3 | u64, Ticket Title ID |
| 4 | bool, whether or not to verify the tickets as they're being read |
| 5 | ((Ticket ID Count * 8) << 4) \| 0xC |
| 6 | Ticket IDs Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of Read Ticket IDs |

Wraps AMPXI:GetTicketIdList.


## AMNet:ImportCertificate

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x081A0042] |
| 1 | Certificate Size |
| 2 | (Certificate Size << 4) \| 0xA |
| 3 | Certificate Input Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## AMNet:ImportCertificates

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08190108] |
| 1 | First Certificate Size |
| 2 | Second Certificate Size |
| 3 | Third Certificate Size |
| 4 | Fourth Certificate Size |
| 5 | (First Certificate Size << 4) \| 0xA |
| 6 | First Certificate Input Pointer |
| 7 | (Second Certificate Size << 4) \| 0xA |
| 8 | Second Certificate Input Pointer |
| 9 | (Third Certificate Size << 4) \| 0xA |
| 10 | Third Certificate Input Pointer |
| 11 | (Fourth Certificate Size << 4) \| 0xA |
| 12 | Fourth Certificate Input Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is called before AMNet:BeginImportTicket to set the certificate chain for the tickets to be installed. You can submit up to four certificates at a time, and if you have more than four, you can make multiple calls. If you have less than four certificates, you can pass in NULL for the pointers, 0 for the sizes, and value 10 for the buffer-headers(word before the buf-ptr(s)).

This also verifies each cert with the issuer, etc. When attempting to use this command with the exact same cert which was already added with this command, this command will return 0 without actually adding the cert to the chain(no additional cert in ARM9-mem anywhere).

This is a wrapper for AMPXI command 0x003D0108.


## AMNet:ListCurrentContentInfos

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08240082] |
| 1 | Content Info Count |
| 2 | Offset |
| 3 | ((Content Info Count * 0x18) << 4) \| 0xC |
| 4 | Content Infos Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of Read Content Infos |

# Description
Wraps AMPXI:ListCurrentContentInfos.


## AMNet:ListTicketInfos

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08200102] |
| 1 | Ticket Count |
| 2-3 | u64, Title ID |
| 4 | Offset |
| 5 | ((Ticket Count * 0x18) << 4) \| 0xC |
| 6 | Ticket Infos Output Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Number of Read Ticket Infos |


## AMNet:ResumeImportContent

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08100040] |
| 1 | u16, Content Index |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2-3 | u64, Resume offset |
| 4 | 0x10 |
| 5 | Content Handle |

# Description
This is used to open a content, with the TMD content type disc flag. This is normally used for content installation.


## AMNet:ResumeImportTitle

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x080600C0] |
| 1 | Media Type |
| 2-3 | u64, Title ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This resumes installing a title, when the TMD was already installed prior to this.


## AMNet:Sign

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08160146] |
| 1 | 0x3C (Signature output size) |
| 2 | 0x180 (Certificate output size) |
| 3-4 | u64, Title id |
| 5 | Data input size |
| 6 | (Input size << 4) \| 0xA |
| 7 | Data input pointer |
| 8 | (0x3C << 4) \| 0xC |
| 9 | Signature output pointer |
| 10 | (0x180 << 4) \| 0xC |
| 11 | Certificate output pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | AM internal error value (? Treated like an error value by NIM) |

# Description
Wraps AMPXI:Sign.

Signs given data with ECC, returning generated signature and certificate.

Certificate is signed with ECDSA with SHA256 and holds an ECC public key.
Signed with the device certificate.
ECC public key on certificate appears to be randomly generated on call(?).

Used by NIM to sign a message that's not sent over SOAP, however the device certificate, output signature and output certificate of the message are.


## AMNet:StopImportContent

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x080F0002] |
| 1 | 0x10 |
| 2 | Content Handle (closed automatically) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## AMNet:StopImportTitle

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08050000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is used to abort title installation when installing content fails.


## AMNet:UpdateImportContentContexts

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08260042] |
| 1 | Import Content Context Count |
| 2 | ((Import Content Context Count * 2) << 4) \| 0xA |
| 3 | Import Content Context Indices Input Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Wraps AMPXI:UpdateImportContentContexts.


## AMNet:Verify

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08170146] |
| 1-2 | u64, ? |
| 3 | ? Size 1 |
| 4 | ? Size 2 |
| 5 | ? Size 3 |
| 6 | (? Size 1 << 4) \| 0xA |
| 7 | ? Input Pointer 1 |
| 8 | (? Size 2 << 4) \| 0xA |
| 9 | ? Input Pointer 2 |
| 10 | (? Size 3 << 4) \| 0xA |
| 11 | ? Input Pointer 3 |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | ? |

# Description
Stubbed, returns 0xF8C083F4.
