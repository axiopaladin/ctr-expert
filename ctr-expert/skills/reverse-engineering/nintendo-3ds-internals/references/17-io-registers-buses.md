# 3DS IO Registers and Buses

## I2C Registers

Three I2C buses, one register block each. Width in bytes.

| Bus | DATA | CNT | CNTEX | SCL | Notes |
|---|---|---|---|---|---|
| I2C1 | `0x10161000` | `0x10161001` | `0x10161002` (w2) | `0x10161004` (w2) | TWL I2C (MCU + Cameras); A9/A11, Boot11, TwlBg, I2C Services |
| I2C2 | `0x10144000` | `0x10144001` | `0x10144002` (w2) | `0x10144004` (w2) | 3DS I2C (MCU + Cameras + LCD); Boot11, Kernel11, TwlBg, I2C Services |
| I2C3 | `0x10148000` | `0x10148001` | `0x10148002` (w2) | `0x10148004` (w2) | 3DS I2C (Gyro + IR); TwlBg, I2C Services |

- **I2C_CNT** bits: `0` Stop (1=stop/last byte), `1` Start (1=start/first byte), `2` Pause (1=pause after error, with/after Stop), `4` Ack flag (0=error, 1=ok; for DataRead: W, DataWrite: R), `5` Data direction (0=write, 1=read), `6` Interrupt enable, `7` Start/busy (1=busy).
- **I2C_CNTEX**: bits `0-1` "?", set to `2` normally.
- **I2C_SCL**: bits `0-5` "?"; bits `8-12` "?", set to `5` normally.

### I2C device table

Device addresses are write addresses; for reading bit0 must be set, so the actual address is `>> 1`.

| ID | Bus | Write addr | I2C service | Device |
|---|---|---|---|---|
| 0 | 1 | `0x4a` | `i2c::MCU` | Power management? (same addr as DSi PM) |
| 1 | 1 | `0x7a` | `i2c::CAM` | Camera0? |
| 2 | 1 | `0x78` | `i2c::CAM` | Camera1? |
| 3 | 2 | `0x4a` | `i2c::MCU` | MCU |
| 4 | 2 | `0x78` | `i2c::CAM` | ? |
| 5 | 2 | `0x2c` | `i2c::LCD` | ? |
| 6 | 2 | `0x2e` | `i2c::LCD` | ? |
| 7 | 2 | `0x40` | `i2c::DEB` | ? |
| 8 | 2 | `0x44` | `i2c::DEB` | ? |
| 9 | 3 | `0xa6` | `i2c::HID` | Gyroscope (changed `0xA6`→`0xD6` in 8.0.0-18) |
| 10 | 3 | `0xd0` | `i2c::HID` | Gyroscope (old3DS) |
| 11 | 3 | `0xd2` | `i2c::HID` | Gyroscope (2DS, new3DSXL, new2DSXL) |
| 12 | 3 | `0xa4` | `i2c::HID` | DebugPad (modified Wii Classic Controller Pro) |
| 13 | 3 | `0x9a` | `i2c::IR` | IR |
| 14 | 3 | `0xa0` | `i2c::EEP` | HWCAL EEPROM (dev units with SHA256 HWCAL) |
| 15 | 2 | `0xee` | `i2c::NFC` | New3DS-only NFC |
| 16 | 1 | `0x40` | `i2c::QTM` | New3DS-only QTM |
| 17 | 3 | `0x54` | `i2c::IR` | New3DS HID via `ir:rst` since 8.0.0-18 |

### Device 3 (MCU) register map

Conventions: `s` = shared pool register (RAM at `0xFFBA4` + regnumber); `d` = dynamic (not in pool, may not retain value); multi-byte reads/writes to single-byte regs auto-increment the register ID (except multi-byte regs `0x29`, `0x2D`, `0x4F`, `0x61`, `0x60`).

Key registers (rw/ro/wo as noted):

