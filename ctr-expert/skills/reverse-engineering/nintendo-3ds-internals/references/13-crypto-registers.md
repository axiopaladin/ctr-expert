# 3DS Crypto Registers

## PDN Registers

Register table (power/clock domain control):

| Old3DS | Name | Address | Width | Used by |
|---|---|---|---|---|
| Yes | PDN_SLEEP_CNT | `0x10141000` | 2 | Kernel11 |
| Yes | PDN_WAKE_ENABLE | `0x10141008` | 4 | PTM Services, PDN Services |
| Yes | PDN_WAKE_REASON | `0x1014100C` | 4 | PTM Services, TwlBg, PDN Services |
| Yes | LGY_MODE | `0x10141100` | 2 | TwlProcess9, TwlBg |
| Yes | LGY_SLEEP_CNT | `0x10141104` | 2 | TwlBg |
| Yes | LGY_IRQ_ENABLE | `0x10141108` | 2 | TwlBg |
| Yes | LGY_PAD_CNT | `0x1014110A` | 2 | TwlBg |
| Yes | LGY_HIDEMU_MASK | `0x10141110` | 2 | TwlBg |
| Yes | LGY_HIDEMU_PAD | `0x10141112` | 2 | TwlBg |
| Yes | LGY_GPIOEMU_MASK | `0x10141114` | 2 | Codec Services, TwlBg |
| Yes | LGY_GPIOEMU_DATA | `0x10141116` | 2 | Codec Services, TwlBg |
| Yes | LGY_CARDDETECTEMU_MASK | `0x10141118` | 1 | TwlBg |
| Yes | LGY_CARDDETECTEMU_DATA | `0x10141119` | 1 | TwlBg |
| Yes | LGY_? | `0x10141120` | 1 | TwlBg |
| Yes | PDN_GPU_CNT | `0x10141200` | 4 | Boot11, Kernel11, PDN Services, TwlBg |
| Yes | PDN_VRAM_CNT | `0x10141204` | 1 | Boot11, Kernel11, TwlBg |
| Yes | PDN_LCD_CNT | `0x10141208` | 1 | Boot11 |
| Yes | PDN_FCRAM_CNT | `0x10141210` | 2 | Kernel11, TwlBg |
| Yes | PDN_I2S_CNT | `0x10141220` | 1 | Boot11, TwlBg, PDN Services |
| Yes | PDN_CAMERA_CNT | `0x10141224` | 1 | PDN Services |
| Yes | PDN_DSP_CNT | `0x10141230` | 1 | Process9, PDN Services |
| No | PDN_MVD_CNT | `0x10141240` | 1 | (unused) |
| No | PDN_LGR_SOCMODE | `0x10141300` | 2 | NewKernel11 |
| No | PDN_LGR_CNT | `0x10141304` | 2 | NewKernel11 |
| No | PDN_LGR_CPU_CNT<0-3> | `0x10141310` | 1*4 | NewKernel11 |

### Sleep registers

- **PDN_SLEEP_CNT**: bit 0 = 1 enters sleep mode; bits 2-14 unused; bit 15 = 1 VRAM powered down. Kernel11 powers down VRAM (power-down vs self-refresh unclear) by first disabling the 8 banks via GX register `0x10400030`, then disabling the GPU clock via PDN_GPU_CNT bit 16, then writing and polling this register.
- **PDN_WAKE_ENABLE**: OR list of wake triggers that wake the console from sleep and raise IRQ `0x58`. Bit 1 = HID_PAD_CNT, bit 3 = shell opened, bit 4 = headphones not plugged in, bit 8 = WiFi (?), bit 19 = shell GPIO (?), bit 26 = MCU interrupt, bit 30 = touch screen pressed, bit 31 = CTR gamecard inserted/removed. List in progress.
- **PDN_WAKE_REASON**: same layout as PDN_WAKE_ENABLE; OR list of wake triggers that actually woke the console. Write 1 to acknowledge, 0 to clear (?) per bit.

### Legacy (LGY) registers

