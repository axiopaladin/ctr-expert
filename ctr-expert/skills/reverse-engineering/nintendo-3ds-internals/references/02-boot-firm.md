# 3DS Boot Process, Bootloader and FIRM

## Bootloader

The bootloader is the binary code stored in the ARM9 and ARM11 boot ROMs and is run when the 3DS is powered on. Its purpose is initializing hardware and loading the system firmware from the internal NAND memory. Besides NATIVE_FIRM, the bootloader can also boot other firmwares (such as TWL_FIRM and AGB_FIRM), but this results either in a Japanese error screen or a system shutdown directly after FIRM Launching.

### Boot ROM
- Upon boot, parts of the ARM9 and ARM11 boot ROMs are protected by writing to `CFG_SYSPROT9` and `CFG_SYSPROT11`, respectively.
- The ARM9 and ARM11 boot ROMs are identical for all 3DS consoles (3DS, 3DS XL, 2DS, New 3DS, New 3DS XL, New 2DS XL).

### NAND FIRM boot
- Boot9 is not hardcoded to only handle 2 FIRM partitions: it parses all 8 NCSD partitions. It attempts every partition listed in the NCSD which is an actual FIRM partition, in the same order listed in the NCSD, until one boots successfully.
- Among not-yet-processed partitions, the FIRM with the highest value at `u32 firmhdr+4` (boot priority) is attempted first. Since that value is normally `0x0`, processing order is normally identical to NCSD partition order.
- Boot9 is hard-coded for using AES keyslot `0x6` for NAND crypto.

### Non-NAND FIRM boot
- Boot9 can boot from non-NAND using a different set of RSA pubks (separate pubks for retail/devunit like NAND).
- The spiflash FIRM image is encrypted with AES-CBC using a normal key stored in `prot_boot9` (separate for retail/devunit). This encryption is only used for the FIRM sections; the FIRM header is used raw. The AES keyslot is only overwritten afterwards when booting from non-NAND fails. AES keyslot `0x3F` is used for this.

```
CTR_word[0] = firmimageoffset;//FIRM section offset from FIRM header
CTR_word[1] = outbufaddr;//FIRM section load addr
CTR_word[2] = readsize;//FIRM section size
CTR_word[3] = readsize;//FIRM section size
```

- When booting from NAND fails, boot9 attempts to boot from Wifi SPI-flash (only triggers when the wifi module hw is properly accessible/connected, normally the case). The base offset for spiflash FIRM is `0x400`. The region (all data prior to offset `0x1F300`) is write-protected by the spiflash (not writable from 3DS-mode / DS-mode).
- If the shell is closed and a special key combination (Start + Select + X) is held, boot9 attempts to boot from an inserted NTR cartridge before booting from NAND. Normally on O3DS/2DS the console will not turn on if the shell is closed (or faked by holding a magnet), but with this key combination held, pressing the power button causes boot to occur anyway.
- For non-NAND booting, NCSD / FIRM-backup is not used.

### SDMMC
- Boot9 has code implemented for using SD(HC) cards, but the input deviceids used are hard-coded for NAND. An SD(HC) card can be used in place of the NAND if the NAND chip is first disconnected and an SD card connected to the bus. Due to the CID being different, partitions need re-encryption and TWL mode will not work (MBR being in the NCSD header). Using sighax, it may be possible to replace the NCSD header.

### Boot9 RSA keyslots
Initialized during `main()` startup by `initialize_rsakeyslots_pubk()`. Each of the ones actually set has different keydata for retail/devunit:
- Slot `0`: Not set.
- Slot `1`: Used for the NAND FIRM signature.
- Slot `2`: Used for the non-NAND-FIRM signature.
- Slot `3`: Used for the NAND-NCSD FIRM signature.

When FIRM loading succeeds, `initialize_x07ffbd00_x07ffc100_rsakeyslotsprivk()` is called right before the final function in `main()`. Besides ITCM writing, this overwrites all 4 RSA keyslots with modulus + private-exponents loaded from boot9 data.

`initialize_x07ffbd00_x07ffc100_rsakeyslotsprivk()`:
- Initializes the 4 `0x100`-byte/`0x200`-byte chunks at `0x07ffb800+0x500` (`0x07ffbd00`) / `0x07ffb800+0x900` (`0x07ffc100`). End address of the first section is `0x07ffc100` (start of the second section); end address of the second section is `0x07ffc900`. First section total size `0x400` bytes, second section total size `0x800` bytes.
- Initialized via the boot9 data image, with ptrs from DTCM. Separate keydata for retail/devunit.
- First ITCM area: `rsa_setkeyslot_privk()` is called for all 4 RSA keyslots. The modulo for each is also copied to `(index*0x100) + 0x07ffb800 + 0x500`. The private exponent is not copied into ITCM.
- Second ITCM area: initialized by copying 4 `0x200`-byte entries in a loop. These are RSA pubks+privks, which Boot9 doesn't use itself at all besides this copy loop.

### Boot9 image data memory layout
`0xffffb088` is the beginning of the boot9 image data section.
- `0xffffb088` size `0x38` bytes: array used during FIRM-section-loading for the memory-range blacklist for FIRM sections.
- `0xffffb0c0` (end-addr of above) size `0x20` bytes: Unknown.
- `0xffffb0e0` (end-addr of above) size `0x2f80` bytes: *all* of the keys stored in the image.
- `0xffffe060` (end addr of key-area) size `0x230` bytes: initial DTCM image @ `0xFFF00000`.
- `0xffffe290` (DTCM_image_end) − {boot9 image end}: all-zero.

Layout of the `0x2f80`-byte key-area at `0xffffb0e0`:
- `0xffffb0e0` size `0x2600` bytes: RSA key-data.
- `0xffffd6e0` (end-addr of above) size `0x40` bytes: keydata used for crypting the entire OTP with keyslot `0x3f`, used by `main()`. First `0x20` bytes for retail, remaining `0x20` bytes starting at `0xffffd700` for devunit. Chunk+0 (retail=`0xffffd6e0`, devunit=`0xffffd700`) is the normalkey; chunk+`0x10` (retail=`0xffffd6f0`, devunit=`0xffffd710`) is the AES-IV.
- `0xffffd760` size `0x100` bytes: first `0x80` bytes retail, remaining `0x80` bytes at `0xffffd7e0` devunit. This `0x80`-byte block is copied to `0x07ffcd00` by a Boot9 function, in two `0x40`-byte chunks.
- `0xffffd860` (end-addr of above) size `0x400` bytes: `bootrom_dataptr` passed to the aes-keyinit function for retail.
- `0xffffdc60` (end-addr of above) size `0x400` bytes: devunit version of the above. This is the very last chunk of data in the boot9 data-section key-area; end addr is `0xffffe060`.

Layout of the `0x2600`-byte RSA key-data at `0xffffb0e0` — first `0x1300` bytes for retail, remaining `0x1300` bytes starting at `0xffffc3e0` for devunit:

| Offset | Retail | Devunit | Description |
|---|---|---|---|
| +0x0 | `0xffffb0e0` | `0xffffc3e0` | RSA modulo for keyslot3, initialized by `initialize_rsakeyslots_pubk()`. |
| +0x100 | `0xffffb1e0` | `0xffffc4e0` | RSA modulo for keyslot1, initialized by `initialize_rsakeyslots_pubk()`. |
| +0x200 | `0xffffb2e0` | `0xffffc5e0` | RSA modulo for keyslot2, initialized by `initialize_rsakeyslots_pubk()`. |
| +0x300 (size `0x200`) | `0xffffb3e0` | `0xffffc6e0` | First `0x100` bytes RSA modulo, next `0x100` bytes RSA privk (private-exponent). For RSA-engine keyslot0 with `initialize_x07ffbd00_x07ffc100_rsakeyslotsprivk()`, which also copies this modulo to the array starting at `0x07ffbd00`. |
| +0x500 (size `0x200`) | `0xffffb5e0` | `0xffffc8e0` | Same as above block except for slot1. |
| +0x700 (size `0x200`) | `0xffffb7e0` | `0xffffcae0` | Same as above block except for slot2. |
| +0x900 (size `0x200`) | `0xffffb9e0` | `0xffffcce0` | Same as above block except for slot3. |
| +0xb00 (size `0x200`) | `0xffffbbe0` | `0xffffcee0` | First `0x100` bytes RSA modulo, next `0x100` bytes RSA privk. Copied to slot0 in the array at `0x07ffc100` by `initialize_x07ffbd00_x07ffc100_rsakeyslotsprivk()`. |
| +0xd00 (size `0x200`) | `0xffffbde0` | `0xffffd0e0` | Same as above block except for slot1. |
| +0xf00 (size `0x200`) | `0xffffbfe0` | `0xffffd2e0` | Same as above block except for slot2. |
| +0x1100 (size `0x200`) | `0xffffc1e0` | `0xffffd4e0` | Same as above block except for slot3. |

