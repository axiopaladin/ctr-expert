# CfgI — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 12 command pages, 5542 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## CfgI:CreateConfigInfoBlk

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x080400C2] |
| 1 | BlkID |
| 2 | Size |
| 3 | u16 block flags |
| 4 | (Size<<4) \| 10 |
| 5 | Input data pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This creates a new info-blk in the Cfg savegame buffer in memory. The new block is added to the end of the list of entries. This only writes to the buffer in memory, the NAND savegame is not updated. The value for the flags field must be one of the following, otherwise an error is returned: 8, 12, 10, or 14.


## CfgI:DeleteConfigNANDSavefile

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
This deletes the "config" file stored in the NAND Config_Savegame.


## CfgI:DeleteCreateNANDLocalFriendCodeSeed

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x080D0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This deletes the NAND LocalFriendCodeSeed file, then recreates it using the LocalFriendCodeSeed data stored in memory.


## CfgI:DeleteCreateNANDSecureInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08120000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This deletes the NAND SecureInfo file, then recreates it using the SecureInfo data stored in memory.


## CfgI:FormatConfig

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08060000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This first executes the code used by CfgI:DeleteConfigNANDSavefile. This then initializes the configuration by creating/writing the config info-blocks. Then this executes the code used by Cfg:UpdateConfigNANDSavegame.

After using this command, the system will start System Setup at next system-boot.


## CfgI:SecureInfoGetData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08140042] |
| 1 | Size, normally 0x11. |
| 2 | 12 \| (Size<<4) |
| 3 | Buffer for the 0x11-byte data following the SecureInfo signature, from the already-loaded SecureInfo buffer. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CfgI:SecureInfoGetSignature

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08150042] |
| 1 | Size, normally 0x100. This is unused by Cfg module. |
| 2 | 12 \| (Size<<4) |
| 3 | Buffer for the 0x100-byte RSA-2048 SecureInfo signature, from the already-loaded SecureInfo buffer. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## CfgI:SetGetLocalFriendCodeSeedData

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x080B0082] |
| 1 | Size |
| 2 | u8 flag |
| 3 | (Size<<4) \| 12 |
| 4 | Output data pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
The input size should be 0x10-bytes, this is not checked by Cfg module. When the input flag is non-zero, this uses PS:GetLocalFriendCodeSeed. The output data is written to LocalFriendCodeSeed+0x108(in memory), and the 8-bytes at +0x100 are cleared.

The 0x10-bytes at LocalFriendCodeSeed+0x100 are then copied to the output buffer.


## CfgI:SetLocalFriendCodeSeedSignature

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x080C0042] |
| 1 | Buffer size |
| 2 | 10 \| (Size<<4) |
| 3 | Signature buffer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
When u8 LocalFriendCodeSeed_state+0x21 == 0, this returns error 0xD8A103F8. This overwrites the LocalFriendCodeSeed RSA-signature data stored in memory(not the one stored in NAND) with the input data. This then writes u8 value zero to LocalFriendCodeSeed_state+0x20.

Setting +0x20 to zero results in most SecureInfo commands being unusable. For those to be usable again, CfgI:VerifySigSecureInfo must be used. The +0x20 u8 will only be restored to value 1 if CfgI:VerifySigSecureInfo is successful.


## CfgI:SetSecureInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08110084] |
| 1 | SecureInfo data buffer size |
| 2 | Signature buffer size |
| 3 | 10 \| (SecureInfo_databufsize<<4) |
| 4 | Buffer for the 0x11-byte SecureInfo data following the signature, this is written to the SecureInfo buffer in memory. |
| 5 | 10 \| (Signature_bufsize<<4) |
| 6 | Buffer for the 0x100-byte RSA-2048 SecureInfo signature, this is written to the SecureInfo buffer in memory. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | 10 \| (SecureInfo_databufsize<<4) |
| 3 | Buffer for the 0x11-byte SecureInfo data following the signature. |
| 4 | 10 \| (Signature_bufsize<<4) |
| 5 | Buffer for the 0x100-byte RSA-2048 SecureInfo signature. |

# Description
This overwrites the SecureInfo data stored in memory with the input data. The signature-set code has the same result as CfgI:SetLocalFriendCodeSeedSignature, except for SecureInfo.


## CfgI:VerifySigLocalFriendCodeSeed

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x080E0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This verifies the RSA signature for the LocalFriendCodeSeed data already stored in memory.


## CfgI:VerifySigSecureInfo

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x08130000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This verifies the RSA signature for the SecureInfo data already stored in memory.