- **LGY_MODE**: bits 0-1 read-only legacy mode set on reg `0x10018000`; bits 2-14 unused; bit 15 = 1 enables legacy mode. To boot DSi/GBA mode: set reg `0x10018000` to the desired mode, setup LgyFb, then disable FCRAM by clearing bit 0 in reg `0x10201000`, writing 0 then 1 to PDN_FCRAM_CNT and waiting for bit 2 to clear. The last TWL_FIRM Process9 poke before switching to TWL-mode is writing `0x8000` to this register; Process9 waits for ARM7 to change the value, and runs from ITCM (ARM9 physical memory is remapped on TWL-mode switch).
- **LGY_SLEEP_CNT**: bit 0 = write 1 to wakeup GBA mode; bit 1 = sleep state/ack (set when GBA mode entered sleep, write 1 to ack); bit 2 = ?; bits 3-14 unused; bit 15 = 1 IRQ enable (IRQ `0x59`). When a GBA game enters sleep with bit 15 = 1, IRQ `0x59` fires and bit 1 is set; bit 1 must be acked/written together with bit 0, otherwise GBA mode wakes early sometimes.
- **LGY_IRQ_ENABLE**: Arm11 interrupt enable bits for legacy interrupts, same bit layout as the GPIOEMU regs.
- **LGY_PAD_CNT**: also named "KEYCNT" in DS(i)/GBA docs; copied to HID_PAD_CNT when GBA mode enters sleep.
- **LGY_HIDEMU_MASK**: set bits use values from LGY_HIDEMU_PAD instead of hardware HID_PAD. Set to `0x1FFF` (all buttons + debug key) with LGY_HIDEMU_PAD = 0 while the "Close this software and return to HOME Menu?" dialog is shown, so button presses don't propagate to the DS/GBA CPU.
- **LGY_HIDEMU_PAD**: like HID_PAD, but values only replace HID_PAD seen by the DS/GBA CPU for mask bits that are set.
- **LGY_GPIOEMU_MASK / LGY_GPIOEMU_DATA**: set bits read from LGY_GPIOEMU_DATA (override); used to trigger things like the TWL MCU interrupt in TWL mode.
- **LGY_CARDDETECTEMU_MASK / LGY_CARDDETECTEMU_DATA**: set bits read from LGY_CARDDETECTEMU_DATA (override); bit 0 signals cartridge removal.

### Clock and reset registers

- **PDN_GPU_CNT**: bit 0 = GPU main block + VRAM + LCD reset (0 = reset); bit 1 = PSC block reset?; bit 2 = Geoshader block reset?; bit 3 = Rasterization block reset?; bit 4 = PPF block reset; bit 5 = PDC block reset?; bit 6 = PDC related reset (all 0 = reset); bits 7-15 unused; bit 16 = clock enable for all blocks, VRAM and LCD. PDN uses a 12 ARM11 cycle delay to deassert reset.
- **PDN_VRAM_CNT**: bit 0 = clock enable/disable. Seems unimplemented on released models; used in tandem with PDN_GPU_CNT.bit16 in Boot11 screeninit, while Kernel11 only uses PDN_GPU_CNT.bit16 to power off VRAM before sleep.
- **PDN_LCD_CNT**: bit 0 = clock enable/disable. Seems unimplemented on released models; only used in Boot11, since PDN_GPU_CNT.bit16 also drives the LCD clock.
- **PDN_FCRAM_CNT**: bit 0 = reset (0 = reset); bit 1 = clock enable/disable; bit 2 = acknowledge clock request (set/unset when toggling bit 1). Twl-/AgbBg use it to disable FCRAM for the GBA rom (GBA mode) or DSi main RAM (DSi mode); AgbBg clears bit 0 in reg `0x10201000` before touching it. Kernel11 puts FCRAM in self-refresh (clock disable) before sleep.
- **PDN_I2S_CNT**: bit 0 = I2S1 clock (maybe?) enable; bit 1 = I2S2 clock enable. I2S1 clock enable bit seems unimplemented (maybe DSP clock enable drives it?).
- **PDN_CAMERA_CNT**: bit 0 = clock enable/disable.
- **PDN_DSP_CNT**: bit 0 = reset (0 = reset); bit 1 = clock enable/disable. PDN services holds reset for `0x30` Arm11 cycles.
- **PDN_MVD_CNT**: bit 0 = reset (0 = reset). Unused by software but has a clear hardware effect; reset value is 1 (out-of-reset at boot).

### N3DS SoC (LGR) registers

