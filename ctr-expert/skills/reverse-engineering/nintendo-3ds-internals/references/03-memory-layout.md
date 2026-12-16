# 3DS Memory Layout and Address Maps

## Memory layout

### Physical Memory

#### ARM11

| Old 3DS | Address | Size | Description |
|---|---|---|---|
| Yes | `0x00000000` | `0x00010000` | Bootrom (super secret code/data @ 0x8000) |
| Yes | `0x00010000` | `0x00010000` | Bootrom mirror |
| Yes | `0x10000000` | ? | IO memory |
| Yes | `0x17E00000` | `0x00002000` | MPCore private memory region |
| No | `0x17E10000` | `0x00001000` | L2C-310 r3p3 Level 2 Cache Controller (2MB) |
| Yes | `0x18000000` | `0x00600000` | VRAM (divided in two areas VRAM A and B, four banks in total) |
| No | `0x1F000000` | `0x00400000` | New_3DS additional memory |
| Yes | `0x1FF00000` | `0x00080000` | DSP memory |
| Yes | `0x1FF80000` | `0x00080000` | AXI WRAM |
| Yes | `0x20000000` | `0x08000000` | FCRAM |
| No | `0x28000000` | `0x08000000` | New_3DS FCRAM extension |
| Yes | `0xFFFF0000` | `0x00010000` | Bootrom mirror |

#### 0x17E10000

The 32-bit register at 0x17E10000+0x100 only has bit 0 set when, on New 3DS, PTMSYSM:ConfigureNew3DSCPU was used with bit 1 set for the input value (the L2 cache flag). All other bits in this register are normally all-zero. Therefore, bit 0 set = new cache hardware enabled, bit 0 clear = new cache hardware disabled. This bit is how the ARM11 kernel checks whether the additional cache hardware is enabled).

To enable the additional cache hardware, the following is used by the ARM11 kernel:
* Sets bit 0 in 32-bit register 0x17E10000+0x100.

To disable the additional cache hardware, the following is used by the ARM11 kernel:
* Writes value 0xFFFF to 32-bit register 0x17E10000+0x77C.
* Waits for bit 0 in 32-bit register 0x17E10000+0x730 to become clear.
* Writes value 0x0 to 32-bit register 0x17E10000+0x0.
* Clears bit 0 in 32-bit register 0x17E10000+0x100.

#### 0x1F000000 (New 3DS only)

This area is used by QTM Services and Kernel11,starting at offset 0x200000, size 0x180000. This area is not accessible to the GPU on the old 3DS. The old 3DS and New 3DS GSP module has vaddr->physaddr conversion code for this entire region. On the New 3DS, only the first 0x200000 bytes (half of this memory) are accessible to the GPU.

#### ARM9