| Reg | Type | Description |
|---|---|---|
| `0x00`-`0x01` | s ro | Version high/low |
| `0x02` | d rw | Event flags; bit0 RTC reset to defaults, bit1 watchdog reset, bit5 volume mode (0=8-step,1=32-step), bit6 NTR(0)/TWL(1) mode, bit7 uses NAND; writing masks/acks events; reset sets to `3` |
| `0x03`/`0x04` | ds rw | Top/bottom screen Vcom |
| `0x05`-`0x07` | s rw | MCU unlock sequence (danger zone) |
| `0x08` | s ro | Raw 3D slider position |
| `0x09` | s ro | Volume slider state `0x00`-`0x3F` |
| `0x0A` | s ro | Battery temperature (Celsius) |
| `0x0B`+`0x0C` | s ro | Battery % integer + fractional (~0.1% res); full = `MCU[0x0B] + MCU[0x0C]/256.0F` |
| `0x0D` | s ro | System voltage; Volts = `MCU[0x0D] * 5 / 256.0F` (load-side) |
| `0x0F` | s ro | Flags: bit1 ShellState, bit3 AdapterState, bit4 BatteryChargeState, bit5 bottom backlight on, bit6 top backlight on, bit7 LCD panel voltage on |
| `0x10`-`0x13` | s ro | Received interrupt bitmask (0 if none) |
| `0x15`-`0x17`, `0x1C`-`0x1F` | s rw | Unused free RAM |
| `0x18`-`0x1B` | s rw | Interrupt mask (0=enabled,1=disabled): bit0 power button press (27 ticks), bit1 power held (375 ticks), bit2 HOME press (5 ticks), bit3 HOME release, bit4 WiFi switch, bit5 shell close, bit6 shell open, bit7 fatal HW/watchdog, bit8 charger removed, bit9 charger plugged, bit10 RTC alarm, bit11 accel I2C done, bit12 HID update, bit13 battery % change (10/5/0%), bit14 stopped charging, bit15 started charging, bit22 volume slider change, bit24 GPU off, bit25 GPU on, bit26/27 bottom backlight off/on, bit28/29 top backlight off/on |
| `0x20` | d wo | Power control: bit0 power off, bit1 full reboot (discards CFG9_BOOTENV; asserts RESET1/RESET2/FCRAM_RESET), bit2 normal reboot (preserves CFG9_BOOTENV; asserts RESET2; FCRAM_RESET if NTR mode), bit3 FCRAM reset, bit4 sleep-mode signal (PTM); MCU waits 5ms, deasserts resets, re-inits after 100ms |
| `0x21` | d wo | TWL emulation event signals (POWER click, reset, power off, battery low/empty, volume click) |
| `0x22` | d wo | LCD boost control: bit0 panel voltage off, bit1 on, bit2/3 bottom backlight off/on, bit4/5 top backlight off/on (bits 4-5 no-op on 2DS) |
| `0x23` | d wo | Writing `0x72` (`'r'`) resets MCU (stubbed on retail) |
| `0x24` | s rw | Watchdog timer value; 0 disables; must be set before trigger |
| `0x27` | sd rw | Raw volume slider state |
| `0x28` | s rw | WiFi/Power LED brightness |
| `0x29` | sd(5) rw | Power mode indicator: `1`=blue default, `2`=sleep anim, `3`=power off, `4`=red LED, `5`=blue LED, `6`=flash red; other=automatic; next 4 bytes = red LED pattern (wo) |
| `0x2A`-`0x2C` | s rw | WiFi (4-bit), Camera (4-bit: 0/3/6-F off, 1 slow blink, 2 on, 3 "TWL", 4 flash once, 5 delay), 3D LED (4-bit) states |
| `0x2D` | 0x64 wo | Notification LED pattern data (write partial OK; reads return 0) |
| `0x2E` | s ro | Notification LED status (1 = new cycle started) |
| `0x30`-`0x37` | ds/s rw | RTC time, 7 BCD bytes: seconds, minutes, hours, week(unused), days, months, years; `0x37` = leap-year counter |
| `0x38`-`0x3C` | s rw | RTC alarm: minutes, hours, day, month, year |
| `0x3D`/`0x3E` | ds ro | RTC tick counter / ITMC; only reading `0x3D` updates in-RAM value |
| `0x3F` | d wo | bit0 asserts RESET1 (P0.0) without deasserting — kills SoC; bit1 RTC control prohibited bit + P12 output |
| `0x40` | s rw | Tilt sensor sampling mode (bits 0-1) |
| `0x45`-`0x4A` | s ro | Tilt sensor 3D rotation from 12-bit ADC, left-shifted 4 into 16-bit signed short |
| `0x4B` | s rw | Pedometer step count (current day) |
| `0x58`/`0x59` | s rw | DSP volume slider 0%/100% offsets (register-mapped ADC) |
| `0x5B`-`0x5F`, `0x62`-`0x7E`, `0x80`-`0xFF` | – | Nonexistent: writes no-op, reads yield `FF` (newer MCU_FIRM) |
| `0x60` | d rw | Free register bank index select (up to 200), used with `0x61`; bank contents include WirelessDisabled/SoftwareClosed/PowerOffInitiated flags, LCD data, Friend Code counter, UUID clock sequence, playtime data |
| `0x61` | d(200) rw | Free register bank data; N bytes access increments index by N |
| `0x7F` | d ro | Debug pointer table: byte0 console type, 1 PMIC vendor, 2 battery vendor, 3/4 MGIC version, 6 battery NTC, 9 system model, 0x0A red LED mode, 0x0B blue LED intensity, 0x0D-0x0F RGB LED, 0x11 WiFi LED brightness, 0x12 raw button states; MCU_FIRM major v1 size is 9 (reads past yield `AA`) |

### Devices 5 & 6 (I2CLCD display controllers)

- Shared regs (all controllers except ID `0x00`): `0x01` display enable (valid `0x11`: `0x00` off slow burn-in, `0x01` off fast, `0x10` on color used, `0x11` on High-Z); `0x40` read address (read returns address/data pairs, auto-increments); `0x54` checksum trigger (bit0 0→1); `0x55`/`0x56`/`0x60`/`0x61`/`0x62`/`0xFE` misc/checksum regs; `0xFF` controller ID: upper nibble manufacturer (`0x0` SHARP old I2CLCD old3DS, `0x1` JDI IPS, `0xC` SHARP new, `0xE` SHARP TFT 2DS), lower nibble likely revision/Johnson counter. Known IDs: `0xC7` (new3DS/XL, some old3DSXL), `0xC3` (older old3DSXL), `0xE1` (2DS LQ050B1LW10B; only I2CLCD responding on both addresses; split panel, bottom dominant), `0x10` (select new3DS IPS, e.g. LS035T7LE38P top / LS030Q7DW48P bottom), `0x00` no controller/dead.
- Controller `0x01` custom: `0x10` interface config (valid `0xF7`; bit0 invert, bit1 color remap, bit7 DS-style undriven/white screen), `0x11` image config (valid `0x7F`; bit0 H-flip, bit1 R-B swap), `0x1D`, `0x50` (top screen bit4 blanks display), `0x53` (bit0 kills controller until power cycle).
- Controller `0xC7`/`0xC3`: `0x02` factory protection (default `1`), `0x03` factory key 2 (`0xAA` unlocks), `0xAF` factory key (`0xAA`); factory regs `0x10` image control, `0x11` transform (flip/swap/interlace), `0x70`-`0xAB` RGB color curves. Unlocking `0x03` glitches standard controls.
- Controller `0xE1`: split-panel variants of `0x10`/`0x11`, analog curves top (`0x70`-`0x83`) / bottom (`0x84`-`0x97`).
- Controller `0x10` (JDI IPS): `0xAF` unlocks factory regs `0x41`-`0x4F`, `0x58`-`0x5F`, `0x67`-`0x6F`, `0xD0`-`0xEF`; `0x03` unlocks `0x04`-`0x0F`; driving curves `0x70`-`0xCF`. Warning: unlocked factory mode overshadows standard regs.

### Devices 10/11 (gyroscopes), 12 (DebugPad), 13 (IR), 14 (EEP), 15 (NFC), 17

