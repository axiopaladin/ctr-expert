# PSPXI — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 6 command pages, 5080 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## PSPXI:EncryptDecryptAes

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000401C4] |
| 1 | Size in bytes |
| 2-5 | IV / CTR |
| 6 | u8 Algorithm Type (0..5) |
| 7 | u8 Key Type (0..7) |
| 8 | (size<<8) \| 0x4 |
| 9 | Source pointer |
| 10 | (size<<8) \| 0x14 |
| 11 | Destination pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00040140] |
| 1 | Result code |
| 2-5 | Output IV / CTR: this is the IV/CTR which would be used if the crypto operation were to continue. |

# Algorithm Types

| Type | Description |
|---|---|
| 0 | CBC Encrypt |
| 1 | CBC Decrypt |
| 2 | CTR Encrypt |
| 3 | CTR Decrypt |
| 4 | CCM Encrypt |
| 5 | CCM Decrypt |

# Key Types

| Type | AES Engine Keyslot | Description |
|---|---|---|
| 0 | 0x0D | Used to decrypt the SSL client cert/private-key stored in ClCertA. |
| 1 | 0x2D | Used to generate the UDS local-WLAN CCMP key. |
| 2 | 0x31 | This is used by NS for the APT AES-CCM Wrap/Unwrap commands. These two NS commands are used by the Mii Maker application for the encrypted Mii data in the Mii QR codes. |
| 3 | 0x38 | BOSS |
| 4 | 0x32 | ? |
| 5 | 0x39 | This is used by the Download Play module for calculating a 32bit checksum over the entire UDS application data-fames, stored in the DLP data-frame header. |
| 6 | 0x2E | This is used by the StreetPass CECD module to generate the CCMP key passed to nwm::CEC commands, when beginning StreetPass communications. |
| 7 | Invalid |  |
| 8 | 0x36 | Used by the the friends module for ApproachContext encryption. See FRDU:GetMyApproachContext. Support for this keytype was added with the NATIVE_FIRM updated with 2.2.0-X. When the running NATIVE_FIRM doesn't support this keytype, the result is the same as using keytype7. |
| 9 | 0x39 | This is used by the NFC module. Support for this keytype was added with the NATIVE_FIRM updated with 9.3.0-X. When the running NATIVE_FIRM doesn't support this keytype, the result is the same as using keytype7. Before selecting this keyslot, Process9 writes a keyY from the Process9 .(ro)data section(keydata is different for retail/dev units) to this keyslot. Once finished with crypto, Process9 restores the original keyY to this keyslot. |
| >=10 | Invalid, same as keytype7. |  |

# Description
This is used to encrypt/decrypt data via the AES engine. AES-CCM is not supported by this command, PSPXI:EncryptSignDecryptVerifyAesCcm must be used for AES-CCM instead.


## PSPXI:EncryptSignDecryptVerifyAesCcm

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00050284] |
| 1 | Input buffer size |
| 2 | Output buffer size |
| 3 | Total CBC-MAC associated data, in bytes. |
| 4 | Total data size, in bytes. |
| 5 | MAC size in bytes. |
| 6-8 | Nonce |
| 9 | Algorithm Type (0..5) |
| 10 | Key Type (0..7) |
| 11 | (inbufsize<<8) \| 0x4 |
| 12 | Source pointer |
| 13 | (outbufsize<<8) \| 0x14 |
| 14 | Destination pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# MAC
For AES-CCM encryption, the output MAC is written to outputbufptr+(totaldatasize). For AES-CCM decryption, the input MAC is located at inputbufptr+(totalassocdata+totaldatasize). For AES-CCM decryption when the calculated MAC is invalid, error-code 0xC9010401 is returned.

# Description
This is similar to PSPXI:EncryptDecryptAes, except this command is only used for AES-CCM. For AES-CCM encryption, the output buffer size must include the MAC, for AES-CCM decryption the input buffer size must include the MAC.


## PSPXI:GenerateRandomBytes

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000D0042] |
| 1 | Output buffer size |
| 2 | (Size<<8) \| 0x4 |
| 3 | Output buffer pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description

Generates random bytes using the FIPS 186-2 (change notice 1) appendix 3 generator using SHA-1.


## PSPXI:GetCTRCardAutoStartupBit

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00080000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | 1 if the auto startup bit is set, 0 otherwise. |

# Description
This command returns whether the cartridge's auto start bit is set.


## PSPXI:GetDeviceId

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000B0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x000B0000] |
| 1 | Result code |
| 2 | DeviceId |

# Description
This retrieves the DeviceId, which is also used internally for the first hex word in the CTCert cert ID.


## PSPXI:GetLocalFriendCodeSeed

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000A0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x000A0000] |
| 1 | Result code |
| 2 | LocalFriendCodeSeed lower word |
| 3 | LocalFriendCodeSeed upper word |

# Description
This retrieves the LocalFriendCodeSeed/64-bit consoleID from an u64 already in memory(that memory is initialized by bootrom), which is not loaded from NAND. The source data this retrieves, is also used to generate the console-unique part of the TWL keyslots, and can be used as part of the keyY when movable.sed doesn't exist.