| Old 3DS | Address | Size | Description |
|---|---|---|---|
| Yes | `0x00000000` | `0x08000000` | Instruction TCM, repeating each 0x8000 bytes. |
| Yes | `0x01FF8000` | `0x00008000` | Instruction TCM (Accessed by the kernel and process by this address) |
| Yes | `0x07FF8000` | `0x00008000` | Instruction TCM (Accessed by bootrom by this address) |
| Yes | `0x08000000` | `0x00100000` | ARM9-only internal memory (ARM7's internal regions are mapped here as well) |
| No | `0x08100000` | `0x00080000` | New_3DS ARM9-only extension, only enabled when a certain CONFIG register is set. |
| Yes | `0x10000000` | `0x08000000` | IO memory |
| Yes | `0x18000000` | `0x00600000` | VRAM (divided in two banks, VRAM and VRAMB) |
| Yes | `0x1FF00000` | `0x00080000` | DSP memory |
| Yes | `0x1FF80000` | `0x00080000` | AXI WRAM |
| Yes | `0x20000000` | `0x08000000` | FCRAM |
| No | `0x28000000` | `0x08000000` | New_3DS FCRAM extension |
| Yes | `0xFFF00000` | `0x00004000` | Data TCM (Mapped during bootrom). Enabled at the time Boot9 jumps to FIRM, however Kernel9+arm9loader disables it. |
| Yes | `0xFFFF0000` | `0x00010000` | Bootrom, the main region is at +0x8000, which is disabled during system boot. |

### ARM9 MPU Regions

For the below instruction permissions: RO = memory is executable, while None = not-executable.

#### NATIVE_FIRM/SAFE_MODE_FIRM ARM9 kernel

| Region | Address | Size | Privileged-mode data permissions | User-mode data permissions | Privileged-mode instruction permissions | User-mode instruction permissions |
|---|---|---|---|---|---|---|
| 0 | `0xFFFF0000` | `32KB/0x8000` | RO | None | RO | None |
| 1 | `0x01FF8000` | `32KB/0x8000` | RW | RW | RO | RO |
| 2 | `0x08000000` | `1MB/0x100000. >=8.0.0-X: 2MB/0x200000.` | RW | RW | RO | RO |
| 3 | `0x10000000` | `128KB/0x20000` | RW | RW | None | None |
| 4 | `0x10100000` | `512KB/0x80000` | RW | RW | None | None |
| 5 | `0x20000000` | `128MB/0x8000000. >=8.0.0-X: 256MB/0x10000000.` | RW | RW | None | None |
| 6 | `0x08000000` | `128KB/0x20000` | RW | None | RO | None |
| 7 | `0x08020000` | `<3.0.0-5: 64KB/0x10000. >=3.0.0-5: 32KB/0x8000.` | RW | None | RO | None |

The above is the MPU region settings setup by the ARM9-kernel in the crt0.

The New3DS ARM9-kernel MPU region settings are the same as the Old3DS MPU region settings for >=8.0.0-X.

At the start of the Process9 function executed in kernel-mode via svc7b during firm-launching, it changes some MPU region settings. At the end of that function, before it uses the ARM9/ARM11 entrypoint fields, it disables MPU.

#### New3DS ARM9-loader

| Region | Address | Size | Privileged-mode data permissions | User-mode data permissions | Privileged-mode instruction permissions | User-mode instruction permissions |
|---|---|---|---|---|---|---|
| 0 | `0xFFFF0000` | `32KB/0x8000` | RO | None | RO | None |
| 1 | `0x01FF8000` | `32KB/0x8000` | RW | None | RO | None |
| 2 | `0x08000000` | `2MB/0x200000` | RW | None | RO | None |
| 3 | `0x10000000` | `128KB/0x20000` | RW | None | None | None |

MPU regions 4-7 are disabled. Note that the entire ARM9-loader runs in SVC-mode.

#### TWL_FIRM/AGB_FIRM ARM9 kernel

| Region | Address | Size | Privileged-mode data permissions | User-mode data permissions | Privileged-mode instruction permissions | User-mode instruction permissions |
|---|---|---|---|---|---|---|
| 0 | `0xFFFF0000` | `32KB/0x8000` | RO | None | RO | None |
| 1 | `0x01FF8000` | `32KB/0x8000` | RW | RW | RO | RO |
| 2 | `0x08000000` | `1MB/0x100000. New3DS: 2MB/0x200000.` | RW | RW | RO | RO |
| 3 | `0x10000000` | `2MB/0x200000.` | RW | RW | None | None |
| 4 | `0x1FF00000` | `512KB/0x80000` | RW | RW | None | None |
| 5 | `0x20000000` | `128MB/0x8000000. New3DS: 256MB/0x10000000.` | RW | RW | None | None |
| 6 | `0x08000000` | `<3.0.0-X: 256KB/0x40000. >=3.0.0-X: 128KB/0x20000` | RW | None | RO | None |
| 7 | `0x08080000` | `128KB/0x20000` | RW | RW | RO | RO |

#### Boot9

| Region | Address | Size | Privileged-mode data permissions | User-mode data permissions | Privileged-mode instruction permissions | User-mode instruction permissions |
|---|---|---|---|---|---|---|
| 0 | `0x20000000` | `0x08000000` | None | None | None | None |
| 1 | `0x10000000` | `0x10000000` | RW | RW | None | None |
| 2 | `0x08000000` | `0x00100000` | RW | RW | None | None |
| 3 | `0x08000000` | `0x00000400` | RW | RW | RO | RO |
| 4 | `0xFFF00000` | `0x00004000` | RW | RW | None | None |
| 5 | `0x07FF8000` | `0x00008000` | RW | RW | RO | RO |
| 6 | `0xFFFF0000` | `0x00010000` | RO | RO | RO | RO |
| 7 | `0x1FFFE000` | `0x00000800` | RW | RW | None | None |

* Instruction cachable bits = 0x40(only enabled for region6).
* Data cachable bits = 0x44(only enabled for region2 and region6).
* Data bufferable bits = 0x44(only enabled for region2 and region6).

These are the same for both Old3DS/New3DS.

### ARM9 ITCM

| ITCM mirror address | ITCM bootrom mirror address | Offset | Size | Description |
|---|---|---|---|---|
| `0x01FF8000` |  | `0x0` | `0x3700` | Uninitialized memory. |
| `0x01FFB700` | `0x07FFB700` | `0x3700` | `0x100` | The unprotected ARM9-bootrom code copies code from unprotected bootrom to 0x07FFB700(ITCM mirror) size 0x100, then calls the code at 0x07FFB700. The code located here is the code used for disabling access to the bootroms. |
| `0x01FFB800` |  | `0x3800` | `0x100` | This is the first 0x90 bytes of plaintext OTP when OTP hash verification is successful. The remaining 0x70 bytes are cleared. |
| `0x01FFB880` |  | `0x3890` | `0x70` | This is all zeros; boot ROM does not reveal the console-specific keys or the OTP hash in ITCM. |
| `0x01FFB900` |  | `0x3900` | `0x200` | This is the 0x200-bytes from NAND sector0. |
| `0x01FFBB00` |  | `0x3B00` | `0x200` | This is the 0x200-bytes from the plaintext FIRM header for the FIRM which was loaded by Boot9. This is the only location Boot9 uses for storing the loaded FIRM headers internally, it's not stored anywhere else. |
| `0x01FFBD00` |  | `0x3D00` | `0x100` | This is the RSA-2048 modulus for RSA-engine slot0 set by bootrom. |
| `0x01FFBE00` |  | `0x3E00` | `0x100` | This is the RSA-2048 modulus for RSA-engine slot1 set by bootrom. |
| `0x01FFBF00` |  | `0x3F00` | `0x100` | This is the RSA-2048 modulus for RSA-engine slot2. |
| `0x01FFC000` |  | `0x4000` | `0x100` | This is the RSA-2048 modulus for RSA-engine slot3. |
| `0x01FFC100` |  | `0x4100` | `0x800` | These are RSA-2048 keys: 4 slots, each slot is 0x200-bytes. Slot+0 is the modulus, slot+0x100 is the private exponent. This can be confirmed by RSA-decrypting a message into a signature, then RSA-encrypting the signature back into a message, and comparing the original message with the output from the last operation. FIRM doesn't seem to ever use these. None of these are related to RSA-keyslot0 used for v6.0/v7.0 key generation. These moduli are separate from all other moduli used elsewhere. |
| `0x01FFC900` | `0x07FFC900` | `0x4900` | `0x400` | The unprotected ARM9-bootrom copies data to 0x07FFC900(mirror of 0x01FFC900) size 0x400. This data is copied from AXI WRAM, initialized by ARM11-bootrom(the addr used for the src is determined by REG_UNITINFO). These are RSA moduli: retailsrcptr = 0x1FFFD000, devsrvptr = 0x1FFFD400. * The first 0x100-bytes here is the RSA-2048 modulus for the CFA NCCH header, and for the gamecard NCSD header. * 0x01FFCA00 is the RSA-2048 modulus for the CXI accessdesc signature, written to rsaengine keyslot1 by NATIVE_FIRM. * 0x01FFCB00 size 0x200 is unknown, probably RSA related, these aren't used by FIRM(these are not console-unique). |
| `0x01FFCD00` |  | `0x4D00` | `0x80` | Unknown, not used by FIRM. This isn't console-unique. The first 0x10-bytes are checked by the v6.0/v7.0 NATIVE_FIRM keyinit function, when non-zero it clears this block and continues to do the key generation. Otherwise when this block was already all-zero, it immediately returns. This memclear was probably an attempt at destroying the RSA slot0 modulus, that missed (exactly 0x1000-bytes away). Even though they "failed" here, one would still need to derive the private exponent, which would require obtaining a ciphertext and plaintext. |
| `0x01FFCD80` |  | `0x4D80` | `0x64` | 0x01FFCD84 size 0x10-bytes is the NAND CID(the 0x64-byte region at 0x01FFCD80 is initialized by Process9 + ARM9-bootrom). The u32 at 0x01FFCDC4 is the total number of NAND sectors, read from a MMC command. |
| `0x01FFCDE4` |  | `0x4DE4` | `0x21C` | Uninitialized memory. |
| `0x01FFD000` | `0x07FFD000` | `0x5000` | `0x2470` | The unprotected ARM9-bootrom copies 0x1FFFA000(AXIWRAM mem initialized by ARM11-bootrom) size 0x2470 to 0x07FFD000(mirror of 0x01FFD000). This block contains DSi keys. * 0x01FFD000 is the RSA-1024 modulus for the retail System Menu * 0x01FFD080 is the RSA-1024 modulus for DSi Wifi firmware and DSi Sound * 0x01FFD100 is the RSA-1024 modulus for base DSi apps (Settings, Shop, etc.) * 0x01FFD180 is the RSA-1024 modulus for DSiWare and RSA-signed cartridge headers * 0x01FFD210 is the keyY for per-console-encrypted ES blocks * 0x01FFD220 is the keyY for fixed-keyX ES blocks * 0x01FFD300 is the DSi common (normal)key * 0x01FFD350 is a normalkey set on keyslot 0x02, and is likely only used during boot * 0x01FFD380 is the keyslot 0x00 keyX and the first half of the retail keyX for modcrypt crypto "Nintendo" * 0x01FFD398 is the keyX used for 'Tad' crypto, usually in keyslot 0x02 "Nintendo DS", .. * 0x01FFD3A8 is set as the middle two words of keyslot 0x03's keyX, before being overwritten "NINTENDO" * 0x01FFD3BC is the keyY for keyslot 0x01, see below * 0x01FFD3C8 is the fixed keyY used for eMMC partition crypto on retail DSi, see below (keyslot 0x03) * 0x01FFD3E0 is the 0x1048-byte Blowfish data for DSi cart crypto * 0x01FFE428 is the 0x1048-byte Blowfish data for DS cart crypto On the 3DS, keyslots 0x01 and 0x03 have the last word set as 0xE1A00005 instead of the next word in ITCM. This is consistent with retail DSis. |
| `0x01FFF470` |  | `0x7470` | `0xB90` | Uninitialized memory. |
| `0x01FFFC00` |  | `0x7C00` | `0x100` | Starting with 9.5.0-X is the FIRM header used during FIRM-launching. |

### Memory map by firmware

* Virtual address mapping FW0B
* Virtual address mapping FW1F
* Virtual address mapping FW25
* Virtual address mapping FW2E
* Virtual address mapping FW37
* Virtual address mapping FW38
* Virtual address mapping FW3F
* FW49(9.6.0-X) and 10.0.0-X ARM11-kernel vmem mapping is identical to FW40(9.5.0-X).

* Virtual address mapping TWLFIRM04

* Virtual address mapping New3DS v8.1
* Virtual address mapping New3DS v9.0
* Virtual address mapping New3DS v9.2
* Virtual address mapping New3DS v11.1

### ARM11 Detailed physical memory map

| Address range | Description |
|---|---|
| `18000000 - 18600000` | VRAM |
| `1FF80000 - 1FFAB000` | Kernel code |
| `1FFAB000 - 1FFF0000` | SlabHeap [temporarily contains boot processes] |
| `1FFF0000 - 1FFF1000` | ? |
| `1FFF1000 - 1FFF2000` | ? |
| `1FFF2000 - 1FFF3000` | ? |
| `1FFF3000 - 1FFF4000` | ? |
| `1FFF4000 - 1FFF5000` | Exception vectors |
| `1FFF5000 - 1FFF5800` | Unused? |
| `1FFF5800 - 1FFF5C00` | 256-entry L2 MMU table for VA FF4xx000 |
| `1FFF5C00 - 1FFF6000` | 256-entry L2 MMU table for VA FF5xx000 |
| `1FFF6000 - 1FFF6400` | 256-entry L2 MMU table for VA FF6xx000 |
| `1FFF6400 - 1FFF6800` | 256-entry L2 MMU table for VA FF7xx000 |
| `1FFF6800 - 1FFF6C00` | 256-entry L2 MMU table for VA FF8xx000 |
| `1FFF6C00 - 1FFF7000` | 256-entry L2 MMU table for VA FF9xx000 |
| `1FFF7000 - 1FFF7400` | 256-entry L2 MMU table for VA FFAxx000 |
| `1FFF7400 - 1FFF7800` | 256-entry L2 MMU table for VA FFBxx000 |
| `1FFF7800 - 1FFF7C00` | MMU table but unused? |
| `1FFF7C00 - 1FFF8000` | 256-entry L2 MMU table for VA FFFxx000 |
| `1FFF8000 - 1FFFC000` | 4096-entry L1 MMU table for VA xxx00000 (CPU 0) |
| `1FFFC000 - 20000000` | 4096-entry L1 MMU table for VA xxx00000 (CPU 1) |
| `20000000 - 28000000` | Main memory |

The entire FCRAM is cleared during NATIVE_FIRM boot. This is done by the ARM11 kernel in order by region as it initializes after loading FIRM launch parameters from FCRAM.

### FCRAM memory-regions layout

FCRAM is partitioned into three regions of memory (APPLICATION, SYSTEM, and BASE). Most applications can only allocate memory from one of these regions (which is encoded in the process kernel flags). There is a fixed set of possible size of each memory region, determined by the APPMEMTYPE value in configuration memory (which in turn is set up according to the firmware launch parameters).

Support for APPMEMTYPEs 6 and 7 (and 8?) was implemented in NS with 8.0.0-18. These configurations are only supported in the New_3DS ARM11-kernel, and are in fact the only ones supported there at all. Applications only get access to the larger memory regions when this is specified in their extended header.

| APPMEMTYPE | APPLICATION starting address (relative to FCRAM) | APPLICATION region size | SYSTEM starting address (relative to FCRAM) | SYSTEM region size | BASE starting address (relative to FCRAM) | BASE region size |
|---|---|---|---|---|---|---|
| 0 (default with regular 3DS kernel, used when the type is not 2-5) | `0x0` | `0x04000000(64MB)` | `0x04000000` | `0x02C00000` | `0x06C00000` | `0x01400000` |
| 2 | `0x0` | `0x06000000(96MB)` | `0x06000000` | `0x00C00000` | `0x06C00000` | `0x01400000` |
| 3 | `0x0` | `0x05000000(80MB)` | `0x05000000` | `0x01C00000` | `0x06C00000` | `0x01400000` |
| 4 | `0x0` | `0x04800000(72MB)` | `0x04800000` | `0x02400000` | `0x06C00000` | `0x01400000` |
| 5 | `0x0` | `0x02000000(32MB)` | `0x02000000` | `0x04C00000` | `0x06C00000` | `0x01400000` |
| 6 and 8 (6 is the default on New3DS. With New_3DS kernel this is the type used when the value is neither 7 nor 8) | `0x0` | `0x07C00000(124MB)` | `0x07C00000` | `0x06400000` | `0x0E000000` | `0x02000000` |
| 7 | `0x0` | `0x0B200000(178MB)` | `0x0B200000` | `0x02E00000` | `0x0E000000` | `0x02000000` |

The SYSTEM mem-region size is calculated with: size = FCRAMTOTALSIZE - (APPLICATION_MEMREGIONSIZE + BASE_MEMREGIONSIZE).

All memory allocated by the kernel itself for kernel use is located under BASE. Most system-modules run under the BASE memregion too.

Free/used memory on 4.5.0-10 with Home Menu / Internet Browser, with the default APPMEMTYPE on retail:

| Region | Base address relative to FCRAM+0 | Region size | Used memory once Home Menu finishes loading for system boot, on 4.5.0-10 | Used memory with Internet Browser running instead of Home Menu, on 4.5.0-10 | Free memory once Home Menu finishes loading for system boot, on 4.5.0-10 | Free memory with Internet Browser running instead of Home Menu, on 4.5.0-10 |
|---|---|---|---|---|---|---|
| APPLICATION | `0x0` | `0x04000000` | `0x0` | `0x04000000` |  |  |
| SYSTEM | `0x04000000` | `0x02C00000` | `0x01488000` | `0x02A50000` | `0x01778000` | `0x001B0000` |
| BASE | `0x06C00000` | `0x01400000` | `0x01202000` | `0x01236000` | `0x001FE000` | `0x001CA000` |

### ARM11 Detailed virtual memory map

(valid only for FW0B, see Memory map by firmware for subsequent versions)

| Virtual address range | Mapping |
|---|---|
| `E8000000 - E8600000` | mapped VRAM (18000000 - 18600000) |
| `EFF00000 - F0000000` | mapped Internal memory (1FF00000 - 20000000) |
| `F0000000 - F8000000` | mapped Main memory |
| `FF401000 - FF402000` | mapped ? (27FC7000 - 27FC8000) |
| `FF403000 - FF404000` | mapped ? (27FC2000 - 27FC3000) |
| `FF405000 - FF406000` | mapped ? (27FBB000 - 27FBC000) |
| `FF407000 - FF408000` | mapped ? (27FB3000 - 27FB4000) |
| `FF409000 - FF40A000` | mapped ? (27F8E000 - 27F8F000) |
| `FFF00000 - FFF45000` | mapped SlabHeap |
| `FFF60000 - FFF8B000` | mapped Kernel code |
| `FFFCC000 - FFFCD000` | mapped IO I2C second bus (10144000 - 10145000) |
| `FFFCE000 - FFFCF000` | mapped IO PDC(LCD) (10400000 - 10401000) |
| `FFFD0000 - FFFD1000` | mapped IO PDN (10141000 - 10142000) |
| `FFFD2000 - FFFD3000` | mapped IO PXI (10163000 - 10164000) |
| `FFFD4000 - FFFD5000` | mapped IO PAD (10146000 - 10147000) |
| `FFFD6000 - FFFD7000` | mapped IO LCD (10202000 - 10203000) |
| `FFFD8000 - FFFD9000` | mapped IO DSP (10140000 - 10141000) |
| `FFFDA000 - FFFDB000` | mapped IO XDMA (10200000 - 10201000) |
| `FFFDC000 - FFFE0000` | mapped ? (1FFF8000 - 1FFFC000) |
| `FFFE1000 - FFFE2000` | mapped ? (1FFF0000 - 1FFF1000) |
| `FFFE3000 - FFFE4000` | mapped ? (1FFF2000 - 1FFF3000) |
| `FFFE5000 - FFFE9000` | mapped L1 MMU table for VA xxx00000 |
| `FFFEA000 - FFFEB000` | mapped ? (1FFF1000 - 1FFF2000) |
| `FFFEC000 - FFFED000` | mapped ? (1FFF3000 - 1FFF4000) |
| `FFFEE000 - FFFF0000` | mapped IO IRQ (17E00000 - 17E02000) |
| `FFFF0000 - FFFF1000` | mapped Exception vectors |
| `FFFF2000 - FFFF6000` | mapped L1 MMU table for VA xxx00000 |
| `FFFF7000 - FFFF8000` | mapped ? (1FFF1000 - 1FFF2000) |
| `FFFF9000 - FFFFA000` | mapped ? (1FFF3000 - 1FFF4000) |
| `FFFFB000 - FFFFE000` | mapped L2 MMU tables (1FFF5000 - 1FFF8000) |

#### 0xFF4XX000

Each thread is allocated a 0x1000-byte page in this region for the thread context: the first page at 0xFF401000 is for the first created thread, 0xFF403000 for the second thread. This region is used to store the SVC-mode stack for the thread, and thread context data used for context switching. When the IRQ handler, prefetch/data abort handlers, and undefined instruction handler are entered where the SPSR-mode=user, these handlers then store LR+SPSR for the current mode on the SVC-mode stack, then these handlers switch to SVC-mode.

This page does not contain a dedicated block for storing R0-PC(etc). For user-mode, the user-mode regs are instead saved on the SVC-mode stack when IRQs such as timers for context switching are triggered.

For NATIVE_FIRM the memory pages for this region are located in FCRAM, however for TWL_FIRM these are located in AXI WRAM. For TWL_FIRM v6704 the first thread's page for this region is located at physical address 0x1FF93000, the next one at 0x1FF92000, etc.

### IO Process virtual addressing equivalence

It seems an IO register's process virtual address can be calculated by adding 0xEB00000 to its physical address. However for kernel mappings there is no fixed address equivalence.

### ARM11 User-land memory regions

### NATIVE_FIRM/SAFE_MODE_FIRM Userland Memory

| Virtual Address Base | Physical Address Base | Region Max Size | Address-range available for svcMapMemoryBlock | Description |
|---|---|---|---|---|
| `0x00100000` / `0x14000000` |  | `0x03F00000` | No | The ExeFS:/.code is loaded here, executables must be loaded to the 0x00100000 region when the exheader "special memory" flag is clear. The 0x03F00000-byte size restriction only applies when this flag is clear. Executables are usually loaded to 0x14000000 when the exheader "special memory" flag is set, however this address can be arbitrary. |
| `0x04000000` | ? | ? | No | Used for mapping buffers during IPC, see IPC Command Structure. |
| `0x08000000` | Main stack physaddr - <heap size for the allocated vaddr 0x08000000 memory> | `0x08000000` | Yes | Heap mapped by ControlMemory |
| `0x10000000-StackSize` | .bss physical address - total stack pages | StackSize from process exheader |  | Stack for the main-thread, initialized by the ARM11 kernel. The StackSize from the exheader is usually 0x4000, therefore the stack-bottom is usually 0x0FFFC000. The stack for the other threads is normally located in the process .data section however this can be arbitrary. |
| `0x10000000` | `0x04000000` |  | Yes | Shared memory |
| `0x14000000` | FCRAM+0 | `0x08000000` | No | Can be mapped by ControlMemory, this is used for processes' LINEAR/GSP heap. |
| `0x1E800000` | `0x1F000000` | `0x00400000` | No | New_3DS additional memory, access to this is specified by the exheader. Added with 8.0.0-18, see above section regarding this memory. |
| `0x1EC00000` | `0x10100000` | `0x00400000` | No | IO registers, the mapped IO pages which each process can access is specified in the exheader. (Applications normally don't have access to registers in this range) |
| `0x1F000000` | `0x18000000` | `0x00600000` | No | VRAM, access to this is specified by the exheader. |
| `0x1FF00000` | `0x1FF00000` | `0x00080000` | No | DSP memory, access to this is specified by the exheader. |
| `0x1FF80000` | FCRAM memory page allocated by the ARM11 kernel. | `0x1000` | No | Configuration Memory, all processes have read-only access to this. |
| `0x1FF81000` | FCRAM memory page allocated by the ARM11 kernel. | `0x1000` | No | Shared page, all processes have read-access to this. Write access to this is specified by the exheader "Shared page writing" kernel flag. |
| `0x1FF82000` | Dynamically taken from the BASE region of FCRAM | Number of threads * 0x1000 / 8 | No | Thread Local Storage |
| `0x30000000` | FCRAM+0 | `0x08000000(Old3DS)` / `0x10000000(New_3DS)` | No | This LINEAR memory mapping was added with 8.0.0-18, see here. This replaces the original 0x14000000 mapping, for system(memory-region=BASE)/newer titles. The Old3DS kernel uses size 0x08000000 for LINEAR-memory address range checks, while the New3DS kernel uses size 0x10000000 for those range checks. Old3DS/New3DS system-module code doing vaddr->phys-addr conversion uses size 0x10000000. |
| `0x20000000` / `0x40000000` |  |  |  | This is the end-address of userland memory, memory under this address is process-unique. Memory starting at this address is only accessible in privileged-mode. This address was changed from 0x20000000 to 0x40000000 with 8.0.0-18. |

All executable pages are read-only, and data pages have the execute-never permission set. Normally .text from the loaded ExeFS:/.code is the only mapped executable memory. Executable CROs can be loaded into memory, once loaded the CRO .text section memory page permissions are changed via ControlProcessMemory from RW- to R-X. The address and size of each ExeFS:/.code section is stored in the exheader, the permissions for each section is: .text R-X, .rodata R--, .data RW-, and .bss RW-. The loaded .code is mapped to the addresses specified in the exheader by the ARM11 kernel. The stack permissions is initialized by the ARM11 kernel: RW-. The heap permissions is normally RW-.

All userland memory is mapped with RW permissions for privileged-mode. However, normally the ARM11 kernel only uses userland read/write instructions(or checks that the memory can be written from userland first) for accessing memory specified by SVCs.

Processes can't directly access memory for other processes. When service commands are used, the kernel maps memory in the destination process for input/output buffers, where the addresses in the command received by the process is replaced by this mapped memory. When this is an input buffer, the buffer data is copied to the mapped memory. When this is an output buffer, the data stored in the mapped memory is copied to the destination buffer specified in the command.

The physical address which memory for the application memory-type is mapped to begins at FCRAM+0, the total memory allocated for this memory-type is stored in Configuration_Memory. Applications' .text + .rodata + .data under the application memory-type is mapped at FCRAM + APPMEMALLOC - (aligned page-size for .text + .rodata + .data). The application .bss is mapped at CODEADDR - .bss size aligned down to the page size.

### TWL_FIRM Userland Memory

| Virtual Address Base | Physical Address Base | Size | Description |
|---|---|---|---|
| `0x00100000` | 0x1FFAB000 (with newer TWL_FIRM such as v6704 this is located at 0x1FFAC000) | `0x00055000` | Code + .(ro)data copied from the process 0x00300000 region is located here(.bss is located here as well). |
| `0x00155000` | `0x18555000` | `0x000AB000` |  |
| `0x00200000` | `0x18500000` | `0x00100000` |  |
| `0x00300000` | `0x24000000` | `0x04000000` | The beginning of the ARM11 process .text is located here. |
| `0x08000000` | `0x20000000` | `0x07E00000` |  |
| `0x1EC00000` | `0x10100000` | `0x00400000` | IO |
| `0x1F000000` | `0x18000000` | `0x00600000` | VRAM |
| `0x1FF00000` | `0x1FF00000` | `0x00080000` | This is mapped to the DSP memory. |

The above regions are mapped by the ARM11 kernel. Later when the ARM11 process uses svcKernelSetState with type4, the kernel unmaps(?) the following regions: 0x00300000..0x04300000, 0x08000000..0x0FE00000, and 0x10000000..0xF8000000.

#### Detailed TWL_FIRM ARM11 Memory

| Process Virtual Address | Physical Address | Size | Description |
|---|---|---|---|
| `0x08000000` | `0x20000000` | `0x01000000*4` | DS(i) 0x02000000 RAM. Vaddr = (DSRAMOffset*4) + 0x08000000, where DSRAMOffset is DSRAMAddr-0x02000000. |
| `0x0FC00000` | `0x27C00000` |  | Loaded SRL binary, initially the dev DSi launcher SRL is located here(copied here by the ARM11 process). |
| `0x0FD00000` | `0x27D00000` |  | The data located here is copied to here by the ARM11 process. The data located here is a TWL NAND bootloader image, using the same format+encryption/verification methods as the DSi NAND bootloader(stage2). The keyX for this bootloader keyslot is initially set to the retail DSi key-data, however when TWL_FIRM is launched this keyX key-data is replaced with a separate keyX. TWL_FIRM can use either the retail DSi bootloader RSA-1024 modulus, or a seperate modulus: normally only the latter is used(the former is only used when loading the image from FS instead of FCRAM). When using the image from FCRAM(default code-path), TWL_FIRM will not calculate+check the hashes for the bootloader code binaries(this is done when loading from FS however). |
| `0x0FDF7000` | `0x27DF7000` | `0x1000` | SRL header |

### System memory details

| Address | Description |
|---|---|
| `0xFFFF9000` | Pointer to the current KThread instance |
| `0xFFFF9004` | Pointer to the current KProcess instance |
| `0xFFFF9008` | Pointer to the current KScheduler instance |
| `0xFFFF900C` | Pointer to the current KSchedulableInterruptEventLinkedList instance |
| `0xFFFF9010` | Pointer to the last KThread to encounter an exception |
| `0x8000040` | Pointer to the current KThread instance on the ARM9 |
| `0x8000044` | Pointer to the current KProcess instance on the ARM9 |
| `0x8000048` | Pointer to the current KScheduler instance on the ARM9 |

### VRAM Map While Running System Applets

* `0x1E6000-0x22C500` -- top screen 3D left framebuffer 0(240x400x3) (The "3D right first-framebuf" addr stored in the LCD register is set to this, when the 3D is set to "off")
* `0x22C800-0x272D00` -- top screen 3D right framebuffer 0(240x400x3)
* `0x273000-0x2B9500` -- top screen 3D left framebuffer 1(240x400x3)
* `0x2B9800-0x2FFD00` -- top screen 3D right framebuffer 1(240x400x3)
* `0x48F000-0x4C7400` -- bottom screen framebuffer 0(240x320x3)
* `0x4C7800-0x4FF800` -- bottom screen framebuffer 1(240x320x3)

These LCD framebuffer addresses are not changed by the system when launching regular applications, the application itself handles that if needed. These VRAM framebuffers are cleared when launching regular applications.

## ARM7 Registers

The 3DS utilizes an onboard ARM7 core to handle TWL_FIRM and AGB_FIRM's ARM7 requirements. This is due to the fact that much of the hardware used by both ARM7 and ARM9 is (evidently) not physically hooked up to ARM11. Thus, ARM11 cannot simply emulate ARM7.

ARM7 has the GBA BIOS implemented in hardware. The BIOS is completely identical to the original GBA BIOS. The system is booted silently by calling SWI 0x1 (a.k.a. RegisterRamReset), followed by jumping to the code that does SWI 0x0 (a.k.a. SoftReset) to finish booting. The boot splash is still in BIOS, however, and can be seen by calling or replacing one of the previous interrupts with SWI 0x26 (a.k.a. HardReset).

### Registers

ARM9 interfaces with the ARM7 through the following registers:

| Type | Address | Name | Size (bytes) |
|---|---|---|---|
| u8 | `0x10018000` | ARM7_CNT | `1` |
| Code | `0x10018080` | ARM7_CODE | `32` |
| u16 | `0x10018100` | ARM7_SAVE_MODE | `2` |
| u16 | `0x10018104` | ARM7_SAVE_MEMORY_CNT | `2` |
| u16 | `0x10018108` | ARM7_RTC_CNT | `2` |
| u32 | `0x10018110` | ARM7_RTC_VAL_DATE | `4` |
| u32 | `0x10018114` | ARM7_RTC_VAL_TIME | `4` |
| u32 | `0x10018118` | ARM7_RTC_VAL_SETTINGS | `4` |
| u32 | `0x1001811C` | ARM7_RTC_VAL_ADJUST | `4` |
| u32 | `0x10018120` | ARM7_SAVE_FLASH_CHIP_ERASE_CYCLES | `4` |
| u32 | `0x10018124` | ARM7_SAVE_FLASH_SECTOR_ERASE_CYCLES | `4` |
| u32 | `0x10018128` | ARM7_SAVE_FLASH_PROGRAM_CYCLES | `4` |
| u32 | `0x1001812C` | ARM7_SAVE_EEPROM_WRITE_CYCLES | `4` |

#### ARM7_CNT

This seems to control the mode of the ARM7. 1 = TWL, 2 = GBA.

#### ARM7_CODE

This region is an arm7 bootrom overlay, over the vector table at address 0. Once the ARM7 is taken out of reset by TwlProcess9, the reset vector will be jumped to, beginning execution. TwlProcess9 uses this to put ARM7 in a loop (TWL), and to set the POSTFLG and branch to more copied code (GBA). Execution is started by writing 0x8001 to LGY_MODE after setting the mode via ARM7_CNT. Later, this overlay is disabled by the ARM7 via the "biosprot" register (0x04000308).

Reading uninitialized data in this 32-byte region leads to both screens displaying solid green (exception), and the CPU locking up.

#### ARM7_SAVE_MODE

This tells the save storage emulation hardware which device type to emulate (64k EEPROM, a 512k Flash chip model, and SRAM are all that have been used officially; several other 512k Flash chip models, two 1 Mbit Flash chip models and 4k EEPROM are also supported). This comes directly from the ROM footer.

#### ARM7_SAVE_MEMORY_CNT

This register controls whether the GBA save memory region located at 0x08080000 is accessible to ARM9 or to the ARM7 (via the emulated save chip). When it's set to 0x0 ARM7 has access, while ARM9 has access when it's set to 0x1.

#### ARM7_RTC_CNT

This register controls the emulated RTC hardware and access to some of its registers.
To set or read the data from ARM7_RTC_VAL_SETTINGS or ARM7_RTC_VAL_ADJUST, first ARM7_RTC_CNT's bit 15 is waited on. Next ARM7_RTC_CNT is set to zero.

For a write: the two registers are written, a 1 is written to ARM7_RTC_CNT, and it is waited on the same as before. Afterwards if bit 14 is not set in ARM7_RTC_CNT, the value was set successfully. This also starts the emulated RTC.

For a read: a 2 is written to ARM7_RTC_CNT, it's waited on again. Afterwards, if bit 14 is not set, the aforementioned registers can be read. Presumably the hardware can be re-enabled by writing a zero to ARM7_RTC_CNT at this point, but AGB_FIRM does not.

#### ARM7_RTC_VAL_DATE / ARM7_RTC_VAL_TIME

These registers are set to the current LgyP9 date+time before the other RTC-related registers are used.
They contain the following structure, set up on the stack then both u32 registers are written one after the other:

```c
s8 year_since_2000_bcd;
s8 month_bcd;
s8 day_bcd;
s8 day_of_week;
s8 hour_bcd;
s8 minute_bcd;
s8 second_bcd;
```

#### ARM7_RTC_VAL_SETTINGS

This register appears to contain the emulated RTC chip's configuration (accessible via the "control" register on real hardware), containing settings like 12/24-hour mode. Access is controlled by ARM7_RTC_CNT (see above).

#### ARM7_RTC_VAL_ADJUST

This register appears to contain the emulated RTC chip's time difference, relative to ARM7_RTC_VAL_DATE / ARM7_RTC_VAL TIME, in seconds. Access is controlled by ARM7_RTC_CNT (see above).

#### ARM7_SAVE_FLASH_CHIP_ERASE_CYCLES

This register seems to configure the emulated Flash chip to take a specified amount of time to complete a chip erase operation (relative to the DS' ARM7/bus speed). Two variations exist in officially released games, one meant for 512k Flash chips and one for 1 Mbit Flash chips. It is copied from from rom footer + 0x10.

#### ARM7_SAVE_FLASH_SECTOR_ERASE_CYCLES

This register seems to configure the emulated Flash chip to take a specified amount of time to complete a sector erase operation (relative to the DS' ARM7/bus speed). Two variations exist in officially released games, one meant for 512k Flash chips and one for 1 Mbit Flash chips. It is copied from from rom footer + 0x14.

#### ARM7_SAVE_FLASH_PROGRAM_CYCLES

This register seems to configure the emulated Flash chip to take a specified amount of time to complete a program operation (relative to the DS' ARM7/bus speed). Two variations exist in officially released games, one meant for 512k Flash chips and one for 1 Mbit Flash chips. It is copied from from rom footer + 0x18.

#### ARM7_SAVE_EEPROM_WRITE_CYCLES

This register seems to configure the emulated EEPROM chip to take a specified amount of time to complete a write operation (relative to the DS' ARM7/bus speed). Two variations exist in officially released games, one meant for 64k EEPROM chips and one for 4k EEPROM chips. It is copied from from rom footer + 0x1C.

### Memory map

The virtual memory mapping for the ARM7 is the same as for the other core. However, it has additional internal memory mapped to it. Interestingly enough, much of this memory seems to lie within ARM9's own internal memory.

* 0x08060000 → 0x03800000, ARM7 WRAM (64KiB)
* 0x080B0000 → 0x03000000, GBA IWRAM (32KiB)
* 0x08080000 → EEPROM/SRAM/Flash 512k/Flash 1Mbit (the 2 512k banks are contiguous in memory). Access is controlled by ARM7_SAVE_MEMORY_CNT (see above). 0x080C0000 holds a mirror which is used by LgyP9 on boot to read the SD savedata before the mode switch, the data is then copied.
* 0x01FFC000 → 0x01000000, ARM9 ITCM under TWL (16KiB)

## MemoryBlockHeader

This is the header stored at the beginning of unused blocks of FCRAM memory. The kernel maintains these structures to keep a list of free blocks and their sizes.

By overwriting the pointers in instances of this struct (e.g. using an attack like gspwn) and then (de)allocating memory, one can achieve a controlled ARM11 kernel-mode write on system versions up to 9.2 (memchunkhax).

Size : `0xC` bytes

| Offset | Type | Description |
|---|---|---|
| `0x0` | u32 | Size in pages |
| `0x4` | MemoryBlockHeader* | Next |
| `0x8` | MemoryBlockHeader* | Prev |

## Memory regions

This page is a redirect: Memory_layout#FCRAM_memory-regions_layout (see the "FCRAM memory-regions layout" section under "Memory layout" above).

## Memory Allocation

This page is a redirect: Memory Management.

## Memory map

This page is a redirect: Memory layout (see the "Memory layout" section above).

---

VA→PA memory mappings set up by NATIVE_FIRM, transcribed from the 3dbrew "Virtual address mapping FWxx" pages. `VA` denotes a range shared by both cores unless the row is prefixed `VA0`/`VA1` (core 0 / core 1 VA only). Permission flags are as listed in the source: `SYS`/`USR` access (R/W/-), `X`/`XN` (executable / execute-never), `TYP` (memory type), `SHARED`/`PRIVAT` (shared or per-core page table), and cache attributes.

## Virtual address mapping FW1F

This page describes the virtual address mapping set up by NATIVE_FIRM 1F. See that article for further version information.

VA0 : core 0 VA; VA1 : core 1 VA

| VA range | PA range | Permissions / attributes |
|---|---|---|
| `E8000000..E8600000` | `18000000..18600000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `EFF00000..F0000000` | `1FF00000..20000000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `F0000000..F8000000` | `20000000..28000000` | `SYS:RW USR:-- XN TYP:NORMAL PRIVAT OUTER NOCACHE, INNER CACHED WB WA` |
| `FF401000..FF402000` | `27FC9000..27FCA000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF403000..FF404000` | `27FC4000..27FC5000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF405000..FF406000` | `27FBD000..27FBE000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF407000..FF408000` | `27FB5000..27FB6000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF409000..FF40A000` | `27F98000..27F99000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF40B000..FF40C000` | `27EB4000..27EB5000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF40D000..FF40E000` | `27EB3000..27EB4000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF40F000..FF410000` | `27EB2000..27EB3000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF411000..FF412000` | `27EB1000..27EB2000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF413000..FF414000` | `27EAC000..27EAD000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF415000..FF416000` | `27EAB000..27EAC000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF417000..FF418000` | `27EAA000..27EAB000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF419000..FF41A000` | `27EA9000..27EAA000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF41B000..FF41C000` | `27EA8000..27EA9000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF41D000..FF41E000` | `27E94000..27E95000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF41F000..FF420000` | `27E76000..27E77000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF421000..FF422000` | `27E6E000..27E6F000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF423000..FF424000` | `27E61000..27E62000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF425000..FF426000` | `27E4C000..27E4D000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF427000..FF428000` | `27E49000..27E4A000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF429000..FF42A000` | `27E48000..27E49000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF42B000..FF42C000` | `27E42000..27E43000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF42D000..FF42E000` | `27E40000..27E41000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF42F000..FF430000` | `27E3F000..27E40000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF431000..FF432000` | `27E37000..27E38000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF433000..FF434000` | `27E24000..27E25000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF435000..FF436000` | `27E22000..27E23000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF437000..FF438000` | `27E20000..27E21000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF439000..FF43A000` | `27E1F000..27E20000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF43B000..FF43C000` | `27E1E000..27E1F000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF43D000..FF43E000` | `27E1D000..27E1E000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF43F000..FF440000` | `27E1C000..27E1D000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF441000..FF442000` | `27E1B000..27E1C000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF443000..FF444000` | `27E18000..27E19000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF445000..FF446000` | `27E17000..27E18000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF447000..FF448000` | `27E16000..27E17000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF449000..FF44A000` | `27E15000..27E16000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF44B000..FF44C000` | `27E06000..27E07000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF44D000..FF44E000` | `27DF1000..27DF2000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF44F000..FF450000` | `27DEE000..27DEF000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF451000..FF452000` | `27DED000..27DEE000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF453000..FF454000` | `27DEC000..27DED000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF455000..FF456000` | `27DEB000..27DEC000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF457000..FF458000` | `27DDB000..27DDC000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF459000..FF45A000` | `27DD9000..27DDA000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF45B000..FF45C000` | `27DD8000..27DD9000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF45D000..FF45E000` | `27DD7000..27DD8000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF45F000..FF460000` | `27DD6000..27DD7000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF461000..FF462000` | `27DBD000..27DBE000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF463000..FF464000` | `27D9E000..27D9F000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF465000..FF466000` | `2779B000..2779C000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF467000..FF468000` | `2779A000..2779B000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF469000..FF46A000` | `27799000..2779A000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF46B000..FF46C000` | `27798000..27799000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF46D000..FF46E000` | `27797000..27798000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF46F000..FF470000` | `27796000..27797000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF471000..FF472000` | `27795000..27796000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF473000..FF474000` | `27794000..27795000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF475000..FF476000` | `27793000..27794000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF477000..FF478000` | `27792000..27793000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF479000..FF47A000` | `27791000..27792000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF47B000..FF47C000` | `27790000..27791000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF47D000..FF47E000` | `2778F000..27790000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF47F000..FF480000` | `2778E000..2778F000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF481000..FF482000` | `27782000..27783000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF483000..FF484000` | `27770000..27771000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF485000..FF486000` | `2776F000..27770000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF487000..FF488000` | `27754000..27755000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF489000..FF48A000` | `2774A000..2774B000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF48B000..FF48C000` | `27749000..2774A000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF48D000..FF48E000` | `27748000..27749000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF48F000..FF490000` | `27746000..27747000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF491000..FF492000` | `27745000..27746000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF493000..FF494000` | `2773A000..2773B000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF495000..FF496000` | `27737000..27738000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF497000..FF498000` | `27736000..27737000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF499000..FF49A000` | `27728000..27729000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF49B000..FF49C000` | `27725000..27726000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF49D000..FF49E000` | `27724000..27725000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF49F000..FF4A0000` | `276C1000..276C2000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4A1000..FF4A2000` | `276AA000..276AB000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4A3000..FF4A4000` | `27687000..27688000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4A5000..FF4A6000` | `27685000..27686000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4A7000..FF4A8000` | `27684000..27685000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4A9000..FF4AA000` | `27683000..27684000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4AB000..FF4AC000` | `27682000..27683000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4AD000..FF4AE000` | `27681000..27682000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4AF000..FF4B0000` | `27680000..27681000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4B1000..FF4B2000` | `27641000..27642000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4B3000..FF4B4000` | `275FE000..275FF000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4B5000..FF4B6000` | `275FD000..275FE000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4B7000..FF4B8000` | `275FC000..275FD000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4B9000..FF4BA000` | `275FB000..275FC000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4BB000..FF4BC000` | `27579000..2757A000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4BD000..FF4BE000` | `27576000..27577000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4BF000..FF4C0000` | `274A2000..274A3000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4C1000..FF4C2000` | `274A1000..274A2000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4C3000..FF4C4000` | `274A0000..274A1000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4C5000..FF4C6000` | `2749F000..274A0000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4C7000..FF4C8000` | `2749E000..2749F000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4C9000..FF4CA000` | `2749D000..2749E000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4CB000..FF4CC000` | `2749C000..2749D000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4CD000..FF4CE000` | `2749B000..2749C000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4CF000..FF4D0000` | `2749A000..2749B000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4D1000..FF4D2000` | `27499000..2749A000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4D3000..FF4D4000` | `27498000..27499000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4D5000..FF4D6000` | `27497000..27498000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4D7000..FF4D8000` | `27496000..27497000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4D9000..FF4DA000` | `27495000..27496000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4DB000..FF4DC000` | `27494000..27495000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4DD000..FF4DE000` | `27492000..27493000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4DF000..FF4E0000` | `27491000..27492000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4E1000..FF4E2000` | `2748F000..27490000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4E3000..FF4E4000` | `2734F000..27350000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4E5000..FF4E6000` | `2734D000..2734E000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4E7000..FF4E8000` | `2734C000..2734D000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4E9000..FF4EA000` | `2730C000..2730D000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4EB000..FF4EC000` | `27306000..27307000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4ED000..FF4EE000` | `272F3000..272F4000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4EF000..FF4F0000` | `272F2000..272F3000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4F1000..FF4F2000` | `27208000..27209000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4F3000..FF4F4000` | `271E0000..271E1000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4F5000..FF4F6000` | `26FBE000..26FBF000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4F7000..FF4F8000` | `271BB000..271BC000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4F9000..FF4FA000` | `26FBB000..26FBC000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4FB000..FF4FC000` | `26FB0000..26FB1000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4FD000..FF4FE000` | `26FAF000..26FB0000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF4FF000..FF500000` | `26FAE000..26FAF000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF501000..FF502000` | `26FAD000..26FAE000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF503000..FF504000` | `26FAC000..26FAD000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF505000..FF506000` | `26FAB000..26FAC000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF507000..FF508000` | `26FAA000..26FAB000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF509000..FF50A000` | `26F99000..26F9A000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF50B000..FF50C000` | `26F77000..26F78000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF50D000..FF50E000` | `26F76000..26F77000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF50F000..FF510000` | `26F2C000..26F2D000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF511000..FF512000` | `26F2B000..26F2C000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF513000..FF514000` | `26F2A000..26F2B000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF515000..FF516000` | `26F26000..26F27000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF517000..FF518000` | `26F25000..26F26000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF519000..FF51A000` | `26F29000..26F2A000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF51B000..FF51C000` | `26F28000..26F29000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF51D000..FF51E000` | `26F27000..26F28000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF51F000..FF520000` | `26F24000..26F25000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF521000..FF522000` | `26F23000..26F24000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF523000..FF524000` | `26F22000..26F23000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF525000..FF526000` | `26F21000..26F22000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF527000..FF528000` | `26F20000..26F21000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF529000..FF52A000` | `26F1F000..26F20000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF52B000..FF52C000` | `26F1E000..26F1F000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF52D000..FF52E000` | `26EFE000..26EFF000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF52F000..FF530000` | `26EF6000..26EF7000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF531000..FF532000` | `26EF5000..26EF6000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF533000..FF534000` | `26EF4000..26EF5000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF537000..FF538000` | `26EF2000..26EF3000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF539000..FF53A000` | `26EF0000..26EF1000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF53B000..FF53C000` | `26EEF000..26EF0000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF541000..FF542000` | `26EEB000..26EEC000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF543000..FF544000` | `26EEA000..26EEB000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF545000..FF546000` | `26EE9000..26EEA000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF547000..FF548000` | `26EE8000..26EE9000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF549000..FF54A000` | `26EE6000..26EE7000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF54B000..FF54C000` | `26EE7000..26EE8000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF54D000..FF54E000` | `26EE5000..26EE6000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF54F000..FF550000` | `26EE4000..26EE5000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF551000..FF552000` | `26EE1000..26EE2000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF553000..FF554000` | `26EE0000..26EE1000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FFF00000..FFF40000` | `1FFA0000..1FFE0000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FFF60000..FFF80000` | `1FF80000..1FFA0000` | `SYS:RO USR:-- X  TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FFF80000..FFF8A000` | `1FFE0000..1FFEA000` | `SYS:RO USR:-- X  TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FFF8A000..FFF8B000` | `1FFEA000..1FFEB000` | `SYS:RO USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FFF8B000..FFF90000` | `1FFEB000..1FFF0000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FFFCC000..FFFCD000` | `10144000..10145000` | `SYS:RW USR:-- XN TYP:DEVICE SHARED` |
| `FFFCE000..FFFCF000` | `10400000..10401000` | `SYS:RW USR:-- XN TYP:DEVICE SHARED` |
| `FFFD0000..FFFD1000` | `10141000..10142000` | `SYS:RW USR:-- XN TYP:DEVICE SHARED` |
| `FFFD2000..FFFD3000` | `10163000..10164000` | `SYS:RW USR:-- XN TYP:DEVICE SHARED` |
| `FFFD4000..FFFD5000` | `10146000..10147000` | `SYS:RW USR:-- XN TYP:DEVICE SHARED` |
| `FFFD6000..FFFD7000` | `10202000..10203000` | `SYS:RW USR:-- XN TYP:DEVICE SHARED` |
| `FFFD8000..FFFD9000` | `10140000..10141000` | `SYS:RW USR:-- XN TYP:DEVICE SHARED` |
| `FFFDA000..FFFDB000` | `10200000..10201000` | `SYS:RW USR:-- XN TYP:DEVICE SHARED` |
| `FFFDC000..FFFE0000` | `1FFF8000..1FFFC000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FFFE1000..FFFE2000` | `1FFF0000..1FFF1000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FFFE3000..FFFE4000` | `1FFF2000..1FFF3000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FFFE5000..FFFE9000` | `1FFFC000..20000000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FFFEA000..FFFEB000` | `1FFF1000..1FFF2000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FFFEC000..FFFED000` | `1FFF3000..1FFF4000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FFFEE000..FFFF0000` | `17E00000..17E02000` | `SYS:RW USR:-- XN TYP:DEVICE SHARED` |
| `FFFF0000..FFFF1000` | `1FFF4000..1FFF5000` | `SYS:RO USR:-- X  TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FFFF2000..FFFF6000` | `1FFF8000..1FFFC000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `VA0 FFFF7000..FFFF8000` | `1FFF0000..1FFF1000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `VA1 FFFF7000..FFFF8000` | `1FFF1000..1FFF2000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `VA0 FFFF9000..FFFFA000` | `1FFF2000..1FFF3000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `VA1 FFFF9000..FFFFA000` | `1FFF3000..1FFF4000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FFFFB000..FFFFE000` | `1FFF5000..1FFF8000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |

## Virtual address mapping FW0B

This page describes the virtual address mapping set up by NATIVE_FIRM 0B. See that article for further version information.

| VA range | PA range | Permissions / attributes |
|---|---|---|
| `E8000000..E8600000` | `18000000..18600000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `EFF00000..F0000000` | `1FF00000..20000000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `F0000000..F8000000` | `20000000..28000000` | `SYS:RW USR:-- XN TYP:NORMAL PRIVAT OUTER NOCACHE, INNER CACHED WB WA` |
| `FF401000..FF402000` | `27FC7000..27FC8000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF403000..FF404000` | `27FC2000..27FC3000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF405000..FF406000` | `27FBB000..27FBC000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF407000..FF408000` | `27FB3000..27FB4000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FF409000..FF40A000` | `27F8E000..27F8F000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FFF00000..FFF40000` | `1FFB0000..1FFF0000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FFF40000..FFF45000` | `1FFAB000..1FFB0000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FFF60000..FFF86000` | `1FF80000..1FFA6000` | `SYS:RO USR:-- X  TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FFF86000..FFF87000` | `1FFA6000..1FFA7000` | `SYS:RO USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FFF87000..FFF8B000` | `1FFA7000..1FFAB000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FFFCC000..FFFCD000` | `10144000..10145000` | `SYS:RW USR:-- XN TYP:DEVICE SHARED` |
| `FFFCE000..FFFCF000` | `10400000..10401000` | `SYS:RW USR:-- XN TYP:DEVICE SHARED` |
| `FFFD0000..FFFD1000` | `10141000..10142000` | `SYS:RW USR:-- XN TYP:DEVICE SHARED` |
| `FFFD2000..FFFD3000` | `10163000..10164000` | `SYS:RW USR:-- XN TYP:DEVICE SHARED` |
| `FFFD4000..FFFD5000` | `10146000..10147000` | `SYS:RW USR:-- XN TYP:DEVICE SHARED` |
| `FFFD6000..FFFD7000` | `10202000..10203000` | `SYS:RW USR:-- XN TYP:DEVICE SHARED` |
| `FFFD8000..FFFD9000` | `10140000..10141000` | `SYS:RW USR:-- XN TYP:DEVICE SHARED` |
| `FFFDA000..FFFDB000` | `10200000..10201000` | `SYS:RW USR:-- XN TYP:DEVICE SHARED` |
| `FFFDC000..FFFE0000` | `1FFF8000..1FFFC000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FFFE1000..FFFE2000` | `1FFF0000..1FFF1000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FFFE3000..FFFE4000` | `1FFF2000..1FFF3000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FFFE5000..FFFE9000` | `1FFFC000..20000000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FFFEA000..FFFEB000` | `1FFF1000..1FFF2000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FFFEC000..FFFED000` | `1FFF3000..1FFF4000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FFFEE000..FFFF0000` | `17E00000..17E02000` | `SYS:RW USR:-- XN TYP:DEVICE SHARED` |
| `FFFF0000..FFFF1000` | `1FFF4000..1FFF5000` | `SYS:RO USR:-- X  TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FFFF2000..FFFF6000` | `1FFF8000..1FFFC000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FFFF7000..FFFF8000` | `1FFF0000..1FFF1000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FFFF9000..FFFFA000` | `1FFF2000..1FFF3000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FFFFB000..FFFFE000` | `1FFF5000..1FFF8000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |

## Virtual address mapping FW25

This page describes the virtual address mapping set up by NATIVE_FIRM 25. See that article for further version information.

| VA range | PA range | Permissions / attributes |
|---|---|---|
| `E8000000..E8600000` | `18000000..18600000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `EFF00000..F0000000` | `1FF00000..20000000` | `SYS:RW USR:-- XN TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `F0000000..F8000000` | `20000000..28000000` | `SYS:RW USR:-- XN TYP:NORMAL PRIVAT OUTER NOCACHE, INNER CACHED WB WA` |
| ... | | |
| `FFF50000..FFF70000` | `1FF80000..1FFA0000` | `SYS:RO USR:-- X  TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| `FFF70000..FFF7B000` | `1FFA0000..1FFAB000` | `SYS:RO USR:-- X  TYP:NORMAL SHARED OUTER NOCACHE, INNER CACHED WB WA` |
| ... | | |
| `FFFCC000..FFFCD000` | `10144000..10145000` | `SYS:RW USR:-- XN TYP:DEVICE SHARED` |
| `FFFCE000..FFFCF000` | `10400000..10401000` | `SYS:RW USR:-- XN TYP:DEVICE SHARED` |
| `FFFD0000..FFFD1000` | `10141000..10142000` | `SYS:RW USR:-- XN TYP:DEVICE SHARED` |
| `FFFD2000..FFFD3000` | `10163000..10164000` | `SYS:RW USR:-- XN TYP:DEVICE SHARED` |
| `FFFD4000..FFFD5000` | `10146000..10147000` | `SYS:RW USR:-- XN TYP:DEVICE SHARED` |
| `FFFD6000..FFFD7000` | `10202000..10203000` | `SYS:RW USR:-- XN TYP:DEVICE SHARED` |
| `FFFD8000..FFFD9000` | `10140000..10141000` | `SYS:RW USR:-- XN TYP:DEVICE SHARED` |
| `FFFDA000..FFFDB000` | `10200000..10201000` | `SYS:RW USR:-- XN TYP:DEVICE SHARED` |
| ... | | |