- Devices 10/11: see datasheet linked on the Hardware page.
- Device 12 (DebugPad): register `0x0`, width `21` = DebugPad state; Wii Classic Controller Pro with encrypted device type `0xF0` instead of `0xFD`; HID shared-memory report format applies.
- Device 13 (IR UART): raw I2C addr bit layout — bit0 unused, bits 2:1 channel, bits 6:3 internal UART register, bit7 unused on I2C (SPI read/write). Registers: `0x0` RHR/THR (width `0x40`), `0x8` IER, `0x10` FCR/IIR, `0x18` LCR, `0x20` MCR, `0x28` LSR, `0x30` MSR/TCR, `0x38` SPR/TLR, `0x40` TXLVL, `0x48` RXLVL, `0x50` IODir, `0x58` IOState, `0x60` IoIntEna, `0x68` reserved, `0x70` IOControl, `0x78` EFCR (all width 1).
- Device 14 (HWCAL EEPROM): Cfg-module loads CCAL (`nandro:/sys/HWCAL0.dat`/`HWCAL1.dat`) from I2C instead of NAND when a state flag is nonzero; HMAC/hash verification skipped.
- Device 15 (New3DS NFC): no registers; accessed via WriteDeviceRaw/ReadDeviceRaw. Header: offset `0x0` normally `0x10`, `0x1` cmd source/dest, `0x2` CmdID, `0x3` payload size; then payload. NFC-tag commands use Cmd[1]=`0x0`, CmdID=`0x0`. Startup returns part-number string (e.g. `Dec 22 201214:53:50` `20791B5`). Command `0x2E`/CmdID `0x2F` uploads firmware chunks.
- Device 17 (stub): New3DS ZL/ZR/C-stick; no registers — after writing address read bytes: offset `0x0` fixed `0x80`, `0x1` buttons (ZL=`0x4`, ZR=`0x2`).

## IO Registers

Overview of physical IO regions (Old3DS column: present on old3DS):

| Old3DS | Bus | Category | Physaddr | Used by | Notes |
|---|---|---|---|---|---|
| Yes | A9 | CONFIG9 | `0x10000000` | Boot9, Process9 | |
| Yes | A9 | IRQ | `0x10001000` | Boot9, Process9, Kernel9 | ARM9 interrupt masking |
| Yes | A9 | NDMA | `0x10002000` | Boot9, Process9 | AHB DMA engine |
| Yes | A9 | TIMER | `0x10003000` | Boot9, Process9 | |
| Yes | A9 | CTRCARD | `0x10004000` / `0x10005000` | Process9 | |
| Yes | A9 | EMMC | `0x10006000` / `0x10007000` | Boot9, Process9, NewKernel9Loader | SDIO controllers 1 and 3; 3 normally mapped to ARM11 |
| Yes | A9 | PXI | `0x10008000` | Boot9, Process9 | |
| Yes | A9 | AES | `0x10009000` | Boot9, Process9, NewKernel9Loader | |
| Yes | A9 | SHA | `0x1000A000` | Boot9, Process9, NewKernel9Loader | |
| Yes | A9 | RSA | `0x1000B000` | Boot9, Process9 | |
| Yes | A9 | XDMA | `0x1000C000` | Boot9, Kernel9 | CoreLink DMA-330 r0p0, two channels, 32-bit bus |
| Yes | A9 | SPICARD | `0x1000D800` | Process9 | |
| Yes | A9 | CONFIG | `0x10010000` | Process9 | |
| Yes | A9 | PRNG | `0x10011000` | Boot9, Process9 | RNG entropy source |
| Yes | A9 | OTP | `0x10012000` | Boot9, Kernel9, NewKernel9Loader | Top secret |
| Yes | A9 | ARM7 | `0x10018000` | TwlProcess9 | Setup ARM7 for AGB/TWL |
| Yes | A11/A9 | TMIO SDIO ctrl 3 | `0x10100000` | (NWM references, no access) | |
| Yes | A11/A9 | HASH | `0x10101000` | Filesystem services | Like SHA; FIFO at `0x10301000` |
| Yes | A11/A9 | Y2R | `0x10102000` | Camera services | |
| Yes | A11/A9 | CSND | `0x10103000` | TwlBg, Codec/CSND/DSP services | Sound hardware |
| Yes | A11/A9 | LgyFb bottom/top | `0x10110000` / `0x10111000` | TwlBg | Legacy framebuffer + upscale filter |
| Yes | A11/A9 | Camera | `0x10120000`, `0x10121000` | Camera services | Mirror? |
| Yes | A11/A9 | WIFI | `0x10122000` | NWM services | WIFI SDIO bus |
| Yes | A11/A9 | ? | `0x10123000` | NWM services | WIFI? |
| No | A11/A9 | MVD | `0x10130000`-`0x10132000` | MVD services | |
| Yes | A11/A9 | CONFIG11 | `0x10140000` | Process9, Boot11, Kernel11, TwlBg, DSP/SPI/NWM (≤11.4.X) | System config |
| Yes | A11/A9 | PDN | `0x10141000` | Process9, Boot11, Kernel11, TwlBg, Codec/NWM/SPI/PDN services | Power management |
| Yes | A11/A9 | SPI | `0x10142000`, `0x10143000` | TwlBg, SPI services, dmnt | Debugger-related? |
| Yes | A11/A9 | I2C | `0x10144000` | Boot11, Kernel11, TwlBg, I2C services | MCU + Cameras + LCD |
| Yes | A11/A9 | I2S | `0x10145000` | TwlBg, AgbBg, Codec | Sound I/O |
| Yes | A11/A9 | HID | `0x10146000` | Boot9/11, Kernel11, TwlBg, HID, dlp | See PAD |
| Yes | A11/A9 | GPIO | `0x10147000` | Boot11, TwlBg, GPIO, DSP v0 | |
| Yes | A11/A9 | I2C | `0x10148000` | TwlBg, I2C services | Gyro + IR |
| Yes | A11/A9 | SPI | `0x10160000` | Boot9, TwlBg, SPI services | |
| Yes | A11/A9 | I2C | `0x10161000` | Boot11, TwlBg, I2C services | TWL I2C (MCU + Cameras) |
| Yes | A11/A9 | MIC | `0x10162000` | MIC services | |
| Yes | A11/A9 | PXI | `0x10163000` | Boot11, Kernel11, TwlBg, PXI services | |
| Yes | A11/A9 | NTRCARD | `0x10164000` | Boot9, Process9 | |
| Yes | A11/A9 | MP (NTR WIFI) | `0x10165000`, `0x10170000`-`0x10180000` | MP services | NTR WIFI regs/RAM/mirrors, WS1 region `0x10178000`-`0x10180000` |
| Yes | A11 | CDMA | `0x10200000` | Boot11, Kernel11 | DMA-330 r0p0, 8 channels; bootrom-only on New3DS |
| Yes | A11 | FCRAM config | `0x10201000` | TwlBg, Kernel11 (dead) | |
| Yes | A11 | LCD | `0x10202000` | TwlBg, Kernel11, GSP | |
| Yes | A11 | DSP | `0x10203000` | DSP services | See "DSi XpertTeak" in no$gba |
| No | A11 | CDMA | `0x10206000` | NewKernel11 | DMA-330 r1p2, 8 channels; actual New3DS ARM11 kernel DMA |
| No | A11 | MVD | `0x10207000` | MVD services | New3DS only? |
| Yes | A11 | AXI | `0x1020F000` | TwlBg, GSP | CoreLink NIC-301 r1p2 |
| Yes | A11 | AHB/AXI FIFOs | `0x10300000`-`0x10340000` | — | FIFOs for `0x10100000`-`0x10140000` devices (HASH FIFO `0x10301000`, LgyFb scaler `0x10310000` top / `0x10311000` bot); needed for DMA |
| Yes | A11 | GPU | `0x10400000` | Boot11, Kernel11, GSP | |

