# PS — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 6 command pages, 3398 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## PS:EncryptDecryptAes

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00040204] |
| 1 | Size in bytes |
| 2 | Destination size in bytes (Unused) |
| 3-6 | IV / CTR |
| 7 | u8 Algorithm Type (0..5) |
| 8 | u8 Key Type (0..7) |
| 9 | (size<<4) \| 10 |
| 10 | Source pointer |
| 11 | (size<<4) \| 12 |
| 12 | Destination pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code [0x00040144] |
| 1 | Result code |
| 2-5 | See here. |

# Description
This is a wrapper for PSPXI:EncryptDecryptAes. Before using this PSPXI command, PS module will check whether the algorithm type is AES-CCM. PS module will return error-code 0xC90107E8 when the algorithm type is AES-CCM, since PSPXI:EncryptDecryptAes doesn't support AES-CCM. When the algorithm type is AES-CBC, PS module will clear the low 4-bits of the data size.


## PS:EncryptSignDecryptVerifyAesCcm

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00050284] |
| 1 | Input buffer size, unused by PS module. |
| 2 | Total CBC-MAC associated data, in bytes. |
| 3 | Total data size, in bytes. |
| 4 | Output buffer size, unused by PS module. |
| 5 | MAC size in bytes. |
| 6-8 | Nonce |
| 9 | Algorithm Type (0..5) |
| 10 | Key Type (0..7) |
| 11 | (inbufsize<<4) \| 10 |
| 12 | Source pointer |
| 13 | (outbufsize<<4) \| 12 |
| 14 | Destination pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This is a wrapper for PSPXI:EncryptSignDecryptVerifyAesCcm. The algorithm type must be AES-CCM, otherwise PS module will return error-code 0xC90107E8. When the CBC-MAC total associated data-size is not aligned to 0x10-bytes, or when MAC size bit0 is set / MAC size is >16-bytes, PS module will return error-code 0xC90107EC. PS module automatically determines the input/output buffer sizes for the specified algorithm-type for PSPXI:EncryptSignDecryptVerifyAesCcm, using the specified sizes for this command.


## PS:GetCTRCardAutoStartupBit

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00090000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | 1 if the auto startup bit is set, 0 otherwise. |

# Description
This is a wrapper for PSPXI:GetCTRCardAutoStartupBit.


## PS:SeedRNG

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000C0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This initializes a stack buffer using data from svcGetSystemTick and various commands, then passes this buffer to PSPXI:SeedRNG. Then this returns 0.


## PS:SignRsaSha256

# Request

- Header code [0x00010244]
- [8 words] SHA256 hash to sign.
- Unused. Intended as the signature size.
- static buffer descriptor (id 0) + pointer word: RSA context buffer
- mapped buffer descriptor ( bytes) + pointer word: Signature buffer

# Response

- Header code
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Signature buffer. Size for the translate-header is hard-coded to 0x100.


## PS:VerifyRsaSha256

# Request

- Header code [0x00020244]
- [8 words] SHA256 hash to compare with.
- Unused. Intended as the signature size.
- static buffer descriptor (id 0) + pointer word: RSA context buffer
- mapped buffer descriptor ( bytes) + pointer word: Signature buffer

# Response

- Header code
- Result code
- mapped buffer descriptor ( bytes) + pointer word: Signature buffer. Size for the translate-header is hard-coded to 0x100.