### Boot9 DTCM layout
Mostly ptrs / other unknown data, not actual keys. There is an unknown `0x10`-byte block @ +0x124 (a ptr is initialized for this block elsewhere).

### Boot11 image data memory layout
- `0x0001817c`..`0x000181f4` size `0x78` bytes: bootrom error screen font gfx data. Begins at the exact end-address of the crt0 code; the rest of the protected boot11 code begins at this end-address (`0x000181f4`). To extract the font gfx data, the 30 dwords at this address need to be converted to big endian. Correct resolution (when displayed as raw) is 32x30x1. The bootrom font looks very similar.
- `0x00019400`: beginning of the boot11 data area; first 8 bytes unknown.
- `0x00019408`..`0x0001b498` size `0x2090` bytes: blowfish keydata copied to `arm9itcm_twlkeydata+0x3e0` later.
- `0x0001c498`..`0x0001c4f8` size `0x60` bytes: data copied to `arm9itcm_twlkeydata+0x380`.
- `0x0001c4f8`..`0x0001c538` size `0x40` bytes: data copied to `arm9itcm_twlkeydata+0x340`.
- `0x0001c538`..`0x0001c578` size `0x40` bytes: data copied to `arm9itcm_twlkeydata+0x300`.
- `0x0001c578`..`0x0001c5f8` size `0x80` bytes: data copied to `arm9itcm_twlkeydata+0x280`.
- `0x0001c5f8`..`0x0001c678` size `0x80` bytes: data copied to `arm9itcm_twlkeydata+0x0`.
- `0x0001c678`..`0x0001c878` size `0x200` bytes: data copied to `arm9itcm_twlkeydata+0x80`.
- `0x0001c878`..`0x0001d078` size `0x800` bytes: 3DS RSA-2048 moduli eventually copied to `arm9_itcm+0x4900`; on retail the first 4 are copied there by boot9, on devunit the last 4 are copied to ITCM.
- `0x0001d078` size `0x120` bytes: initial data for the `.data` section @ `0x1ffe8000`; the very end of the protected arm11-bootrom.

### BootROM Errors
Error-screen number format:

```
BOOTROM 8046
ERRCODE: ffWWGGNN
p3p2p1p0 p7p6p5p4
sd_softE sd_hardE
```

- `ff`: sleep switch state (`2`==MCU sleep switch closed, `1`==GPIO sleep switch closed (very bad if this happens), `0`==sleep switch open)
- `WW`: NVRAM (WiFi Flash) FIRM load error code
- `GG`: ntrboot FIRM load error code
- `NN`: NAND header (NCSD) load error code
- `p<N>`: NAND FIRM partition load error code (note the order of partitions in the error code)
- `sd_softE`: software error (SD driver status bits)
- `sd_hardE`: hardware error (SD device status bits)

Sample error-screen (firm0+firm1 RSA signatures corrupted):

```
BOOTROM 8046
ERRCODE: 00F800FF
DEDEFFFF FFFFFFFF
00000000 00000000
```

Print sources:
- 1st line: `print_string(..., "BOOTROM %X", 0x8046);` (last param comes from the `.pool`).
- 2nd line: `print_string(..., "ERRCODE:    %08X", *((unsigned int*)(0x1FFFE000+0xC)));`
- 3rd line: `print_string(..., "%08X %08X", *((unsigned int*)(0x1FFFE000+0x10))`, `*((unsigned int*)(0x1fffe000+0x14)));`
- 4th line: `print_string(..., "%08X %08X", *((unsigned int*)(0x1FFFE000+0x18))`, `*((unsigned int*)(0x1fffe000+0x1C)));`

#### 0x1FFFE000 memory
Used by boot9 mainly for sending info to the ARM11 for the error-screen. Data persists in memory by the time ARM9+ARM11 jump to FIRM. The 3 words at `0x1FFFE000` seem to be only accessed by the boot11 function initializing them.
- u32 `0x1FFFE000+0`: ARM11 MPCore "Cycle Counter Register (CCNT)".
- u32 `0x1FFFE000+4`: ARM11 MPCore "Count Register 0 (PMN0)".
- u32 `0x1FFFE000+8`: ARM11 MPCore "Count Register 1 (PMN0)".
- s8[4] `0x1FFFE000+0xC`: 8bit status-codes initialized by boot9 `main()` for the FIRM-boot devices. +0 is NAND, +1 is NTRCARD, +2 is WiFi Flash, +3 is sleep sensor state.
- s8[8] `0x1FFFE000+0x10`: status-codes from `nand_findfirmpartition_loadfirm()`, for each of the 8 NCSD partitions.
- u32 `0x1FFFE000+0x18`: SD driver internal error bitfield.
- u32 `0x1FFFE000+0x1C`: R1 status bits received from the SD device, AND-ed with `0xFDFF0080` if eMMC (NAND), otherwise `0xFDF90008` if SD.

#### BootROM SD driver error bits

| Value | Description |
|---|---|
| `0x1` | STATUS2: received cmd field does not match what was sent |
| `0x2` | STATUS2: received CRC does not match what was calculated |
| `0x4` | STATUS2: framing error, stop bit was not encountered |
| `0x8` | STATUS2: data was not received within the timeout period |
| `0x10` | STATUS2: RX FIFO overflow |
| `0x20` | STATUS2: TX FIFO overflow |
| `0x40` | STATUS2 (bit31): illegal access error (???) |
| `0x80` | At least one error bit was set in the command reply from the SD device, or other unexpected state is reported. |
| `0x100` | An illegal command was received by the SD device (ILLEGAL_COMMAND bit set). |
| `0x200` | Timer-based timeout while waiting for SD device operations to finish. |
| `0x400` | Got a timer-based timeout during MMC initialization sequence. |
| `0x800` | ??? some sort of timeout |
| `0x8000` | Timeout while trying to perform AES operation on sector data |
| `0x80000` | Tried to perform AES operation while another AES operation is taking place |

#### BootROM SD device error bits
Received directly from the device, in the same format as in an R1 type reply. See SD Specifications Part 1 Physical Layer Simplified Specification for the error bit list.

#### BootROM Status Codes