Bus access rules:

- Registers at `0x10200000` and above are not accessible from ARM9 (incl. all LCD/GPU registers).
- Registers below `0x10100000` are not accessible from the ARM11 bus.
- ARM11 kernel virtual mappings vary per build; for ARM11 user mode: `physaddr = virtaddr - 0x1EC00000 + 0x10100000`.

## CONFIG9 Registers

ARM9 config block, base `0x10000000` (A9 bus).

| Name | Address | Width | Used by |
|---|---|---|---|
| CFG9_SYSPROT9 | `0x10000000` | 1 | Boot9 |
| CFG9_SYSPROT11 | `0x10000001` | 1 | Boot9 |
| CFG9_RST11 | `0x10000002` | 1 | Boot9 |
| CFG9_DEBUGCTL | `0x10000004` | 4 | |
| CFG9_XDMA_CNT | `0x10000008` | 1 | Boot9, Process9, TwlProcess9 |
| CFG9_CARDCTL | `0x1000000C` | 2 | Process9 |
| CFG9_CARDSTATUS | `0x10000010` | 1 | Process9 |
| CFG9_CARDCYCLES0 | `0x10000012` | 2 | Boot9, Process9 |
| CFG9_CARDCYCLES1 | `0x10000014` | 2 | Boot9, Process9 |
| CFG9_SDMMCCTL | `0x10000020` | 2 | Process9 |
| ? | `0x10000100` | 2 | |
| CFG9_EXTMEMCNT9 | `0x10000200` | 1 | NewKernel9 (New3DS only) |
| CFG9_MPCORECFG | `0x10000FFC` | 4 | |
| CFG9_BOOTENV | `0x10010000` | 4 | |
| CFG9_UNITINFO | `0x10010010` | 1 | Process9 |
| CFG9_TWLUNITINFO | `0x10010014` | 1 | Process9 |

- **CFG9_SYSPROT9** (write-once bits): bit0 disables ARM9 bootrom (+`0x8000`) and enables FCRAM access — cannot clear to 0; bit1 disables OTP area — cannot clear. Old3DS: NATIVE_FIRM reads it to check if TWL console-unique keys were initialized from OTP, then sets bit1. New3DS: Kernel9 loader does this and generates the NATIVE_FIRM decryption key; final keyslot is preserved for reuse at non-reset launches.
- **CFG9_SYSPROT11**: bit0 same as above for ARM11 bootrom; bits 31-1 unused.
- **CFG9_RST11**: bit0 presumably takes ARM11 out of reset; cannot be set to 1 once cleared.
- **CFG9_XDMA_CNT** (XDMA device enables; write 1=enable): bit0 SDIO ctrl 1 (eMMC/SD, ID 2), bit1 SDIO ctrl 3 (ID 3), bit2 AES input FIFO (ID 4), bit3 AES output FIFO (ID 5). Always enabled: CTRCARD (IDs 0,1), NTRCARD (ID 8), SHA (ID 6 infifo, 7 outfifo).
- **CFG9_CARDCTL**: bits 1-0 gamecard controller select (0=NTRCARD, 1=?, 2=CTRCARD0, 3=CTRCARD1 → activates `0x10164000`, `0x10004000`, `0x10005000`); bit8 = 1 switches to SPICARD interface (savegames).
- **CFG9_CARDSTATUS**: bit0 slot empty (0=inserted, 1=empty); bits 3-2 slot power (0=off, 1=prepare regulator, 2=enable output, 3=request power down; power bits reset to 0 after some time in state 3).
- **CFG9_SDMMCCTL**: bit0 ctrl 1/3 port 0 power (SD, 1=off), bit1 ctrl 1 port 1 (eMMC, 1=off), bit2 ctrl 2 port 0 (WiFi SDIO, 1=off), bit3 ctrl 3 port 1? (set at cold boot), bit6 WiFi port pull-up? (cold boot), bit8 ctrl 3 mapping (0=ARM9 `0x10007000`, 1=ARM11 `0x10100000`), bit9 SD controller select (0=`0x10007000`/`0x10100000`, 1=`0x10006000`). SD card on ARM11: set bit8, clear bit9.
- **CFG9_EXTMEMCNT9** (New3DS only): bit0 hide extended ARM9 memory (0=hidden, 1=shown).
- **CFG9_MPCORECFG**: identical to PDN_MPCORE_CFG.
- **CFG9_BOOTENV**: identifies previously running FIRM; kept across MCU reboot; cold-boot initial `0`; NATIVE_FIRM writes `1` on shutdown/FIRM launch; LGY FIRM writes `3` for TWL titles, `7` for AGB titles. NATIVE_FIRM launches titles only if nonzero; saves AGB_FIRM savegame to SD only if `7`.
- **CFG9_UNITINFO**: `0` retail, nonzero dev/debug. **CFG9_TWLUNITINFO**: ARM9 copies REG_UNITINFO here during TWL key init; used by TWL_FIRM Process9.

## CONFIG11 Registers

ARM11 system config, base `0x10140000`.