- **PDN_LGR_SOCMODE** (New3DS-only; reads all-zeros on Old3DS): bits 0-2 = SoC mode — `0` = CTR+256MHz (Old3DS), `1` = LGR2+256MHz, `2` = LGR1+256MHz, `3` = LGR1+536MHz, `5` = LGR2+804MHz. LGR1/LGR2 modes enable the New 3DS FCRAM extension and are needed for N3DS-only devices. LGR1 = N3DS prototype, 4 cores (originally 2), no L2C; LGR2 = retail N3DS, 4 cores, has L2C. Bit 15 = interrupt status (read) / clear (write). All powered-on cores must be (and remain) in WFI state to trigger a mode switch. Kernel suggests LGR1-but-not-LGR2 devices had only 2 cores; all cores (readable from MPCORE SCU registers) are usable in LGR1 mode. On firmlaunch the kernel sets the mode to O3DS. `svcKernelSetState` type 10 (New3DS-only) uses this register, choosing the mode matching input Param0 bit 0 (1 = higher clock), using CFG11_SOCINFO to pick the best mode (always LGR2 on released New3DS).
- **PDN_LGR_CNT**: bit 0 = enables the N3DS extramem block; bit 8 = enables the L2C block (LGR2 only). Kernel11 sets this to `0x101` when CFG11_SOCINFO bit 2 (LGR2 supported) is set, otherwise 1.
- **PDN_LGR_CPU_CNT<0-3>**: bit 0 = power request (0 = off, 1 = on); bit 1 = handshake bit, must be set before powering on the core, meant to be cleared by software on the powered-on core to signal itself; bit 4 = power status (0 = off, 1 = on); bit 5 = core present? Only usable for core2/core3; cores 0/1 have a fixed, read-only value of `0x30`. On power-on switch the core to Normal Mode on the SCU; on power-off software must switch it to Powered Off mode on the SCU (otherwise it won't go off). The normal Arm11 bootrom hangs if cpuid >= 2, so NewKernel11 overlays the bootrom: set bit 0 in CFG11_BOOTROM_OVERLAY_CNT to enable and put the entrypoint in CFG11_BOOTROM_OVERLAY_VAL. The overlay overrides all instruction reads from physical `0xFFFF0000-0xFFFF1000` and `0x10000-0x11000` with `ldr pc, [pc, #(0x20 - 8)]`, and data reads from the same ranges to CFG11_BOOTROM_OVERLAY_VAL.

## AES Registers

Register table:

| Old3DS | Name | Address | Width | RW |
|---|---|---|---|---|
| Yes | AES_CNT | `0x10009000` | 4 | RW |
| Yes | AES_MACBLKCNT | `0x10009004` | 2 | W |
| Yes | AES_BLKCNT | `0x10009006` | 2 | W |
| Yes | AES_WRFIFO | `0x10009008` | 4 | W |
| Yes | AES_RDFIFO | `0x1000900C` | 4 | R |
| Yes | AES_KEYSEL | `0x10009010` | 1 | RW |
| Yes | AES_KEYCNT | `0x10009011` | 1 | RW |
| Yes | AES_CTR | `0x10009020` | 16 | W |
| Yes | AES_MAC | `0x10009030` | 16 | W |
| Yes | AES_KEY0 | `0x10009040` | 48 | W |
| Yes | AES_KEY1 | `0x10009070` | 48 | W |
| Yes | AES_KEY2 | `0x100090A0` | 48 | W |
| Yes | AES_KEY3 | `0x100090D0` | 48 | W |
| Yes | AES_KEYFIFO | `0x10009100` | 4 | W |
| Yes | AES_KEYXFIFO | `0x10009104` | 4 | W |
| Yes | AES_KEYYFIFO | `0x10009108` | 4 | W |

### AES_CNT bitfields

| Bit | Description |
|---|---|
| 4-0 | Write FIFO count (0-16) |
| 9-5 | Read FIFO count (0-16) |
| 10 | Flush write FIFO (1 = clear write FIFO) |
| 11 | Flush read FIFO (1 = clear read FIFO) |
| 12-13 | Write FIFO DMA size (`0`=16, `1`=12, `2`=8, `3`=4 words) |
| 14-15 | Read FIFO DMA size (`0`=4, `1`=8, `2`=12, `3`=16 words) |
| 18-16 | MAC size (encoding = (maclen-2)/2) |
| 19 | ? (MAC related) |
| 20 | MAC input control (0 = read MAC from FIFO, 1 = read from MAC register) |
| 21 | MAC status (0 = invalid, 1 = verified) |
| 22 | Output endianness (1 = big, 0 = little) |
| 23 | Input endianness (1 = big, 0 = little) |
| 24 | Output word order (1 = normal, 0 = reversed) |
| 25 | Input word order (1 = normal, 0 = reversed) |
| 26 | Update keyslot (selects the keyslot specified by AES_KEYSEL when set) |
| 29-27 | Mode (0=CCM decrypt, 1=CCM encrypt, 2=CTR, 3=CTR, 4=CBC decrypt, 5=CBC encrypt, 6=ECB decrypt, 7=ECB encrypt) |
| 30 | Interrupt enable (1 = enable) |
| 31 | Start (1 = enable/busy, 0 = idle) |

Behavior notes:
- With bit 31 set, AES_CNT is effectively locked against writes; if bit 26 is "set", keyslot selection is cued to be handled when bit 31 is cleared.
- Clearing bit 31 mid-crypto stops the engine once it finishes the current block.
- FIFO counts and MAC status are read-only (cannot be forced by writing).
- Changing input word order flushes the key/keyX/keyY FIFOs.

### Other AES registers

- **AES_MACEXTRABLKCNT**: `(CCM-MAC extra data length) >> 4`, the number of blocks of CCM-MAC extra data.
- **AES_BLKCNT**: `(Data length) >> 4`, the number of blocks to process.
- **AES_WRFIFO / AES_RDFIFO**: engine accepts up to 64 bytes input (16 32-bit words) and holds up to 64 bytes output (128 bytes total buffered). Input is written to WRFIFO, output read from RDFIFO; reading RDFIFO with no data available returns the last word that was there. Flushing either FIFO does not clear the buffers. Word order/endianness can change between reads/writes, but changing word order when writing WRFIFO can place a word outside the current block, leaving uninitialized data; endianness/word-order changes are not honored on RDFIFO reads when no more data is available.
- **AES_KEYCNT**: bits 5-0 = keyslot; bit 6 = hardware key-generator type (0 = 3DS, 1 = DSi); bit 7 = normally 1 when updating keys (0 = disable key FIFO flush, 1 = enable). Bit 6 only used when keyslots >= 4 are used; value 1 has the same effect as key-init with TWL keyslots. Bit 6 is only checked when a keyY was completely written (for updating the final normalkey via the key generator); changing bit 6 has no effect on the generated normalkey when written immediately after the last keyY word.
- **AES_CTR**: counter (CTR mode), nonce (CCM mode) or IV (CBC mode). Full 16 bytes for CBC/CTR; CCM nonce uses only the first 12 bytes. The engine auto-increments the counter up to max BLKCNT, after which it must be manually incremented and set again.
- **AES_MAC**: message authentication code for CCM mode.
- **AES_KEY0/1/2/3**: bytes 0-15 = normalkey, bytes 16-31 = KeyX, bytes 32-47 = KeyY.

## OTP Registers

Region `0x10012000-0x10012100` is used as persistent storage on SoC, and for passing the TWL console ID (`0x10012100-0x10012108`). Console-unique keys are derived from here. Access is disabled once the ARM9 writes `0x2` to REG_SYSPROT9. This is the console-unique data store (including CTCert etc.) that ends up in ITCM at `0x01FFB800`; after decryption the first `0x90` bytes of plaintext are copied to `0x01FFB800` if hash verification passes. On FIRM < 3.0.0-X the region was unprotected; since 3.0.0-X the region is disabled by Kernel9 after console-unique TWL keyinit by setting REG_SYSPROT9 bit 1 — but with New_3DS FIRM the ARM9 binary loader does it, which also uses the `0x10012000` region for New 3DS key generation. On dev units (UNITINFO != 0), ARM9 uses the first 8 bytes of `0x10012000` for the TWL Console ID. On retail, NATIVE_FIRM doesn't seem to use this region at all besides New3DS key generation in the ARM9 loader. Boot9 normally passes plaintext_otp+0x90 to the AES keyinit function; if hash verification fails it passes `0x10012000` (otp+0) instead.

### Sections

| Offset | Size | Description |
|---|---|---|
| 0x0 | 0x100 | Console-unique data encrypted with AES-CBC (normalkey and IV stored in Boot9; retail/devunit have separate normalkey+IV). Last `0x20` bytes of plaintext are a SHA256 hash over the first `0xE0` bytes. |
| 0x100 | 0x8 | Before writing REG_SYSPROT9 bit 1, ARM9 copies the 8-byte TWL Console ID here. Sets the registers at `0x4004D00` for ARM7. |

### Plaintext OTP layout

| Offset | Size | Description |
|---|---|---|
| 0x0 | 0x4 | Always `0xDEADB00F` |
| 0x4 | 0x4 | u32 DeviceId |
| 0x8 | 0x10 | Fall-back keyY for movable.sed keyY when movable.sed doesn't exist in NAND (first two words used on retail for console-unique TWL keydata/etc.); also used for "LocalFriendCodeSeed" etc. |
| 0x18 | 0x1 | OTP version |
| 0x19 | 0x1 | Dev-system indicator / CTCert issuer type: 0 = retail "Nintendo CA - G3_NintendoCTR2prod", non-zero = dev "Nintendo CA - G3_NintendoCTR2dev" |
| 0x1A | 0x6 | Manufacturing date (of the SoC?) — year, month, day, hour, minute, second (struct tm order); year encoded as year-1900 |
| 0x20 | 0x4 | CTCert expiry time as UNIX timestamp; big endian if OTP version < 5 |
| 0x24 | 0x20 | CTCert ECDSA privk |
| 0x44 | 0x3C | CTCert ECDSA signature (sect233r1?/SHA-256) |
| 0x80 | 0x10 | All-zero |
| 0x90 | 0x50 | Used by Boot9 for generating console-unique AES keyXs; due to a Boot9 bug, only the first `0x1C` bytes affect console-unique key generation (rest used for hashing, output overwritten unused). Buffer size passed to Boot9 keyinit is `0x70` (includes the OTP hash below). |
| 0xE0 | 0x20 | SHA256 hash over the previous 0xE0 bytes |

## RSA Registers

The RSA module is a hardware-accelerated modular exponentiation engine, optimized for RSA applications (behavior can be incoherent when RSA invariants are broken). Observed edge case: if 2 divides mod, output == 0.

Register table:

| Old3DS | Name | Address | Width |
|---|---|---|---|
| Yes | RSA_CNT | `0x1000B000` | 0x04 |
| Yes | RSA_? | `0x1000B0F0` | 0x04 |
| Yes | RSA_SLOT0 | `0x1000B100` | 0x10 |
| Yes | RSA_SLOT1 | `0x1000B110` | 0x10 |
| Yes | RSA_SLOT2 | `0x1000B120` | 0x10 |
| Yes | RSA_SLOT3 | `0x1000B130` | 0x10 |
| Yes | RSA_EXPFIFO | `0x1000B200` | 0x100 (handles u32 writes to any aligned position) |
| Yes | RSA_MOD | `0x1000B400` | 0x100 |
| Yes | RSA_TXT | `0x1000B800` | 0x100 |

### RSA_CNT

| Bit | Description |
|---|---|
| 0 | Start (1 = enable/busy, 0 = idle) |
| 1 | Interrupt enable (1 = enable) |
| 4-7 | Keyslot (bits 6-7 don't actually affect the keyslot) |
| 8 | Endianness (1 = little, 0 = big); affects RSA_EXPFIFO, RSA_MOD, RSA_TXT |
| 9 | Word order (1 = normal, 0 = reversed); affects RSA_MOD and RSA_TXT |

### RSA_SLOT layout

| Name | Offset | Width |
|---|---|---|
| RSA_SLOTCNT | 0x0 | 0x4 |
| RSA_SLOTSIZE | 0x4 | 0x4 |
| ? | 0x8 | 0x4 |
| ? | 0xC | 0x4 |

- **RSA_SLOTCNT**: bit 0 = key status (1 = key set, 0 = not set yet); bit 1 = key write-protect, RW (0 = unprotected, 1 = protected); bit 2 = key read-protect, RW (0 = unprotected, 1 = protected); bits 30-3 = ?; bit 31 = key slot protect (makes all other bits in this register read-only until reset). Before writing RSA_EXPFIFO/RSA_MOD, bit 0 should be cleared when bit 31 is already clear, otherwise the ARM9 hangs writing RSA_EXPFIFO.
- **RSA_SLOTSIZE**: RSA size for the slot in words; normally `0x40` for RSA-2048.
- **RSA_EXPFIFO**: the `0x100`-byte private or public exponent is written to this write-only FIFO.
- **RSA_MOD**: RSA key modulus for the selected keyslot; modulus must align with the end of the register area. Writing RSA_MOD does not change the exponent written with RSA_EXPFIFO — a Pohlig-Hellman-based attack can "read" RSA_EXPFIFO contents (see 3DS System Flaws).
- **RSA_TXT**: RSA signature written here (must be prepended with zeroes until a multiple of 8 bytes, and must align with the end of the register area); data read from here is the message. PKCS padding must be checked manually in software — hardware does raw RSA only.

### Keyslot usage

| Keyslot | Description |
|---|---|
| 0 | Arbitrary |
| 1 | CXI access desc (following the exheader) |
| 2-3 | Initialized by the ARM9 bootrom, but unused by any FIRM; unknown what the ARM9 bootrom uses them for, if anything |

## CRC-8-CCITT

CRC-8-CCITT is a fast error-detection algorithm: a standard CRC-8 with polynomial x⁸+x²+x+1.

Usage on the 3DS OS: error detection on ir:USER communications.

Implementation (public domain, as used by the 3DS): table-driven CRC-8 starting from `val = 0`; for each byte, `val = CRC_TABLE[val ^ *pos]`, then return `val`. The 256-entry lookup table begins `0x00, 0x07, 0x0E, 0x09, 0x1C, 0x1B, 0x12, 0x15, ...` and ends `... 0xE6, 0xE1, 0xE8, 0xEF, 0xFA, 0xFD, 0xF4, 0xF3` (standard CRC-8/CCITT table). Reference C implementation:

```c
uint8_t crc8ccitt(const void * data, size_t size) {
    uint8_t val = 0;
    uint8_t * pos = (uint8_t *) data;
    uint8_t * end = pos + size;
    while (pos < end) {
        val = CRC_TABLE[val ^ *pos];
        pos++;
    }
    return val;
}
```

## SHA Registers

Register table:

| Old3DS | Name | Address | Width | Used by |
|---|---|---|---|---|
| Yes | SHA_CNT | `0x1000A000` | 4 | Boot9, Process9 |
| Yes | SHA_BLKCNT | `0x1000A004` | 4 | Process9 |
| Yes | SHA_HASH | `0x1000A040` | 0x20 | Process9 |
| Yes | SHA_FIFO | `0x1000A080` | 0x40 | Boot9, Process9 |

### SHA_CNT bitfields

| Bit | Description |
|---|---|
| 0 | Start (1 = enable/busy, 0 = idle) |
| 1 | Final round (1 = enable/busy, 0 = normal) |
| 2 | Input DMA enable |
| 3 | Output endianness (0 = little, 1 = big) |
| 4-5 | Mode (0 = SHA256, 1 = SHA224, 2/3 = SHA1) |
| 6 | ? |
| 7 | ? |
| 8 | Clear FIFO? When set, the entire ARM9 hangs/crashes when reading SHA_INFIFO |
| 9 | Enable FIFO (1 = fifo, 0 = write-only) |
| 10 | Output DMA enable |
| 16 | ? |
| 17 | ? |

Bit 8 is used when boot9 chains eMMC reads with AES and SHA to load, decrypt and verify FIRM partitions.

### Other SHA registers

- **SHA_BLKCNT**: total size of data written to REG_SHA_IN; updated when performing hash-function final-round.
- **SHA_HASH**: SHA* hash after the final round, internal state during normal rounds; the internal state can also be written via this register.
- **SHA_FIFO**: data to be hashed must be written here; the offset written to doesn't matter.

## Seedminer

Seedminer is software by zoogie that lets you bruteforce your movable.sed.

https://github.com/zoogie/seedminer

## AES

#REDIRECT AES Registers

## SHA

#REDIRECT SHA Registers

## RSA

#REDIRECT RSA Registers