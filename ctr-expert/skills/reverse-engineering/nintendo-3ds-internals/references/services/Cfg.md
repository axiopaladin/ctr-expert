# Cfg — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 11 command pages, 6172 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## Aliases / redirects

- Cfg:SetCountryCodeString → Cfg:GetCountryCodeString
- Cfg:i → Config_Services#cfg:i
- Cfg:nor → Config_Services#cfg:nor
- Cfg:s → Config_Services#cfg:s
- Cfg:u → Config_Services#cfg:u


## Cfg:GenHashConsoleUnique

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00030040] |
| 1 | 20bit application ID salt |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Hash/"ID" lower word |
| 3 | Hash/"ID" upper word |

# Description
The output hash/"ID" is the the last two words of a SHA-256 hash. This hashes an u64 console-unique field followed by the u32 appID salt. The console-unique field is loaded internally from config blkID 0x90001, which is generated from the console-unique FriendCodeSeed.


## Cfg:GetCountryCodeID

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000A0040] |
| 1 | 2-character Country-Code string |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u16 Country-Code ID (table index) |

# Description
This goes through the Country-Code table, which contains 0xBB entries. When an entry is found which contains a 2-character string, matching the input string, the u16 Country-Code ID/table-index is written to the output field. Otherwise, the output value is 0xFF. You can find a list of country codes and indices at Country Code List.


## Cfg:GetCountryCodeString

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00090040] |
| 1 | u16 Country-Code ID (table index) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | 2-character Country-Code string |

# Description
This returns the Country-Code string for the specified Country-Code ID(table-index). The input index must be < 0xBB. If the input index is >= 0xBB or is of an invalid country, the result code will be 0xD90103FA. You can find a list of country codes and indices at Country Code List.


## Cfg:GetLocalFriendCodeSeedData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04040042] ("cfg:i": 0x04040042 / 0x080F0042) |
| 1 | Size (Unused by Cfg module) |
| 2 | (Size<<4) \| 12 |
| 3 | Output data pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This copies the entire 0x110-byte buffer containing the data for the LocalFriendCodeSeed, to the output buffer. The output buffer size is not checked, therefore the size must be at least 0x110-bytes.


## Cfg:GetModelNintendo2DS

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00060000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8 output value |

# Description
This calls the code for Cfg:GetSystemModel. When the output value from that is 3 for Nintendo 2DS, the output value here is zero, otherwise the output value here is 1.


## Cfg:GetRegionCanadaUSA

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00040000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8 output value |

# Description
This first calls the code for Cfg:SecureInfoGetRegion, if the output for that is not value 1 (America) this immediately returns u8 output value 0. Otherwise, this then checks the country-code stored in the CountryInfo. If the Country-code is 18 (Canada) or 49 (USA), the output value is then set to 1, otherwise the output value is set to zero.

Also known as CFG:IsCoppacsSupported, due to the (original) purpose of this function being to determine whether to enable legally mandated restrictions in the U.S. and Canadian markets.


## Cfg:GetSystemModel

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00050000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8 output system model |

# System Model Values

| Value | Description | Codename string used by ACT-sysmodule |
|---|---|---|
| 0 | Nintendo 3DS | CTR |
| 1 | Nintendo 3DS XL | SPR |
| 2 | New_3DS | KTR |
| 3 | Nintendo 2DS | FTR |
| 4 | New_3DS XL | RED |
| 5 | New 2DS XL | JAN |

# Description
This uses the code for CfgS:GetConfigInfoBlk8 to load 4-bytes from blkID 0x000F0004. The first u8 from this output is written to the command-response output u8. When this value=3 for Nintendo 2DS, this uses the code for CfgS:SecureInfoGetSerialNo to load the SerialNo. The first byte from the SerialNo must be 'A' (retail 2DS) or 'P' (devkit 2DS) when the above value is set for Nintendo 2DS, otherwise this returns error 0xD8A10006 and clears the output u8 to value zero.


## Cfg:SecureInfoGetRegion

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00020000] (Alternate headers: "cfg:s"/"cfg:i" = 0x04060000, "cfg:i" = 0x08160000) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8 region value loaded from SecureInfo offset 0x100, from the already-loaded SecureInfo buffer. |

In addition to the region lock enforced by Home Menu, some 3DS software will use this function to enforce additional region-lock in case you use an alternate launcher. As such, region spoofing is often necessary


## Cfg:TranslateCountryInfo

# Request

- Header code [0x00080080]
- Original country info
- (u8) Translation direction (0: versionB->versionA; 1: versionA->versionB)

# Response

- Header code [0x00080080]
- Result code
- Translated country info

# Description
 This goes through table matching country info code between version A and version B. If the specified code doesn't exist in the table, the original code is returned as the translated code. Currently the table only contains 5 entries, all of which are in country 0x6E (GB, United Kingdom):

| Version A code | Version B code |
|---|---|
| 00 00 03 6E | 00 00 04 6E |
| 00 00 04 6E | 00 00 05 6E |
| 00 00 05 6E | 00 00 06 6E |
| 00 00 06 6E | 00 00 07 6E |
| 00 00 07 6E | 00 00 03 6E |


## Cfg:UpdateConfigBlk00040003

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04090000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This updates the 12-byte config block with blkID 0x00040003, and writes the updated config to the NAND savegame.


## Cfg:UpdateConfigNANDSavegame

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04030000] ("cfg:i": 0x04030000 / 0x08030000) |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This writes the Config buffer in memory to the Cfg NAND savegame.