| Name | Address | Width | Used by |
|---|---|---|---|
| CFG11_SHAREDWRAM_32K_CODE<0-7> | `0x10140000` | 1*8 | Boot11, Process9, DSP |
| CFG11_SHAREDWRAM_32K_DATA<0-7> | `0x10140008` | 1*8 | Boot11, Process9, DSP |
| CFG11_NULLPAGE_CNT | `0x10140100` | 4 | |
| CFG11_FIQ_MASK | `0x10140104` | 1 | Kernel11 |
| Debug-related bitfield (`0b1100` N3DS / `0b0000` O3DS) | `0x10140105` | 1 | |
| CFG_CDMA_CNT | `0x1014010C` | 2 | TwlBg |
| CFG11_GPUPROT | `0x10140140` | 4 | Kernel11 |
| CFG11_WIFICNT | `0x10140180` | 1 | TwlBg, NWM |
| CFG11_SPI_CNT | `0x101401C0` | 2 | SPI services, TwlBg |
| ? | `0x10140200` | 4 | |
| CFG11_GPU_N3DS_CNT | `0x10140400` | 1 | NewKernel11 |
| CFG11_CDMA_PERIPHERALS | `0x10140410` | 4 | NewKernel11 |
| CFG11_BOOTROM_OVERLAY_CNT | `0x10140420` | 1 | NewKernel11 |
| CFG11_BOOTROM_OVERLAY_VAL | `0x10140424` | 4 | NewKernel11 |
| ? | `0x10140428` | 4 | |
| CFG11_SOCINFO | `0x10140FFC` | 2 | Boot11, Kernel11 |

- **SHAREDWRAM_32K_CODE/DATA**: map 32K shared-WRAM chunks for DSP. Bits 0-1 master (0=ARM9?, 1=ARM11?, 2/3=DSP code/data), bits 2-4 slot offset 0..7 (address LSB in 32K units), bits 5-6 unused (0), bit7 enable.
- **CFG11_NULLPAGE_CNT**: bit0 traps all data accesses to physmem `0x0000`-`0x1000`; bit16 unknown; reset value `0x10000`.
- **CFG11_FIQ_MASK**: bit N masks FIQ on core N?; reset value `0xF`.
- **CFG_CDMA_CNT**: bit0 enable Mic DMA (CDMA 0x00), bit1 NTRCARD DMA on ARM11 (CDMA 0x01), bits 2-4 ?, bit5 WiFi (enabled at kernel init since 11.4).
- **CFG11_SPI_CNT**: bit=0 → use DS SPI registers; bit=1 → use 3DS SPI registers. Bit0 enables `0x10160800`, bit1 `0x10142800`, bit2 `0x10143800`.
- **CFG11_GPU_N3DS_CNT**: bit0 enable N3DS mode (extra N3DS FCRAM banks); bit1 texture-related (glitches when disabled).
- **CFG11_CDMA_PERIPHERALS**: bits 0-17 CDMA peripheral 0x00-0x11 data request target (0=old CDMA, 1=new CDMA); bits 18-31 unused.
- **CFG11_BOOTROM_OVERLAY_CNT**: bit0 enables bootrom overlay; **_VAL** is the 32-bit value overlaid on bootrom data reads (see PDN_LGR_CPU_CNT<0-3>).
- **CFG11_SOCINFO** (ro): max mode-switching capability. Bit0 CTR (1 on all 3DSes), bit1 LGR1 (N3DS prototype: originally 2 cores, 2x clock, up to 535MHz, no L2C), bit2 LGR2 (retail N3DS: 4 cores, 3x clock, up to 804MHz, has L2C).
- **CFG11_GPUPROT**: bits 3-0 old FCRAM DMA cutoff (protects `0x28000000`-`0x800000*x` to end of FCRAM; first `0x800000` bytes unprotectable), bits 7-4 new FCRAM cutoff (`0x30000000`-`0x800000*x`; with old cutoff nonzero, first `0x800000` bytes of new FCRAM protected), bit8 AXIWRAM protection (0=accessible), bits 10-9 QTM DMA cutoff (`0x1F400000`-`0x100000*x`), bits 31-11 zero. Cold boot: `0` (GPU sees all FCRAM/AXIWRAM/QTM-mem). Used with SVC `0x59` (v11.3).
- **CFG11_WIFICNT**: bit0 enable wifi subsystem.

## GPIO Registers

| Name | Address | Width |
|---|---|---|
| GPIO1_DATA | `0x10147000` | 1 |
| GPIO2_DATA | `0x10147010` | 1 |
| GPIO2_DIR | `0x10147011` | 1 |
| GPIO2_INTCFG | `0x10147012` | 1 |
| GPIO2_INTEN | `0x10147013` | 1 |
| GPIO2_DATA2 | `0x10147014` | 2 |
| GPIO3_DATA | `0x10147020` | 2 |
| GPIO3_DIR | `0x10147022` | 2 |
| GPIO3_INTCFG | `0x10147024` | 2 |
| GPIO3_INTEN | `0x10147026` | 2 |
| GPIO3_DATA2 | `0x10147028` | 2 |

- GPIOn_DATA: pin values, one bit per pin. DIR: 0=input, 1=output. INTCFG: 0=falling edge, 1=rising edge. INTEN: 0=disabled, 1=enabled. DATA2: extra non-configurable pins, no IRQ. Only GPIO2/GPIO3 interrupts are configurable; configure active-low pins as falling edge; never enable interrupts on outputs.
- GPIO Services bitmask order: bit0 debug button? (active-low); bit1 IRQ `0x63` falling — touch screen (0=pressed); bit2 IRQ `0x60` falling / `0x62` rising — shell closed; bit0 IRQ `0x64` headphones inserted; bit1 IRQ `0x66` TWL depop circuit? (active-low); DATA2.0 WiFi mode/freq select (0=CTR, 1=MP/DS WiFi); GPIO3 bit0 IRQ `0x68` C-stick int; bit1 `0x69` IrDA int (active-low); bit2 `0x6A` gyro int; bit3 `0x6B` C-stick stop (out); bit4 `0x6C` IrDA TX-RC (out); bit5 `0x6D` IrDA RXD (active-low); bit6 `0x6E` NFC output1?; bit7 `0x6F` NFC output2?; bit8 `0x70` headphones half-inserted (active-low); bit9 `0x71` MCU int; bit10 `0x72` NFC int?; bit11 `0x73` QTM output?; DATA2.0 WiFi enable.
- Bootrom default values: `0x10147000`=`0x0003`, `0x10147010`=`0x00000002`, `0x10147014`=`0x0000`, `0x10147020`=`0x00000DFB`, `0x10147024`=`0x00000000`, `0x10147028`=`0x0000`.