| Value | Description |
|---|---|
| `0x00` | Device was not considered to be loaded. Can also indicate success, but not necessarily when seeing the blue bootrom error screen. |
| `0xFF` (-1) | Partition skipped due to it not being a FIRM partition (partition fs type isn't `0x3` and partition fs crypt-type isn't `0x2`). |
| `0xFE` (-2) | Device initialization failed due to it missing or malfunctioning |
| `0xFD` (-3) | *unobtainable* SD driver initialization failed due to boot9 state not being initialized correctly (it's always initialized) |
| `0xF8` (-8) | The FIRM header magic is not matching "FIRM". |
| `0xF7` (-9) | FIRM image loading skipped due to already having found an equal or higher priority (`firmhdr+4`) FIRM to load. |
| `0xEF` (-17) | Failed to load NCSD header from NAND |
| `0xEE` (-18) | NCSD header magic is not "NCSD", or NCSD header RSA verification failed. |
| `0xDF` (-33) | Failed to read FIRM header from device. |
| `0xDE` (-34) | FIRM header magic is not "FIRM", or FIRM header RSA verification failed. |
| `0xCF` (-49) | FIRM section loading failed: FIRM section load address blacklist tripped, failed to read FIRM section data into memory, or FIRM section hash verification failed |

### Boot9 startup
`0xffff0000` jumps to `0xffff8000`, which is crt0:
- Very first thing: clears u8 register `0x10000002` (`CFG_RST11`) bit 0 to zero.
- `sp` is initialized for each cpumode; IRQs/FIQs are disabled during the first mode-switch.
- Order of mode-switches + sp initialization: svc-mode = `0xfff04000`, irq-mode = `0xfff03f00`, system-mode = `0xfff03b00`. Rest of code runs in system-mode.
- Then `L_ffff80cc/mpu_init()` is called.
- Then `L_ffff0038()` is called, which initializes the exception-handler addresses @ `0x08000000`.
- Then `L_ffff81b8()` is called (r4 + lr saved on the DTCM stack); after calling a memclear function which doesn't do anything, it clears `0x08000030` size `0x10`. Here the DTCM at `0xfff00000` size `0x4000` is cleared.
- Then `L_ffff81b4()` is called, branching to `DTCM_init()`. This copies the initial DTCM data from the Boot9 data image into boot9, then clears `0xFFF00230` - `0xFFF01AC0`.
- Then `LT_ffff8228/main` is jumped to, with LR set to the address of an infinite-branch-loop instruction.

`mpu_init()`:
- Bitmask `0x000f9005` is cleared in the cp15 control register. MCR instructions then execute: flush entire instruction cache, flush entire data cache, drain write buffer.
- The 8 MPU memregions are initialized.
- ITCM memregion reg = `0x24`: baseaddr=`0x0`, size = 128MB (`0x08000000`).
- DTCM memregion reg = `0xfff0000a`: baseaddr=`0xfff00000`, size=16KB (`0x00004000`).
- Instruction-cachable and data-cachable/bufferable bits for the MPU regions are set up.
- Instruction/data access permissions for the MPU regions are set up.
- Lastly bitmask `0x0005707d` is orred in the cp15 control register.

### Boot9 main()
Functions called: `LT_ffff2024()`, `LT_ffff1ff8()`, `pxi_init()`, `rsa_init()`, `initialize_rsakeyslots_pubk()`, `crypto_initialize()`, `aesengine_reset()`.
- AES keyslot `0x3F` setup: `aesengine_setnormalkey(0x3f, 5, ptr)` is called. ptr on retail (`CFG_UNITINFO` check) is `0xffffd6e0`, `0xffffd700` for devunit. Then essentially `aesengine_setctr(5, ptr+0x10)` is executed. Then AES keyslot `0x3f` is selected.
- When calling `otp_decrypt(sp+4)`, `otp_verify(sp+4)`, `initialize_consoleunique_itcm(sp+4, 0x07ffb800)`: if any returns zero, immediately jumps to setting ptr to `0x10012000` (otp); otherwise when all return non-zero ptr = sp+0x94.
- Then `initialize_aeskeys_wrap(ptr, 0x70)` is executed.
- Then sp+4 size `0x100` is cleared to zero.

NAND firm-boot code-block (boot9 is basically hard-coded to use deviceid NAND, not SD):
- `timer_updatestoredstate()` is called, then the AES keyslot for NAND-FIRM is selected (`0x6`).
- `LT_ffff56c8()` is called; if nonzero, statuscode is set to ~2 and jumps to `NAND_BOOTEND`.
- `LT_ffff5774(0x201)` is called; if nonzero, statuscode is set to ~1 and jumps to `NAND_BOOTEND`.
- `fsdriver_setup_mmc()` is called, then `nand_findfirmpartition_loadfirm(0)`, with statuscode set to the retval.
- A loop runs 8 times: writes the output from `get_errorcode_arrayentry_xfff005e8(loopindex)` to u8 `0x1fffe000+0x10+loopindex` (copying the array of 32bit error-codes for all 8 NCSD partitions initialized by `nand_findfirmpartition_loadfirm()` to the array of 8bit entries at `0x1fffe000+0x10`).
- `NAND_BOOTEND`: statuscode is written to u8 `0x1fffe000+0xc`; then `LT_ffff5690(0x201, 0x1fffe018, 0x1fffe01c)` is called; then `LT_ffff5644()`; then `timer_updatestoredstate()`. When statuscode==0 (success) it jumps to `FIRMLOAD_END`; otherwise continues to the next code-block.

Wifi spi-flash firm-boot code-block (executed when no FIRM was loaded successfully so far):
- `timer_updatestoredstate()` is called.
- `spi_wififlash_cmdgetstatusreg(sp+0x100)` is executed. When bit0 of the output u8 at sp+0x100 is clear, it continues; otherwise statuscode is set to ~1 and jumps to `SPIFLASH_BOOTEND`.
- `fsdriver_setup_wififlash()` is called. Then `read_firmhdr_validate_loadfirm(0, 2)` is called, with statuscode set to the retval.
- `SPIFLASH_BOOTEND`: statuscode is written to u8 `0x1fffe000+0xe`; then `timer_updatestoredstate()`. When statuscode==0 it jumps to `FIRMLOAD_END`; otherwise executes `writenormalkey_keyslot3f()`, then jumps to `FIRMLOAD_FAILURE`.

`FIRMLOAD_END`:
- Calls `firmhdr_getarm11_entrypoint()` and `firmhdr_getarm9_entrypoint()`; immediately after each, checks if retval is 0, and if so jumps to `FIRMLOAD_FAILURE`.
- After calling `initialize_x07ffbd00_x07ffc100_rsakeyslotsprivk()`, jumps to `FIRMLOAD_EXIT`.

`FIRMLOAD_FAILURE`:
- Clears `0x07ffb800` size `0x3c70` to zero, endaddr = `0x07fff470`. Then continues to `FIRMLOAD_EXIT`.

`FIRMLOAD_EXIT`:
- `firmboot()` is called, which should never return. The instruction after this bl is a call for `panic()`.

### Boot11
`main()` calls: `LT_1263c();` ... `LT_13944()` ... `pxi_init();` `initializefuncptr_firmboot_start(firmbootbegin_funcptr);` `firmboot();` `return;`

`LT_12220/initializefuncptr_firmboot_start` (inr0=funcptr):
- Writes inr0 to address `0x1ffe8028`, then returns. Initializes the funcptr which `firmboot()` can call after the very first func-call.

`LT_13944`:
```c
if(i2cmcu_readregf(sp+0)==0)
{
	return (*((u8*)0x10147000) >> 4) & 1;//Reads GPIO when reading I2C fails.
}
```
It basically does "return ^ 0x2". Returns `0x2` when the system shell is closed (sleep-mode), otherwise `0x0`.

`LT_12454/firmboot`:
- The arm11 version of the boot9 `firmboot()` function; the final function called from main(). Functionality identical to boot9's, minus addresses.
```c
ptr = firmboot_loadentrypoint11();
funcptr = *(0x1ffe8028);
if(funcptr)funcptr(ptr);
LT_11ffc(ptr);
return;
```

### Boot Procedure
- 0 seconds — unit is powered on. The ARM9 and ARM11 bootroms begin execution.
- <= ~1 second — BootROMs fully run, load FIRM, etc. The loaded FIRM begins running. The ARM11 sysmodules included with FIRM are launched by ARM11-kernel, etc. The PM module launches NS. If auto-booting is needed, NS will auto-boot titles. Otherwise NS launches ErrDisp and the current active menu via the PM module (on retail usually the Home Menu). The PM module first launches the module dependencies when launching a process, prior to actually launching the process.
- 4 seconds — the LCD screens are initialized.
- 7 seconds — Home Menu is fully initialized/loaded.

### NAND Reads during Boot
During a successful boot on 6.x, the bootloader (and firm) reads the following sectors from NAND (in this order):
- `00000000` (NCSD Partition Table) — only verify 'FIRM' magic? (A second Header-read will be attempted even if everything except the magic is 0xFF...)
- `0B130000` (FIRM Partition)
- `0B530000` (Secondary FIRM Partition)
- Verify RSA signature and parse Header:
  - `0B130000` (FIRM: Header)
  - `0B130200` (FIRM: Section 1)
  - `0B163E00` (FIRM: Section 2)
  - `0B193E00` (FIRM: Section 3)
- `00013000` .. below is probably NATIVE_FIRM booting: `00014000`, `00015000`, `00016000`, `00017000`, `09011A00`, `09011C00`, `09012000`, `09012400`, ...

### Error Codes
When the 3DS does not find the NAND chip:

| Error | Description |
|---|---|
| `00F800FE 00000000 00000000 00000200 00000000` | Error when having SD-card reader connected to NAND during boot. |
| `00F800FE 00000000 00000000 00000400 00000000` | NAND not found error (?) |
| `00F800FE FFFFFFFF FFFFFFFF 00000080 00800000` | NAND error when DAT1 was used as DAT0. |
| `00F800FE FFFFFFFF FFFFFFFF 00000005 00800000` | NAND error when DAT2 was used as DAT0. |
| `00F800FE FFFFFFFF FFFFFFFF 00000005 00000000` | NAND error when DAT3 was used as DAT0. |
| `00F800FF F8F8FFFF FFFFFFFF 00000000 00000000` | Both the firm0 and firm1 partitions are corrupt (failed signature checks). |
| `00F800FF DEDEFFFF FFFFFFFF 00000000 00000000` | Both the firm0 and firm1 partitions are corrupt (possibly related to certain flags missing?) |
| `00F800FF CFCFFFFF FFFFFFFF 00000000 00000000` | Both the firm0 and firm1 partitions are corrupt |
| `00F800EE FFFFFFFF FFFFFFFF 00000000 00000000` | NCSD header in sector 0 is corrupt (failed signature check). |

### Hardware Failure indications
When a hardware failure is detected, a LED indicator is shown. If a Nintendo 3DS console's screen is replaced with another model's screen, the console powers on, the screens stay black, but after a minute the wireless LED blinks four times, stays on for a second, then powers off. The blue LED stays on. Usually, when a hardware failure is detected, the console crashes or powers off immediately.

### Tools
- boot9_tools

## FIRM

The 3DS firmware file format contains up to four 'sections' of data comprising the ARM9 and ARM11 kernels, and some fundamental processes. The firmware sections are not encrypted. A FIRM contains all the data required to set up the ARM9 and ARM11 kernels, and basic operating functionality.

- The ARM9 section contains the ARM9 kernel (and loader) and the Process9 NCCH (the only process run in user mode on the ARM9).
- The ARM11 sections contain the ARM11 kernel (and loader), and various ARM11 process NCCHs. For NATIVE_FIRM/SAFE_MODE_FIRM these ARM11 processes are `sm`, `fs`, `pm`, `loader`, and `pxi`. Normally the 4th section is not used.
- The code loaded from FIRM is constantly running on the system until another FIRM is launched.
- The ARM11 kernel is hard-coded to always decompress the ExeFS `.code` of embedded ARM11 NCCHs without checking the exheader compression bit.

### FIRM Header

| OFFSET | SIZE | DESCRIPTION |
|---|---|---|
| `0x000` | 4 | Magic 'FIRM' |
| `0x004` | 4 | Boot priority (highest value = max prio), normally zero. |
| `0x008` | 4 | ARM11 Entrypoint |
| `0x00C` | 4 | ARM9 Entrypoint |
| `0x010` | `0x030` | Reserved |
| `0x040` | `0x0C0` (`0x030`*4) | Firmware Section Headers |
| `0x100` | `0x100` | RSA-2048 signature of the FIRM header's SHA-256 hash. Checked when bootrom/Process9 do FIRM-launch (public key hardcoded in each). Not checked when installing FIRM to the NAND firm0/firm1 partitions. |

### Firmware Section Headers

| OFFSET | SIZE | DESCRIPTION |
|---|---|---|
| `0x000` | 4 | Byte offset |
| `0x004` | 4 | Physical address where the section is loaded to. |
| `0x008` | 4 | Byte-size. Used to determine whether the section exists, by checking for value `0x0`. |
| `0x00C` | 4 | Copy-method (0 = NDMA, 1 = XDMA, 2 = CPU mem-copy). Process9 ignores this field. Boot9 doesn't immediately throw an error when this isn't 0..2; it jumps over section-data-loading, resulting in the hash verification being done with the hash already stored in the SHA hardware. |
| `0x010` | `0x020` | SHA-256 Hash of Firmware Section |

Section contents may be encrypted if the FIRM is not meant to be booted from NAND (e.g. from SPI flash or NTR cartridge). If hash checks fail for all sections when treated as plaintext, try checking whether the sections are encrypted (encryption detailed on the Bootloader page).

### New_3DS FIRM
For New3DS firmwares (NATIVE_FIRM, TWL_FIRM, ...), the ARM9 FIRM binary has an additional layer of crypto. At the end of each ARM9 binary there's a plaintext loader. The FIRM header format is identical to regular 3DS FIRM (the RSA modulo is the same too).

Before checking `CFG_SYSPROT9`, the loader `main()` does:
- On 9.5.0-X: executes a nop instruction with r0=0 and r1=<address of arm9binhdr+0x50>.
- Clears bit6 in `REG_AESKEYCNT`.

If `CFG_SYSPROT9` bit 1 is clear (OTP area unlocked → hard reboot):
- Clears `0x200`-bytes on the stack, reads NAND sector `0x96` (NAND image offset `0x12C00`), size `0x200` bytes, into that stack buffer.
- Checks `CFG_SYSPROT9` bit 1 again; if set, executes a panic function (set r0-r2=0, execute nop instruction, then execute "bkpt 0x99").
- Hashes data from the OTP region `0x10012000`-`0x10012090` using SHA256 via the SHA hardware.
- Clears bit6 in `REG_AESKEYCNT`. Initializes AES keyslot `0x11` keyX, keyY to the lower and higher portion of the above hash respectively — the keyX+keyY are console-unique.
- Decrypts the first `0x10`-byte block in the read NAND sector with keyslot `0x11` using AES-ECB. 9.6.0-X: also decrypts the `0x10` bytes at offset `0x10` in the sector with keyslot `0x11`.
- Clears the normalkey, keyX, and keyY for keyslot `0x11` to zero. Runs the TWL key-init/etc code originally in the ARM9-kernel, then writes `0x2` to `CFG_SYSPROT9` to disable the OTP area.
- Uses the decrypted block from sector+0 to set the normalkey for keyslot `0x11`. Decrypts `arm9_bin_buf+0` using keyslot `0x11` with AES-ECB, and initialises keyX for keyslot `0x15` with it.
- 9.6.0-X: uses the decrypted block from sector+0 to set the normalkey for keyslot `0x11`; decrypts a `0x10`-byte block from arm9loader .(ro)data using keyslot `0x11` with AES-ECB, and initializes keyX for keyslot `0x18` with it (same block as previous versions).
- 9.6.0-X: keyslot `0x16` keyX init moved here. Same code as 9.5.0-X, except the decrypted normalkey from sector+0x10 is used for keyslot `0x11` instead.
- Initialises KeyX for keyslots `0x18`..`0x1F` (`0x19`..`0x1F` with 9.6.0-X) with the output of decrypting a `0x10`-byte block with AES-ECB using keyslot `0x11`. This block was changed to a new one separate from keyslot `0x18`, starting with 9.6.0-X. The last byte in this `0x10`-byte input block is increased by `0x01` after initializing each keyslot. Before the crypto each time, the loader sets the normal-key for keyslot `0x11` to the plaintext normalkey from sector+0 (+0x10 with 9.6.0-X). These are New3DS-specific keys.
- 9.5.0-X (moved with 9.6.0-X): sets the normal-key for keyslot `0x11` to the same one already decrypted on the stack. Decrypts the `0x10`-byte block at arm9binhdr+0x60 with AES-ECB using keyslot `0x11`, then sets the keyX for keyslot `0x16` to the output data.
- 9.5.0-X: the normalkey, keyX, and keyY for keyslot `0x11` are then cleared to zero.

When `CFG_SYSPROT9` bit 1 is set (loader runs again for firm-launch), the normalkey, keyX, and keyY for keyslot `0x11` are cleared to zero.

It sets KeyY for keyslot `0x15` (`0x16` with 9.5.0-X) to `arm9_bin_buf+16`, the CTR to `arm9_bin_buf+32` (both unique for every version). It then decrypts the binary with AES-CTR. When done, it sets the normal-key for the keyslot used for binary decryption to zeros. It then decrypts `arm9_bin_buf+64` using a hardcoded keyY for keyslot `0x15` (9.5.0-X/9.6.0-X also uses keyslot `0x15`), sets the normal-key to zeros again, then makes sure the output block is all zeroes. If it is, it does cleanup and jumps to the entrypoint for the decrypted binary. Otherwise it clears the keyX, keyY, and normal-key for each keyslot initialized by this loader (on 9.6.0-X+; on older versions this was bugged and cleared keys `0x00`..`0x07` instead of `0x18`..`0x1F`), does cleanup, then loops forever.

ARM9 binary header:

| OFFSET | SIZE | DESCRIPTION |
|---|---|---|
| `0x000` | 16 | Encrypted KeyX (same for all FIRM's) |
| `0x010` | 16 | KeyY |
| `0x020` | 16 | CTR |
| `0x030` | 8 | Size of encrypted binary, as ASCII text? |
| `0x038` | 8 | ? |
| `0x040` | 16 | Control block |
| `0x050` | 16 | Added with 9.5.0-X. Only used for hardware debugging: a nop instruction is executed with r0=0 and r1=<address of this data>. |
| `0x060` | 16 | Added with 9.5.0-X. Encrypted keyX for keyslot `0x16`. |

Originally the padding after the header before offset `0x800` (start of actual ARM9-binary) was `0xFF` bytes; with 9.5.0-X this was changed to `0x0`. For the New3DS NATIVE_FIRM arm9-section header, the only difference between the 8.1.0-0_New3DS version and the 9.0.0-20 version is that the keyY, CTR, and the block at 0x30 in the header were updated.

#### New3DS ARM9 binary loader versions

| FIRM system version(s) | Description |
|---|---|
| 8.1.0-0_New3DS - 9.3.0-X | Initial version. |
| 9.5.0-X | Added keyX initialization for keyslot `0x16`; added code for clearing keyslot `0x11` immediately after the code finishes using keyslot `0x11`. The keyslot used for arm9bin decryption was changed from `0x15` to `0x16`. Added code for clearing keyslot `0x16` when control-block decryption fails. Added code for using arm9bin_hdr+0x50 with a nop instruction at the very beginning of the main arm9-loader function. Added two new 0x10-blocks to the arm9bin-hdr. |
| 9.6.0-X - 11.3.0-X | See above. |

#### New3DS ARM9 kernel
The only actual code-difference for the Old3DS/New3DS ARM9-kernels' crt0, besides TWL AES / `0x10012000` related code, is that the New3DS ARM9-kernel writes `0x1` to `REG_EXTMEMCNT9` in the crt0.

#### New3DS Process9
Differences for Old3DS/New3DS Process9 with 9.3.0-X:
- The FIRM-launch code called at the end of the New3DS proc9 main() has different mem-range checks.
- In New3DS proc9, the v6.0/v7.0 keyinit function at the very beginning (before the original code) had additional code for setting CTRNAND keyslot `0x5`, with keydata from `.data`. After setting the keyY, the keyY in `.data` is cleared.
- In New3DS proc9, the functions for getting the gamecard crypto keyslots / NCCH keyslot can return New3DS keyslots when New3DS flags (NCSD/NCCH) are set.
- The code/data for the binary near the end of arm9mem is slightly different, because of memory-region sizes.
- The only difference in `.data` (besides the above code binary) is that New3DS proc9 has an additional `0x10`-byte block for the keyslot `0x5` keyY.

### Variations
Different official firmwares exist: the default NATIVE_FIRM runs all 3DS content and boots by default; backwards compatibility is handled by TWL_FIRM and AGB_FIRM; a rescue mode is provided by SAFE_MODE_FIRM.

#### NATIVE_FIRM
NATIVE_FIRM is the FIRM installed to the NAND firm partitions, loaded by bootrom.

Version history:

| System version | old 3DS title version | old 3DS hex title contentID | Kernel/FIRM version (old 3DS/new 3DS) | FIRM ARM11-sysmodule Product Code |
|---|---|---|---|---|
| Factory FIRM (titleID `00040001-00000002`) | v0 | 00 | 2.3-0 |  |
| Pre-1.0. Referenced in the v1.0 Home Menu NCCH plain-region. | 2.23-X |  |  |  |
| 1.0.0 | v432 | 00 | 2.27-0 |  |
| 1.1.0 | v1472 | 02 | 2.28-0 |  |
| 2.0.0 | v2516 | 09 | 2.29-7 |  |
| 2.1.0 | v3553 | 0B | 2.30-18 | 0608builder |
| 2.2.0 | v4595 | 0F | 2.31-40 | 0909builder |
| 3.0.0 | v5647 | 18 | 2.32-15 | 1128builder |
| 4.0.0 | v6677 | 1D | 2.33-4 | 0406builder |
| 4.1.0 | v7712 | 1F | 2.34-0 | 0508builder |
| 5.0.0 | v8758 | 25 | 2.35-6 | 0228builder |
| 5.1.0 | v9792 | 26 | 2.36-0 | 0401builder |
| 6.0.0 | v10833 | 29 | 2.37-0 | 0520builder |
| 6.1.0 | v11872 | 2A | 2.38-0 | 0625builder |
| 7.0.0 | v12916 | 2E | 2.39-4 | 1125builder |
| 7.2.0 | v13956 | 30 | 2.40-0 | 0404builder |
| 8.0.0 | v15047 | 37 | 2.44-6 | 0701builder |
| 8.1.0-0_New3DS | N/A | N/A | 2.45-5 |  |
| 9.0.0 | v17120 | 38 | 2.46-0 | 0828builder |
| 9.3.0 | v18182 | 3F | 2.48-3 | 1125builder |
| 9.5.0 | v19216 | 40 | 2.49-0 | 0126builder |
| 9.6.0 | v20262 | 49 | 2.50-1 | 0311builder |
| 10.0.0 | v21288 | 4B | 2.50-7 | 0812builder |
| 10.2.0 | v22313 | 4C | 2.50-9 | 1009builder |
| 10.4.0 | v23341 | 50 | 2.50-11 | 1224builder |
| 11.0.0 | v24368 | 52 | 2.51-0 | 0406builder |
| 11.1.0 | v25396 | 56 | 2.51-2 | 0805builder |
| 11.2.0 | v26432 | 58 | 2.52-0 | 1015builder |
| 11.3.0 | v27476 | 5C | 2.53-0 | 0126builder |
| 11.4.0 | v28512 | 5E | 2.54-0 | 0314builder |
| 11.8.0 | v29557 | 64 | 2.55-0 | 0710pseg-ciuser |
| 11.12.0 | v30593 | 66 | 2.56-0 | 1021pseg-ciuser |
| 11.14.0 | v31633 | 69 | 2.57-0 | 0929pseg-ciuser |
| 11.16.0 | v32673 | 6C | 2.58-0 | 0701pseg-ciuser |

Kernel/FIRM versions use the format: `<KERNEL_VERSIONMAJOR>.<KERNEL_VERSIONMINOR>-<KERNEL_VERSIONREVISION>`.

#### SAFE_MODE_FIRM
SAFE_MODE is used for running the System Updater. SAFE_MODE_FIRM and NATIVE_FIRM for the initial versions are exactly the same, except for the system core version fields. Kernel/FIRM versions for SAFE_MODE_FIRM: (old3ds) v432 = 3.27-0, v5632 = 3.32-0, (new3ds) v16081 = 3.45-3.

#### TWL_FIRM
TWL_FIRM handles DS(i) backwards compatibility.
- The 3DS-mode ARM9 core switches into DSi-mode (for running DSi-mode ARM9 code) by writing to a PDN register (this changes the memory layout to DSi-mode / etc, therefore this register poke *must* be executed from ITCM). This is the final 3DS-mode register poke before the ARM9 switches into DSi-mode.
- DS(i)-mode ARM7 code is run on the internal ARM7 core, started up during TWL_FIRM boot. Trying to read from the exception-vector region (address `0x0`) under this DSi-mode ARM7 seems to only return 0x00/0xFF data. The DSi-mode ARM7 runs code (stored in TWL_FIRM) which pokes some DSi-mode registers that on the DSi were used for disabling access to the DSi bootROMs, but these registers do not affect the 3DS DSi-mode ARM9/ARM7 "bootrom" region (exceptionvector region + 0x8000) at all.
- For shutting down the system, TWL_FIRM writes u8 value 8 to I2C MCU register `0x20`. For returning to 3DS-mode, TWL_FIRM writes value 4 to that MCU register to trigger a hardware system reboot.
- The TWL_FIRM ARM11-process includes a TWL bootloader.

TWL_FIRM verifies all TWL RSA padding with the following (different from the DSi "BIOS" code):
- The first byte must be `0x0`.
- The second byte must be `0x1` or `0x2`.
- Executes a `while(<value of byte at current pos in RSA message>)`. When the second_byte in the message is `0x1`, the byte at curpos must be `0xFF` (otherwise the non-zero value of the byte at curpos doesn't matter). This loop must find a zero byte before offset `0x7F` in the message, otherwise an error is returned.
- Returns an address for msg_curpos+1. totalhashdatasize = rsasig_bytesize − above position in the message for the hashdata. The actual "totalhashdatasize" in the RSA message must be <= `<expected hashdata_size>` (`0x74` for bootloader). The TWL_FIRM code copies the RSA "hashdata" to the output buffer, using the actual size of the RSA "hashdata".

#### AGB_FIRM
AGB_FIRM handles running GBA VC titles. The ARM9 FIRM section for TWL_FIRM and AGB_FIRM are exactly the same (for versions updated with the same system-update).

### FIRM Launch Parameters
The FIRM-launch parameters structure is located at FCRAM+0, size `0x1000` bytes. The ARM11-kernel copies this structure elsewhere, then clears the `0x1000` bytes at FCRAM+0. It will not handle an existing structure at FCRAM+0 if `CFG_BOOTENV` is zero. The ARM9 kernel writes some values about the boot environment to AXI WRAM during init to enable this. Note: NATIVE_FIRM ARM11-kernel didn't parse this during boot until 3.0.0-X?

| OFFSET | SIZE | DESCRIPTION |
|---|---|---|
| `0x000` | `0x300` | TWL auto-load parameters, passed as-is onto the new title. NS will only read the oldTitleId field and add it to the TWL title list if it's a CTR titleId. |
| `0x300` | `0x100` | 'TLNC' block created by TWL applications, handled by NS for backwards-compatibility purposes. |
| `0x400` | `0x4` | Flags |
| `0x410` | `0xC` | Used for overriding the FIRM_* fields in Configuration_Memory when the flag below is set, in this order (data-copy from here to `0x1FF80060`): "FIRM_?", FIRM_VERSIONREVISION, FIRM_VERSIONMINOR, FIRM_VERSIONMAJOR, FIRM_SYSCOREVER, and FIRM_CTRSDKVERSION. |
| `0x438` | `0x4` | The kernel checks this field for value `0xFFFF`; if it matches, the kernel uses the rest of these parameter fields, otherwise FIRM-launch parameters fields are ignored. |
| `0x43C` | `0x4` | CRC32, calculated starting at FIRM-params offset `0x400`, size `0x140` (with this field cleared to zero during calculation). When invalid, the kernel clears the entire buffer used for storing the FIRM-params, so no actual FIRM-params are handled after that. |
| `0x440` | `0x10` | Titleinfo Program Info, used by NS during NS startup, to launch the specified title when the below flag is set. |
| `0x450` | `0x10` | Titleinfo Program Info. Might be used for returning to the specified title, once the above launched title terminates? |
| `0x460` | `0x4` | Bit0: 0 = titleinfo structure isn't set, 1 = titleinfo structure is set. |
| `0x480` | `0x20` | Can be set via buf1 for APT:SendDeliverArg/APT:StartApplication. |
| `0x4A0` | `0x10` | Can be set by NSS:SetWirelessRebootInfo. |
| `0x4B0` | `0x14` | SHA1-HMAC of the banner for TWL/NTR titles. Can be set by NSS:SetTWLBannerHMAC. |
| `0x500` | `0x40` | Used by APT:LoadSysMenuArg and APT:StoreSysMenuArg. |
| `0xD50` | `0x20` | Atheros WiFi configuration struct |
| `0xD70` | `0x290` | Config data struct for LGY FIRM. |

Flags from offset `0x400`:

| OFFSET | SIZE | DESCRIPTION |
|---|---|---|
| `0x0` | `0x1` | Can override the default FCRAM memory-regions allocation sizes (APPLICATION, SYSTEM, and BASE). Values same as Configmem-APPMEMTYPE. Values 0-1 are handled the same way by the kernel. For NS, 0=titleinfo structure for launching a title isn't set, non-zero=titleinfo structure is set. |
| `0x1` | `0x3` | Setting bit0 here enables overriding the FIRM_* fields in Configuration_Memory. |

Atheros WiFi configuration struct for booting TWL_FIRM, from offset `0xD50`. Copied directly to `0x20005E0` in DSi memory. Since DSi cartridge ROMs include SDIO drivers for the wireless card and can't be updated, this structure allows interoperability between the original DSi wireless cards (AR6002/DWM-W015 and AR6013/DWM-W024) as well as the 3DS's AR6014/DWM-W028.

| OFFSET | SIZE | DESCRIPTION |
|---|---|---|
| `0x0` | `0x1` | WiFi Board Type (1=DWM-W015, 2=DWM-W024, 3=DWM-W028; `0x03` on 3DS) |
| `0x1` | `0x1` | Unknown (`0x00`) |
| `0x2` | `0x2` | CRC16 from `0x4` to `0x20` (`0x1C` bytes) |
| `0x4` | `0x4` | Atheros RAM Vars/Host Interest address (`0x520000` on 3DS) |
| `0x8` | `0x4` | Atheros RAM base (`0x520000` on 3DS) |
| `0xC` | `0x4` | Atheros RAM size (`0x20000` on 3DS) |
| `0x10` | `0x10` | Unknown (Zeroed) |

Config struct for booting LGY FIRMs from offset `0xD70`:

| OFFSET | SIZE | DESCRIPTION |
|---|---|---|
| `0x0` | `0x1` | RTC compensation value (config block `0x30000`). |
| `0x1` | `0x1` | Sound output mode (config block `0x70001`). |
| `0x2` | `0x1` | System language (config block `0xA0002`). |
| `0x3` | `0x1` | Region from SecureInfo ("pseudo-block" `0x140000` in LGY FIRM). |
| `0x4` | `0xF` | Serial number from SecureInfo ("pseudo-block" `0x140001` in LGY FIRM). |
| `0x13` | `0x1` | TWL country code (config block `0x100002`). |
| `0x14` | `0x10` | TWL "movable" UID, used for DSiWare exports (config block `0x100003`). |
| `0x24` | `0x2` | TWL EULA info (config block `0x100000`). |
| `0x26` | `0x1` | Cleared to zero. |
| `0x27` | `0x1` | Cleared to zero. |
| `0x28` | `0x94` | TWL parental control data (config block `0x100001`). |
| `0xBC` | `0x2` | LCD flicker calibration data (config block `0x50000`). |
| `0xBE` | `0x2` | Backlight data (config block `0x50001`). |
| `0xC0` | `0x38` | Backlight PWM table (config block `0x50002`). |
| `0xF8` | `0x20` | Power saving mode (ABL) calibration (config block `0x50004`). |
| `0x118` | `0x134` | CODEC calibration data (config block `0x20000`). |
| `0x24C` | `0x10` | Touch screen calibration data (config block `0x40000`). |
| `0x25C` | `0x1C` | Analog stick calibration data (config block `0x40001`). |
| `0x278` | `0x4` | Cleared to zero. |
| `0x27C` | `0x4` | Cleared to zero. |
| `0x280` | `0x8` | User time offset (config block `0x30001`). |
| `0x288` | `0x2` | CRC16 over the above fields from offset `0x0`, size `0x288`. If not valid, LGY FIRM uses dummy data from .(ro)data. |
| `0x28A` | `0x2` | Version, maybe? If non-zero, the size (below) is hardcoded (currently) to value `0x288`, otherwise the size field below is used. |
| `0x28C` | `0x4` | Value `0x288` (size used for verifying the CRC16). |

"Cleared to zero" fields above are not read at all by LGY FIRM.

## Factory Setup

### Setup Process
- `Nandrw/sys/updater.log`, `Twln/sys/log/inspect.log` and `Twln/sys/log/product.log` get written during Factory Setup. CTRAging appears to do the product.log writing.
- It is currently unknown how CTRAging is launched (although they may use the ntrboot on the bootrom).

### Titles — Overview
- Factory firmware is effectively a firmware consisting of NATIVE_FIRM, TWL_FIRM and AGB_FIRM, all system modules, TestMenu and CTRAging.
- On O3DS, all system titles have TID high `00040001`. This may be convention of a very old firmware since NATIVE_FIRM in the factory is extremely old, being over 20 versions behind 1.0. TestMenu also has this TID high.
- For N3DS, the title IDs match the normal TID-highs. The entire N3DS factory firmware appears to be based on some firmware around 8.1. The TestMenu TID high was adjusted to match the TestMenu in the Nintendo CTR SDK.
- Most (but apparently not all) units ship with tickets for all factory titles in `ticket.db`, signed with retail keys. All factory titles for retail units use the retail NCCH secure crypto; the NCCH access desc uses the retail keys for signatures too. This suggests that at the point the factory firmware is booted for the first time, the OTP (one-time programmable) region has already been programmed or the bootroms set the keys for retail by default.

### Title List

| TID-high | TID-low | Description |
|---|---|---|
| `00040000` | `0F980000` | CTRAging ("Test Program") |
| `00040001` | `00000002` | NATIVE_FIRM |
| `00040001` | `00000102` | TWL_FIRM |
| `00040001` | `00000202` | AGB_FIRM |
| `00040001` | `00001802` | codec sysmodule |
| `00040001` | `00001902` | dmnt sysmodule (Debugger sysmodule) |
| `00040001` | `00001A02` | dsp sysmodule |
| `00040001` | `00001B02` | gpio sysmodule |
| `00040001` | `00001D02` | hid sysmodule |
| `00040001` | `00001E02` | i2c sysmodule |
| `00040001` | `00001F02` | mcu sysmodule |
| `00040001` | `00002102` | pdn sysmodule |
| `00040001` | `00002302` | spi sysmodule |
| `00040001` | `00002702` | csnd sysmodule |
| `00040001` | `00002802` | dlp sysmodule |
| `00040001` | `00002A02` | mp sysmodule |
| `00040001` | `00002B02` | ndm sysmodule |
| `00040001` | `00002C02` | nim sysmodule |
| `00040001` | `00002D02` | nwm sysmodule |
| `00040001` | `00002E02` | socket sysmodule |
| `00040001` | `00003102` | ps module |
| `00040001` | `00003202` | friends sysmodule |
| `00040001` | `00003302` | ir sysmodule |
| `00040001` | `00003402` | boss sysmodule |
| `00040001` | `00008002` | NS |
| `00040001` | `00008102` | TestMenu (O3DS) |
| `00040001` | `00008A02` | DevErrDi |
| `00040030` | `00008102` | TestMenu (some O3DS (?), all N3DS) |

### TestMenu
- TestMenu is similar to its Nintendo CTR SDK equivalent.
- On O3DS factory TestMenu, two strings do not appear to be part of the standard Nintendo CTR SDK TestMenu: "run TWL test app" and "run AGB test app."
- On N3DS, TestMenu appears to be identical to the Nintendo CTR SDK TestMenu revision.
- No TestMenu version is capable of launching CTRAging directly: O3DS factory TestMenu can only launch DevMenu installed on NAND, the inserted cartridge and the TWL/AGB test apps; N3DS factory TestMenu can only launch DevMenu installed on NAND, the inserted cartridge and System Settings.

### CTRAging
- CTRAging appears to be a title used for hardware testing at the factory. It displays images, Chinese/Asian-language and text, both apparently for system assembly/testing. It includes images for each 3DS model (which ones depends on the CTRAging version): original Old3DS, Old3DS XL, 2DS, regular New3DS, and New3DS XL. Some New3DS JPEG images have an EXIF last-modified timestamp of 2013, July-September.
- Full dumps of CTRAging have only been possible on the N3DS. A menu can be pulled up by holding START.
- On O3DS, ExeFS:/.code is consistently corrupted. It is unknown whether this is coincidental or whether CTRAging is destroyed intentionally during any part of the factory setup.
- The O3DS version has vastly more services access compared to the N3DS version.

## Legacy FIRM PXI
PXI commands for TWL_FIRM/AGB_FIRM.

| Command Header | Available since system version | Description |
|---|---|---|
| `0x0001....` | 1.0.0-0 | Shuts down LgyP9, puts ARM9 into a `while(1) svcSleepThread(1*1000*1000);` loop at the end of main() |
| `0x00020080` | 1.0.0-0 | PrepareArm9ForTwl(u64 application_titleID) — launches the specified TWL title. |
| `0x00030080` | 1.0.0-0 | PrepareArm9ForAgb(u64 application_titleID) — launches the specified GBA VC title. On success, returns u64 GBA VC title exeFS .code length in cmdbuf[2]. |
| `0x00040080` / `0x00040000` | 1.0.0-0 | Process9 will eventually wait for the ARM11 to send this command after PrepareArm9ForTwl/PrepareArm9ForAgb is called. The input parameters should be 0 and `0x00040000` as this is a nested message of which the ITCM code consumes the first half. Returns 0 after going into AGB mode. |
| `0x00050040` | 1.0.0-0 | (u8 unk) Does some lowlevel sd/emmc register setting (different for unk=0 and unk=1). If unk=1, sets a flag; code ran during the pxi main-func loop detects this and calls `svcKernelSetState(2,0)`. |
| `0x0006....` | 1.0.0-0 | (DateTime datetimetoset, u8 shouldRead) — Sets the P9 date/time (calling the same function used by cmd 0xA for this), then reads (if shouldRead is not 0) or writes (if shouldRead is 0) ARM7_RTC_LO/HI registers to or from `agbsave_in_ram+0x60`. AgbBg doesn't appear to use this command at all. |
| `0x0007....` | 1.0.0-0 | Returns u8, IsSdCardInserted maybe? |
| `0x0008....` | 1.0.0-0 | Stubbed, returns `0xE0C0EC03`... |
| `0x0009....` | 1.0.0-0 | Stubbed, returns `0xE0C0EC03`... |
| `0x000A....` | 1.0.0-0 | Sets Process9's internal date/time. |
| `0x000B0240` | 1.0.0-0 | Used for TWL initialization, prior to using command `0x00020080`. Arguments: u8 <2 if card, else 3>, u8, u64 tid, u8 bannerHmac[`0x14`] |
| `0x000C0800` | 1.0.0-0 | Writes the input `0x80`-byte ASCII data to `nand:/rw/sys/lgy.log`. |

This PXI service seems to be based on Development Services PXI. Commands 0x8 and 0x9 in both are stubbed with the same function (returns `0xE0C0EC03`); commands that seem useless under NATIVE_FIRM have a purpose on legacy FIRMs (command 0xC does some "unnecessary copying to stack" on NATIVE_FIRM, but this same copy (`0x80` bytes) is used to write to lgy.log on legacy FIRMs); and commands that are essential (and only useful) on legacy FIRMs (0x2 and 0x3) are stubbed completely on NATIVE_FIRM.

Command 0x2:
- Waits for an u8 state field to become non-zero.
- Clears DSi memory, etc.
- Loads the DS(i) application specified by the command request titleID. If this fails, it immediately returns the error for this.
- Initializes the DSi memory at `0x02fe7000` and `0x02fffc00`.
- Loads the TWL launcher located at physical address `0x27C00000`, which was written there by the TwlBg ARM11 process.
- Loads the TWL bootloader.
- Initializes DSi memory/keys, `0x10018000` registers, etc.
- Writes value `0x3` to `REG_BOOTENV`, and value `0x1` to an u8 state field.
- Uses svcSignalEvent, then returns.

Command 0xA takes 3 arguments, packed into 12 bytes (no padding) as this structure:

```c
s32 year;
s8 month;
s8 day;
s8 day_of_week; // Sunday = 0, up to Saturday = 6
s8 hour;
s8 minute;
s8 second;
s16 ms;
```

This should be the current date/time (AgbBg seems to get it from MCU); it's converted from this structure into milliseconds, and saved into `.data`. Another `.data` variable is set from `svcGetSystemTick` by this command, and another function in (LGY) P9 essentially does `return date_time_set_from_this_command + ticks_to_ms(svcGetSystemTick() - systemtick_from_this_command);` to get the current date&time.

## NAND Redirection
NAND redirection is an umbrella term for methods used to redirect NAND reads and writes from the actual system storage (sysNAND) to the SD card (or technically, any other data source). Among other things, this allows accessing more recent (in some cases fully updated) system versions (installed on the redirection source) while keeping access to full-control exploits (through the old system installed on sysNAND).

### General Idea
The SD filesystem, being a FAT32 partition, can be shrunk and relocated easily. It is easy to make room on the SD card for a full NAND image. By not listing the NAND image partition in the SD card's Master Boot Record (the first 512 bytes of data on the device, responsible for providing information on the contained filesystems), the NAND image does not interfere with regular SD card access. The actual redirection needs to be done through use of a firmware modification depending on the location of the NAND image on the SD card. Two common approaches are known as EmuNAND and RedNAND (these terms are sometimes also used as synonyms for the concept of NAND redirection in general).

### RedNAND
RedNAND places the full NAND image at byte offset 512 on the SD card. The modified firmware hence needs to offset all NAND reads and writes by 512 bytes.

### EmuNAND
Calling the NAND image size N, EmuNAND places bytes [512:N-1] of the NAND image at byte offset 512 on the SD card, and bytes [0:511] at byte offset N. The modified firmware needs to make sure that NAND reads/writes to the first 512 bytes are redirected properly, but leaves all other accesses unmodified.

### Restrictions on New 3DS
If the sysNAND of a New 3DS console is below system version 9.6, it is not possible to have NAND redirection work with a redirected NAND of any system version since 9.6 without first obtaining the relevant keys. The AES engine keyslots introduced for NCCH decryption with 9.6 are initialized by arm9loader using data generated from OTP data upon boot. Since OTP access is blocked via `CFG_SYSPROT9` shortly after that, it's impossible to perform this keyslot initialization at any later time.

## CVer

### cup_list

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x800` | TitleID list of system titles |

Unused TitleID entries are all-zero, therefore the total number of entries can be determined by finding the first all-zero entry. This list does not contain *all* system titles, though most are contained in it. This file was removed from the CDN CVer RomFS, starting with 8.0.0-18.

### version.bin
An 8-byte file containing most of the data used for displaying the system version in System Settings. Format of the system version: "<major>.<minor>.-<revision><region>".

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x1` | Build version number |
| `0x1` | `0x1` | Minor version number |
| `0x2` | `0x1` | Major version number |
| `0x3` | `0x1` | Reserved |
| `0x4` | `0x1` | ASCII character for the system version region |
| `0x5` | `0x3` | Reserved |

### masterkey.bin
A `0x40`-byte file added with 7.2.0-17, used by System Settings.

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x4` | First u8 is region, next u8 is version, the rest is all-zero. v7.2 USA = `0xa01`, v8.0 USA = `0xb01`, v8.0 EUR = `0xb02`. |
| `0x4` | `0xC` | All-zero |
| `0x10` | `0x10` | AES counter value |
| `0x20` | `0x20` | Encrypted HMAC key, decrypted using AES-128-CTR using a key from mset .rodata and the above counter value. |

### titleversion.txt
Added with 9.6.0-X. With 9.6.0-X, this is a 5-byte file containing "9.6.7". This is the parsed version of the CVer TMD title-version. After USA 9.6.0-X for <=v11.0, this matches the version from CVer version.bin.

## Firmware Archiving Project
At some point under 2015, all old system titles were removed from the Nintendo update server NUS. For archiving purposes, the following recovered titles are listed:

| Title.Version | Owners |
|---|---|
| `0004013800000002.432` | mtheall |
| `0004013800000002.1472` | mtheall |
| `0004013800000002.2516` | mtheall |
| `0004013800000002.3553` | mtheall |
| `0004013800000002.4595` | mtheall |
| `0004013800000002.5647` | mtheall |
| `0004013800000002.6677` | mtheall, mid-kid |
| `0004013800000002.7712` | mtheall, mid-kid |
| `0004013800000002.8758` | mtheall, mid-kid |
| `0004013800000002.9792` | mtheall, mid-kid |
| `0004013800000002.10833` | mtheall, mid-kid |
| `0004013800000002.11872` | mtheall, mid-kid |
| `0004013800000002.12916` | mid-kid |
| `0004013800000002.13956` | mid-kid |
| `0004013800000002.15047` | mid-kid |
| `0004013800000002.17120` | mid-kid |
| `0004013800000002.18182` | mid-kid |
| `0004013800000002.19216` | mid-kid |
| `0004013800000002.20262` | mid-kid |
| `0004013800000002.21288` | mid-kid |
| `0004013800000002.22313` | mid-kid |
| `0004013800000003.5632` | mtheall, mid-kid |
| `0004013800000102.4625` | mtheall, mid-kid |
| `0004013800000102.5681` | mtheall, mid-kid |
| `0004013800000102.6704` | mtheall, mid-kid |
| `0004013800000102.7762` | mtheall, mid-kid |
| `0004013800000102.8817` | mtheall, mid-kid |
| `0004013800000202.2576` | mtheall, mid-kid |

## Automatic System Update Download
Beginning with the 2.0.0-2 update, system updates are automatically downloaded via the NIM module. The system only downloads updates; Home Menu only finalizes update installation once the user gives permission (via the "Install system update" dialog). Each time the event handle from NIMU command `0x00050000` is signaled, Home Menu uses NIMU:GetState and NIMU:CheckSysupdateAvailable to check whether a system update is available. When an update is available, Home Menu sets some state flags, which likely indicate that the "Install system update" dialog should be shown.

The system checks for updates every 24 hours, then downloads all updated titles if an update is available. This is the same as doing a system update via System Settings, except that the update installation is not finalized until Home Menu uses the NIMU:FinishTitlesInstall command. It is possible to erase this update data by entering the Recovery Mode.

## Anti Time-Travel
Many commercial games (such as Tomodachi Life, all Pokémon games, etc.) are capable of telling whether the clock was adjusted while they weren't running, even for realistic progress of time (new setting in the future from last save). This is achieved through a peculiarity in the implementation of the real time clock.

- The hardware RTC can count between (at least) 2001-1-1 and 2050-12-31.
- When the time is normally set, the console saves to the Config Savegame the number of seconds of difference between the actual time and the RTC value.
- This also explains the apparently random setting of the date after removing the battery, and why adjusting the clock in multiboot scenarios often results in incorrect values in other OS instances.
- Most likely, software disturbed by clock adjustments saves the raw RTC value and, on load, checks whether it has advanced. CONFIG can directly adjust the hardware clock, thus avoiding associated problems.

## System Update CFA
The system update CFA contains the below files in the RomFS. This CFA is stored in the NCSD system-update partition (partition 7); the data from this CFA RomFS can also be transferred for Download Play when the client needs updated.

### cup_list
Same format as the CVer cup_list; this system-update CFA cup_list contains the titleIDs for all of the titles stored in this RomFS.

### `<titleID>.cia`
The CIA for each system-update title. For retail gamecards these CIAs are generated from the titles available on CDN at the time the NCSD image was finalized. The latest version (at the time of CFA generation) of every system title from CDN is stored here, excluding titles with the title-versions for 1.0.0-0.

### New3DS
New3DS system-update partitions are located at partition 6 in gamecards. The RomFS contains a "SNAKE" directory; the contents of that directory have the same structure as the Old3DS sysupdate CFA RomFS.

## GFAC
GFAC files are archive files.

### Header

| Offset | Size | Type | Description |
|---|---|---|---|
| `0x00` | 4 | char[4] | Magic Word 'GFAC' |
| `0x04` | 4 | uint32 | Version? |
| `0x08` | 4 | uint32 | Always 1 |
| `0x0C` | 4 | uint32 | Absolute offset of file table |
| `0x10` | 4 | uint32 | Size of file table |
| `0x14` | 4 | uint32 | Absolute offset of file data |
| `0x18` | 4 | uint32 | Size of file data |
| `0x1C` | 16 | Padding/Unknown |  |

### File Table

| Offset | Size | Type | Description |
|---|---|---|---|
| `0x00` | 4 | uint32 | Entry count / Number of files |
| Entry |  |  |  |
| 4 | uint32 | CRC-32 ? |  |
| 4 | uint32 | Absolute offset of file name; Last offset has MSB set to 1 |  |
| 4 | uint32 | file size |  |
| 4 | uint32 | file offset |  |

The file offset refers to the raw file data. If a container like GFCP is used the data has to be decompressed and must replace the whole container.

## GFCP
GFCP is a container for compression.

### Header

| Offset | Size | Type | Description |
|---|---|---|---|
| `0x00` | 4 | char[4] | Magic Word 'GFCP' |
| `0x04` | 4 | uint32 | Always 1 |
| `0x08` | 4 | uint32 | Compression type/algorithm which was used to compress the data |
| `0x0C` | 4 | uint32 | Raw/Uncompressed data size |
| `0x10` | 4 | uint32 | Compressed data size |

The remaining data is the compressed data. It should have the same size as stated in the Compressed data size field of the header.

### Algorithms

| ID | Algorithm |
|---|---|
| 1 | byte pair encoding |
| 2 | LZ77 |
| 3 | LZ77 Version 0x10 but without header |

## NVer

### version.bin
This 8-byte file mainly contains the system revision number, for the version number displayed by System Settings. The rest of the data used for the system version is contained in CVer.

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x1` | Reserved |
| `0x1` | `0x1` | Reserved |
| `0x2` | `0x1` | Revision version number, after the '-' |
| `0x3` | `0x1` | Reserved |
| `0x4` | `0x1` | ASCII character for the system version region |
| `0x5` | `0x3` | Reserved |

## Recovery Mode
The recovery mode (also known as Safe Mode Boot) can be accessed when turning on the Nintendo 3DS while holding A+R+L+Up (DPad). This menu is made to update your Nintendo 3DS through internet, if an update previously failed. However, it is possible to use this menu to delete the nagging update message if the console downloaded an update while in sleep mode. It is believed that this menu simply erases all update data, as it should normally be accessed when the update files are corrupted.

## Fangate updater
This CFA with titleID `0004001B00019002` was added with 9.3.0-21. It contains "fangate_updater.bin" in the RomFS.

### fangate_updater.bin
This is the firmware for the Old3DS NFC peripheral, which communicates with the 3DS via IR. The code here is ARM, mostly(?) in thumb.