### Legacy RTC

| Name | Address | Width | Description |
|---|---|---|---|
| RTC_CNT | `0x10147100` | 2 | Control |
| RTC_REG_STAT1 | `0x10147110` | 1 | Status reg 1 (cmd 0), bitswapped |
| RTC_REG_STAT2 | `0x10147111` | 1 | Status reg 2 (cmd 1), bitswapped |
| RTC_REG_CLKADJ | `0x10147112` | 1 | Clock adjustment (cmd 6), bitswapped |
| RTC_REG_FREE | `0x10147113` | 1 | Free GP register (cmd 7), bitswapped |
| RTC_REG_TIME1 | `0x10147120` | 4 | BCD RTC byte-wise bitswapped (sec, min, hours, day-of-week) |
| RTC_REG_TIME2 | `0x10147124` | 4 (3?) | Day, month, year bitswapped |
| RTC_REG_ALRMTIM1/2 | `0x10147130`/`0x10147134` | 4 (3?) | Alarm time 1/2 (cmds 4/5) |
| RTC_REG_COUNT | `0x10147140` | 4 (3?) | DSI counter (ex cmd 0) |
| RTC_REG_FOUT1/2 | `0x10147150`/`0x10147151` | 1 | DSI fout 1/2 (ex cmds 1/2) |
| RTC_REG_ALRMDAT1/2 | `0x10147160`/`0x10147164` | 4 (3?) | DSI alarm date 1/2 (ex cmds 4/5) |

**RTC_CNT** bits 0-11 latch STAT1, STAT2, CLKADJ, FREE, TIME, ALRMTIM1, ALRMTIM2, COUNT, FOUT1, FOUT2, ALRMDAT1, ALRMDAT2 respectively; bit12 ARM7 busy?/chipselect; bit13 ARM7 write cmd received? (writing 1 clears); bit14 ARM7 read cmd received? (writing 1 clears); bit15 DS SIO SI pin (rtc irq pin).

## NDMA Registers

8 channels; the first `0x100` bytes of IO mem are mirrored at `0x10002100` every `0x100` bytes through the `0x1000`-byte region. NDMA can access the ARM9 bootrom, including the protected part before lockout.

| Name | Address | Width |
|---|---|---|
| NDMA_GLOBAL_CNT | `0x10002000` | 4 |
| NDMA_SRC_ADDR(n) | `0x10002004 + (n*0x1c)` | 4 |
| NDMA_DST_ADDR(n) | `0x10002008 + (n*0x1c)` | 4 |
| NDMA_TRANSFER_CNT(n) | `0x1000200c + (n*0x1c)` | 4 |
| NDMA_WRITE_CNT(n) | `0x10002010 + (n*0x1c)` | 4 |
| NDMA_BLOCK_CNT(n) | `0x10002014 + (n*0x1c)` | 4 |
| NDMA_FILL_DATA(n) | `0x10002018 + (n*0x1c)` | 4 |
| NDMA_CNT(n) | `0x1000201C + (n*0x1c)` | 4 |

- **GLOBAL_CNT**: bit0 global enable?, bits 19-16 cycle selection, bit31 arbitration (0=fixed, 1=round robin).
- **SRC/DST_ADDR**: bits 31-0 address, must be multiple of 4; copied to internal registers on write (like old DMA).
- **TRANSFER_CNT**: bits 27-0 total words transferred. **WRITE_CNT**: bits 23-0 words per transfer. **BLOCK_CNT**: bits 15-0 interval timer; bits 17-16 prescaler (0=system freq, 1=1/4, 2=1/16, 3=1/64). **FILL_DATA**: bits 31-0.
- **NDMA_CNT**: bits 4-0 device-to-device startup mode; bits 11-10 dest update (0=inc, 1=dec, 2=fixed); bit12 dest reload flag; bits 14-13 source update (0=inc, 1=dec, 2=fixed, 3=no address/fill); bit15 source reload flag; bits 19-16 block word count = `(1<<x)` words; bits 27-24 startup mode; bit28 immediate mode; bit29 repeating mode; bit30 IRQ enable; bit31 enable/busy.
- Startup modes: `0`-`3` TIMER0-3, `4` CTRCARD0, `5` CTRCARD1, `6` SDIO1, `7` SDIO3, `8` AES in (WRFIFO), `9` AES out (RDFIFO), `10` SHA in (INFIFO), `11` SHA out (INFIFO source readback), `12` NTRCARD, `15` device-to-device (subclassed by bits 4-0).
- Device-to-device subclasses: `0` CTRCARD0→AES, `1` CTRCARD1→AES, `2` AES→CTRCARD0, `3` AES→CTRCARD1, `4` CTRCARD0→SHA, `5` CTRCARD1→SHA, `6` SHA→CTRCARD0, `7` SHA→CTRCARD1, `8` SDIO1→AES, `9` SDIO3→AES, `10` AES→SDIO1, `11` AES→SDIO3, `12` SDIO1→SHA, `13` SDIO3→SHA, `14` SHA→SDIO1, `15` SHA→SDIO3, `16` AES→SHA, `17` SHA→AES.
- Block transfers: a word is always 32 bits; the block is the smallest burst atom — the bus is monopolized until it transfers. Next block happens after the BLOCK_CNT interval timer.
- Immediate mode: transfers WRITE_CNT words immediately (block rules); TRANSFER_CNT and repeating ignored. Repeating mode: transfers WRITE_CNT words per startup event; TRANSFER_CNT ignored. Normal: transfers WRITE_CNT per event, disables after TRANSFER_CNT total words.

## SPI Registers

Two register interfaces per bus: old NDS/DSi (`SPI_CNT`/`SPI_DATA`) and the faster 3DS NSPI interface; select via CFG11_SPI_CNT.

| Bus 1 | Bus 2 | Bus 3 |
|---|---|---|
| `SPI_CNT1` `0x10142000` (2) | `SPI_CNT2` `0x10143000` (2) | `SPI_CNT3` `0x10160000` (2) |
| `SPI_DATA1` `0x10142002` (1) | `SPI_DATA2` `0x10143002` (1) | `SPI_DATA3` `0x10160002` (1) |
| NSPI block base `0x10142800` | `0x10143800` | `0x10160800` |

NSPI block layout (all width 4, offsets from base): `+0x00` CNT, `+0x04` DONE, `+0x08` BLKLEN, `+0x0C` FIFO, `+0x10` STATUS, `+0x14` AUTOPOLL, `+0x18` INT_MASK, `+0x1C` INT_STAT.

- **SPI_CNT** (old): bits 0-1 baud (0=4MHz, 1=2MHz, 2=1MHz, 3=512KHz), bits 2-6 added with 3DS, bit7 busy flag (ro?), bits 8-9 device select (0=powerman, 1=firmware, 2=touchscreen), bit10 transfer size (0=8bit normal, 1=16bit bugged), bit11 chipselect hold (0=deselect after, 1=keep), bits 12-13 zero, bit14 IRQ request, bit15 bus enable.
- **NSPI_CNT**: bits 0-2 clock, bits 6-7 device select, bit12 bus mode (0=1 bit, 1=4 bit), bit13 direction (0=read, 1=write), bit15 busy/enable. Device mapping: dev0 bus3 sel0 clock2; dev1,2 bus3 sel1,2 ?; dev3 bus1 sel0 clock5; dev4,5 bus1 sel1,2 ?; dev6 bus2 sel0 ?.
- **NSPI_DONE**: bit0 chip select (1 = slave selected; 0 written on transfer end to deselect); bits 1-31 unused.
- **NSPI_BLKLEN**: bits 0-20 transfer size (bytes); bits 21-31 unused.
- **NSPI_FIFO**: bits 0-31 data; 32-bit half-duplex FIFO.
- **NSPI_STATUS**: bit0 FIFO full (0=not full); busy at transfer start and every 32 bytes.
- **NSPI_AUTOPOLL**: bits 0-7 command, bits 16-19 timeout (tries = `31<<Clock` + Timeout), bits 24-26 bit offset 0-7, bit30 poll set/unset bit, bit31 enable/busy. Sends command and compares the bit until match or timeout.
- **NSPI_INT_MASK** / **NSPI_INT_STAT**: bit0 transfer finished (1=disabled in mask), bit1 autopoll success, bit2 autopoll timeout. Interrupt ID `0x24`, `0x56` or `0x57` (per bus) fires on any stat bit→1 unless masked; write 1 to ack.

## SPICARD Registers

Gamecard SPI interface at `0x1000D800` (ARM9, Process9):

| Name | Address | Width | RW |
|---|---|---|---|
| NSPI_CNT | `0x1000D800` | 4 | RW |
| NSPI_DONE | `0x1000D804` | 4 | RW |
| NSPI_BLKLEN | `0x1000D808` | 4 | RW |
| NSPI_FIFO | `0x1000D80C` | 4 | RW |
| NSPI_STATUS | `0x1000D810` | 4 | R |
| NSPI_AUTOPOLL | `0x1000D814` | 4 | RW |
| NSPI_INT_MASK | `0x1000D818` | 4 | W? |
| NSPI_INT_STAT | `0x1000D81C` | 4 | RW |

- NSPI_CNT: bits 0-2 baud rate, bits 6-7 unused device select, bit12 bus mode, bit13 transfer mode (0=read, 1=write), bit15 trigger (0=idle, 1=busy). Bug: lower 8 bits appear shifted up by 16 when reading.
- BLKLEN bits 0-20 size; FIFO bits 0-31 (half-duplex); STATUS bit0 FIFO full; AUTOPOLL same layout as SPI section (tries = `31<<Baudrate` + Timeout; Nintendo timeout `10` ≈ 1 second) — used by Process9 to poll gamecard SPI flash status for write-finished/write-enable.
- Interrupt ID `23` fires on stat changes; write 1 to ack.

## EMMC Registers

System NAND + SD card share one interface (SDMC). HCLK = `67.027964` MHz (double DSi HCLK). Base `0x10006000`, apparently mirrored at `0x10007000` (mirror never used on retail).

| Name | Address | Width |
|---|---|---|
| EMMC_CMD | `0x10006000` | 2 |
| EMMC_PORTSEL | `0x10006002` | 2 |
| EMMC_CMDARG0 | `0x10006004` | 2 |
| EMMC_CMDARG1 | `0x10006006` | 2 |
| EMMC_STOP | `0x10006008` | 2 |
| EMMC_BLKCOUNT | `0x1000600a` | 2 |
| EMMC_RESP0-7 | `0x1000600c` | 2*8 |
| EMMC_STATUS0 | `0x1000601c` | 2 |
| EMMC_STATUS1 | `0x1000601e` | 2 |
| ? | `0x10006020` | 2 |
| ? | `0x10006022` | 2 |
| EMMC_CLKCTL | `0x10006024` | 2 |
| EMMC_BLKLEN | `0x10006026` | 2 |
| EMMC_OPT | `0x10006028` | 2 |
| EMMC_FIFO | `0x10006030` | 2 |
| EMMC_RESET | `0x100060E0` | 2 |

- EMMC_PORTSEL: port selection, 0=SD card, 1=NAND.
- **EMMC_STATUS0**: bit3 SD removal flag (set on removal), bit4 SD insertion flag (set on insertion), bit5 insertion status (0=missing, 1=inserted). Insertion assertion happens ~250 ms after insertion and/or enabling the hardware.
- Interface is very similar to DSi SDMC; see libnds and GBATEK for details.

## PXI Registers

PXI is similar to DS. ARM9 block at `0x10008000`, ARM11 block at `0x10163000`.

| Name | Address | Width | Used by |
|---|---|---|---|
| PXI_SYNC9 | `0x10008000` | 4 | Boot9, Process9 |
| PXI_CNT9 | `0x10008004` | 2 | Boot9, Process9 |
| PXI_SEND9 | `0x10008008` | 4 | |
| PXI_RECV9 | `0x1000800C` | 4 | |
| PXI_SYNC11 | `0x10163000` | 4 | Boot11 |
| PXI_CNT11 | `0x10163004` | 2 | Boot11 |
| PXI_SEND11 | `0x10163008` | 4 | |
| PXI_RECV11 | `0x1016300C` | 4 | |

- **PXI_SYNC** (accessible as 4 u8 regs): bits 0-7 R = data received from remote bits 8-15 (unrelated to SEND/RECV FIFOs); bits 8-15 R/W = data sent to remote bits 0-7; bit23 ?; bit29 W? trigger PXI_SYNC11 IRQ; bit30 W? trigger PXI_SYNC9 IRQ; bit31 RW = PXI_SYNC IRQ enable (local processor).
- **PXI_CNT**: bit0 R send FIFO empty (1=empty); bit1 R send FIFO full; bit2 R/W send FIFO empty IRQ; bit3 W send FIFO clear (flush); bit8 R receive FIFO empty; bit9 R receive FIFO full; bit10 R/W receive FIFO not-empty IRQ; bit14 R/W error, read empty/send full (1=error/acknowledge); bit15 R/W enable send/receive FIFOs.

## CTRCARD Registers

Gamecard controller 0 (`0x10004000`; controller 1 at `0x10005000`, selected via CFG9_CARDCTL), ARM9/Process9.

| Name | Address | Width |
|---|---|---|
| CTRCARD_CNT | `0x10004000` | 4 |
| CTRCARD_BLKCNT | `0x10004004` | 4 |
| CTRCARD_SECCNT | `0x10004008` | 4 |
| CTRCARD_SECSEED | `0x10004010` | 4 |
| CTRCARD_CMD | `0x10004020` | 16 |
| CTRCARD_FIFO | `0x10004030` | 4 |

- **CTRCARD_CNT**: bits 3-0 ?; bit4 CRC status (1=error, 0=OK)?; bits 15-5 ?; bits 19-16 transfer size (0=0 bytes, 1=4, 2=`0x10`, then `0x40`, `0x200`, `0x400`, `0x800`, `0x1000`, 8=`0x4000` bytes); bits 23-20 ?; bits 26-24 clock delay (0..5); bit27 data ready (1=ready, 0=busy); bit28 reset (1=high, 0=low); bit29 transfer mode (1=write, 0=read); bit30 IRQ enable; bit31 start (1=busy, 0=idle). Once reset is set high it cannot change until the controller is reset.
- **CTRCARD_BLKCNT**: bits 15-0 total blocks to read from FIFO − 1; bits 31-16 total blocks to write to FIFO − 1.
- **CTRCARD_SECCNT**: bit2 latch key index; bits 9-8 key index; bit15 latch seed.
- **CTRCARD_CMD**: 16-byte command, split into 32-bit words, least significant word first, each word big-endian.

## HID Registers

| Name | Address | Width | Used by |
|---|---|---|---|
| HID_PAD | `0x10146000` | 2 | Boot9, Boot11, Kernel11, TwlBg, HID, dlp services |
| HID_PAD_CNT | `0x10146002` | 2 | TwlBg |

- **HID_PAD**: each bit set = key NOT pressed, unset = pressed. Bit0 A, 1 B, 2 Select, 3 Start, 4 Right, 5 Left, 6 Up, 7 Down, 8 R, 9 L, 10 X, 11 Y.
- **HID_PAD_CNT**: same bit layout bits 0-11; bits 12-13 unused; bit14 enable IRQ `0x5B` (1=enable); bit15 IRQ condition (0=OR, 1=AND). Same as GBA/DS(i).

## NTRCARD Registers

NTR-mode cartridge interface at `0x10164000` (A11/A9; similar to old NDS cartridge registers — see GBATEK).

| Name | Physical address | Width |
|---|---|---|
| REG_NTRCARDMCNT | `0x10164000` | 2 |
| REG_NTRCARDMDATA | `0x10164002` | 2 |
| REG_NTRCARDROMCNT | `0x10164004` | 4 |
| REG_NTRCARDCMD | `0x10164008` | 8 |
| REG_NTRCARDSEEDX_L | `0x10164010` | 4 |
| REG_NTRCARDSEEDY_L | `0x10164014` | 4 |
| REG_NTRCARDSEEDX_H | `0x10164018` | 1 |
| REG_NTRCARDSEEDY_H | `0x1016401A` | 1 |
| REG_NTRCARDFIFO | `0x1016401C` | 4 |

- **REG_NTRCARDMCNT**: bit14 interrupt enable (1=enable); bit15 enable (1=enable).
- **REG_NTRCARDROMCNT**: bit23 data status (1=ready, 0=busy); bit31 start (1=busy, 0=idle).

## WIFI Registers

WiFi card control over SDIO (base `0x10122000`, NWM services):

| Name | Address | Width |
|---|---|---|
| WIFI_CMD | `0x10122000` | 2 |
| ? | `0x10122002` | 2 |
| WIFI_CMDARG0 | `0x10122004` | 2 |
| WIFI_CMDARG1 | `0x10122006` | 2 |
| WIFI_BLKCOUNT | `0x1012200a` | 2 |
| WIFI_CLKCTL | `0x10122024` | 2 |
| WIFI_BLKLEN | `0x10122026` | 2 |

## Shared Registers

Page content is a redirect only (`#REDIRECT` to Shared Registers configuration memory); no register data in this source page.

## CTRCARD

Page content is a redirect only (`#REDIRECT` to CTRCARD Registers); no register data in this source page.

## SPICARD

Page content is a redirect only (`#REDIRECT` to SPICARD Registers); no register data in this source page.

## NTRCARD

Page content is a redirect only (`#REDIRECT` to NTRCARD Registers); no register data in this source page.

## CONFIG Registers

Page content is a redirect only (`#REDIRECT` to CONFIG9 Registers); no register data in this source page.

## CONFIG

Page content is a redirect only (`#REDIRECT` to CONFIG Registers); no register data in this source page.

## TIMER

Page content is a redirect only (`#REDIRECT` to TIMER Registers); no register data in this source page. Note: TIMER registers exist at `0x10003000` (A9, Boot9/Process9) per the IO Registers overview.

## CFG

Page content is a redirect only (`#REDIRECT` to Config Services); no register data in this source page.

## NDMA

Page content is a redirect only (`#REDIRECT` to NDMA Registers); no register data in this source page.

## PDN

Page content is a redirect only (`#REDIRECT` to PDN Registers); no register data in this source page. PDN registers are at `0x10141000` per the IO Registers overview.

## SPI

Page content is a redirect only (`#REDIRECT` to SPI Registers); no register data in this source page.

## I2C

Page content is a redirect only (`#REDIRECT` to I2C Registers); no register data in this source page.

## IO

Page content is a redirect only (`#REDIRECT` to IO Registers); no register data in this source page.