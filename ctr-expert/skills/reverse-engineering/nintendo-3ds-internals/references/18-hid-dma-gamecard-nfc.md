# 3DS HID, DMA, Gamecards and NFC Hardware

## NFC adapter

- Formal name "Nintendo NFC Reader/Writer", codename **Fangate**; external adapter adding NFC (amiibo) to old 3DS/2DS via the rear infrared port. Launched with Animal Crossing Happy Home Designer; standalone price `21 €`.
- SoC: Broadcom `BCM20791B1` or ST proprietary "MCU-FGT/rev.A/GH24S VQ"; CPU ARM Cortex M0. Communicates over IR with `ir:USER` at `115200` bps, obfuscated payloads. Firmware analyzed from `fangate_updater.bin` (in old 3DS OS since `9.3.0-21`).

| Address | Size | Description |
|---|---|---|
| `0x08008000` | 256KB? | Firmware (`fangate_updater.bin`) |
| `0x20000000` | 128KB? | RAM |
| `0x40023C00` | `0x1C` | FLASH ROM control |
| `0xE000ED00` | `0x104` | ARM Cortex system control block |

- **Layer 1 (IR framing)**: IrDA-SIR, 8N1. Header: byte 0 = sync `0xA5`, byte 1 = `0x00` (RFU), then size varint:
  - Short frame (payload < `64`): byte 2 = payload size (bit 7 = 0); payload starts at byte `0x03`.
  - Long frame (payload ≤ `16383`): byte 2 = `0x40 | (size >> 8)` (upper 6 bits), byte 3 = lower 8 bits; payload starts at byte `0x04`.
  - Trailing byte: CRC-8-CCITT over the whole packet.
- **Payload obfuscation**: chained XOR over big-endian 16-bit words, initial `xorval = 0xE963`: `cipher[i] = xorval ^ plain[i]; xorval = plain[i]` (deobfuscation reverses it).
- **Layer 2 ("ircom")** — stateful master-slave protocol. Layout: bytes `0x00-0x03` random values `0x01~0xFE` (Mersenne Twister seeded from adapter tick counter, prevents replay); byte `0x04` protocol version `0x1` (adapter ignores other versions without replying); byte `0x05` master connection ID, byte `0x06` slave connection ID (both random; packets with mismatched IDs ignored); byte `0x07` operation code; payload from `0x08`.
- Operation codes: `0x0` Layer 3 command (M→S), `0xA` disconnect request (M→S), `0xB` disconnection acknowledgment (S→M), `0xC` handshake (M→S), `0xD` handshake acknowledgment (S→M); `0x1-0x9`, `0xE`, `0xF` unknown.
- **Layer 3**: byte `0x00` request identifier nibble (high nibble always `0x1`, incremented per request, echoed by slave); byte `0x01` sender ID (`0x1` master, `0x10` slave); bytes `0x02-0x03` request type code; payload from `0x04`.

| Code | Description |
|---|---|
| `0x0000` | ACK, payload always `0x000000AA` |
| `0x0003` | Get firmware version + battery level (no payload) |
| `0x0004` | Firmware version/battery response, 6 bytes: version bytes (newest `0x1`/`0x6`), padding `0x0` ×2, battery level (`0x3` full … `0x0` empty), padding `0x0`. LED turns red and 3DS warns at `0x2` |
| `0x0100` | Unknown; slave always ACKs; payload always `0x0003E8AA` |
| `0x0202` | Stop communication with NFC tag |
| `0x0204` | Get dumped data from NFC tag |
| `0x0205` | Data from NFC tag; first byte status: `0x00` stopped by `0x0202`, `0x01` no tag, `0x02` busy dumping, `0x03` dump after write, `0x04` fully dumped, `0x05` dump after write (later dumps), `0x07` not NTAG215/no amiibo data, `0x08` tag removed |
| `0x0206` | Start tag communication; payload: 19 `0x0` padding + `C80300393A737486000001` + 26 `0x0` padding |
| `0x0207` | Write to tag; payload starts with two `0x00` padding bytes followed by the 7 tag ID bytes (adapter uses them to detect the same amiibo returning) |

- Handshake beacons: layer-2 packets begin with 4 random bytes, version `0x01`, incrementing master ID (`E8`, `EA`, … `29` wrapping), slave ID `0x00`, opcode `0x0C` (handshake); e.g. `9A 9D D6 3A 01 E8 00 0C`.

## Gamecards

- Same physical interface as DS/DSi cards with a notch preventing insertion in old systems (modified cards are refused, no banner). Pins: 1 GND; 2 CLK (`6.7MHz`/`4.2MHz` DS/DSi, up to `16.6MHz` 3DS, SPI and ROM); 3 NC (possibly programming); 4 RCS (ROM select, active low); 5 RST (active low); 6 ECS (savegame chip select, active low); 7 IRQ (removal detection); 8 VCC `3.3V`; 9-12 DAT0-3 (bidirectional ROM bus, NC on savegame bus); 13 DAT4 NC/SIO3; 14 DAT5 WP#/SIO2; 15 DAT6 SO/SIO1; 16 DAT7 SI/SIO0; 17 GND.

| 3DS | DS/DSi |
|---|---|
| VCC only enabled when CFG9_CARDSTATUS power bits = `10` | Always available when card detected |
| Card-detect via CFG9_CARDSTATUS bit 0 | IRQ pin |
| ~280ms to first clock pulse | ~166ms |

- **SPI flash**: savegame transfers use CPOL=1, CPHA=1. Chip ID `0xC22211`; JEDEC manufacturer Macronix; label says 25L1001 but JEDEC matches MX25L1021E — which lacks the 4-bit-wide transmission the 3DS uses, so likely a custom flash chip.
- **Format**: system-update region in ROMs < 1GB at `CART_SIZE_MAX-( 0x280000*(CART_SIZE_MAX/CART_SIZE_128MB) )-0x2000000`, size `0x2000000` bytes.
- **Protocol**: starts in DS-compatible 8-byte unencrypted command mode; switches to 3DS-only 16-byte encrypted mode after command `0x3e`. In 16-byte mode the bus holds `0x00` until the card clocks a single `0x01`, then data follows. After each `0x200`-byte data block, a 4-byte standard CRC32 of the block (pre-encryption; polynomial `0x82608edb`, final output xored with `0xffffffff`).
- Sample commands (LEGO Star Wars III EUR, title ID `0004000000038c00`): `0x9F` reset; `0x90` get gamecard ID1 (response `9000FEC2`); `0xA0` get ID2; `0x3E` enter 16-byte mode; `0x82` (0x200 bytes) get header and enable encryption, returns `0x200`-byte InitialData; `0x83` seed/rekey; `0xA2`/`0xA3` get ID1/ID2 with cryptography; `0xC5` refresh cart NAND; `0xBF` read gamecard at address (samples at `0` and `0x4000`). InitialData contains magic `NCCH` at `0x100` and product code `CTR-P-ALGP` at `0x150`.
- **Cryptography** (big endian unless noted):
  1. Set AES keyslot `0x3b` keyY from InitialData `0x000:0x010` (keyX set in Boot9).
  2. Decrypt `0x010:0x020` with AES-128-CCM in keyslot `0x3b`, 12-byte nonce at `0x030:0x03c` → primary seed; verify 16-byte tag at `0x020:0x030`. If response to `0xA0` AND `0x00000003` equals 3, use slot `0x11` and normalkey `0x00000000000000000000000000000000`.
  3. Split primary seed into left/right halves. Init SNOW 2.0: 128-bit key = primary seed, 128-bit IV = static value depending on gamecard ID2. Discard 32 words (1024 bits).
  4. Init RC4: 256-bit key = 128-bit static value (depends on ID2) + four SNOW 2.0 outputs. Discard 256 bytes.
  5. All commands/responses then encrypted with RC4; controller and card share the key and advance state.
  - **Rekey** (`0x83`): new SNOW 2.0 context with key = left half of primary seed + lower 64 bytes of the decrypted `0x83` command, same IV; discard 32 words; new RC4 with same static value + four new SNOW outputs; discard 256 bytes.
  - Static values are fixed in the gamecard controller and gamecards, not obtained from Process9 or NATIVE_FIRM.

## Configuration Memory

- **ARM11 kernel config memory** at `0x1FF80000`: mapped "shared device" (uncached), read-only for ARM11 processes; exists only under NATIVE_FIRM/SAFE_MODE_FIRM. FIRM_* fields default to KERNEL_* values but can be overridden via FIRM-launch parameters.

| NAME | Process VA | Width |
|---|---|---|
| KERNEL_? | `0x1FF80000` | 1 |
| KERNEL_VERSIONREVISION | `0x1FF80001` | 1 |
| KERNEL_VERSIONMINOR | `0x1FF80002` | 1 |
| KERNEL_VERSIONMAJOR | `0x1FF80003` | 1 |
| UPDATEFLAG | `0x1FF80004` | 4 |
| NSTID | `0x1FF80008` | 8 |
| SYSCOREVER | `0x1FF80010` | 4 |
| ENVINFO | `0x1FF80014` | 1 |
| UNITINFO | `0x1FF80015` | 1 |
| PREV_FIRM | `0x1FF80016` | 1 |
| KERNEL_CTRSDKVERSION | `0x1FF80018` | 4 |
| FIRMLAUNCHFLAGS | `0x1FF80020` | 4 |
| APPMEMTYPE | `0x1FF80030` | 4 |
| APPMEMALLOC | `0x1FF80040` | 4 |
| SYSMEMALLOC | `0x1FF80044` | 4 |
| BASEMEMALLOC | `0x1FF80048` | 4 |
| FIRM_? | `0x1FF80060` | 1 |
| FIRM_VERSIONREVISION | `0x1FF80061` | 1 |
| FIRM_VERSIONMINOR | `0x1FF80062` | 1 |
| FIRM_VERSIONMAJOR | `0x1FF80063` | 1 |
| FIRM_SYSCOREVER | `0x1FF80064` | 4 |
| FIRM_CTRSDKVERSION | `0x1FF80068` | 4 |

- Field semantics: `KERNEL_VERSIONMINOR` = `((title-version & 0x3FF) >> 4)`; kernel initializes KERNEL_VERSIONMAJOR and SYSCOREVER with the same constant. `UPDATEFLAG` normally 0; set to 1 when booting non-factory FIRM with bit0 of the `0x1FF80016` source clear and L, R, A, Up pressed → NS launches System Updater instead of Home Menu. `NSTID` = titleID of first title launched from CTR-NAND (all-zero = skip); regular kernel sets regular NS TID, SAFE_MODE kernel the SAFE_MODE NS TID. `SYSCOREVER` = programID-low of running FIRM; must match CXI exheader core version or PM refuses launch (factory NATIVE_FIRM sets `0x0` despite programID-low `0x2`). `FIRM_SYSCOREVER` compared by AM:InstallNATIVEFIRM against NATIVE_FIRM titleID-low. `ENVINFO` bit0: clear = dev unit, set = retail; bit1 = IsJtagConnected (set when ARM debug CP14 DSCR bit14 set). `UNITINFO`: `0` Prod, `1` Dev, `2` Debugger, `3` Firm; loaded from `0x1FFFFFF0+1` (written by ARM9 during kernel sync). `PREV_FIRM`: `0` cold boot, `1` reset from CTR mode, `3` TWL, `5` NTR, `7` AGB; loaded from `0x1FFFFFF0+2`, originates from low 8 bits of register `0x10010000`; if its bit0 is set UPDATEFLAG stays 0. `APPMEMTYPE` selects APPMEMALLOC size (retail type 0 when not 2-5); APPMEMALLOC/SYSMEMALLOC/BASEMEMALLOC hold APPLICATION/SYSTEM/BASE mem-region allocatable sizes.
- **Shared memory page for ARM11 processes** (read-only unless process exheader "shared page writing" flag; uncached; NATIVE_FIRM/SAFE_MODE_FIRM only):

| NAME | Process VA | Width |
|---|---|---|
| bit0 selects DATETIME_0/1 | `0x1FF81000` | 4 |
| RUNNING_HW | `0x1FF81004` | 1 |
| MCU_HW_INFO | `0x1FF81005` | 1 |
| DATETIME_0 | `0x1FF81020` | 32 |
| DATETIME_1 | `0x1FF81040` | 32 |
| WIFI_MACADDR | `0x1FF81060` | 6 |
| WIFI_LINKLEVEL | `0x1FF81066` | 1 |
| NETWORK_STATE | `0x1FF81067` | 1 |
| 3D_SLIDERSTATE | `0x1FF81080` | 4 |
| 3D_LEDSTATE | `0x1FF81084` | 1 |
| BATTERY_LEDSTATE | `0x1FF81085` | 1 |
| PTM hw-info flag (bit0) | `0x1FF81086` | 1 |
| MENUTID | `0x1FF810A0` | 8 |
| ACTIVEMENUTID | `0x1FF810A8` | 8 |
| Signed? Headsets connected? | `0x1FF810C0` | 1 |

- DATETIME_0/1: `(u64)MillisecondsSinceFirstJan1900`, `(u64)SystemTickLastTimeThisWasUpdated`, then `(u32)0xFFB0FF0` (PTM) and three u32 zeros (PTM). `WIFI_LINKLEVEL` 0-3 (0 = none/poor, 3 = good). `NETWORK_STATE`: `2` Internet, `3/4/6` Local, `7` Disabled, else Enabled. `3D_SLIDERSTATE` float `0.0f` off to `1.0f` max, written by HID module. `3D_LEDSTATE` non-zero disables 3D LED (GSPGPU:SetLedForceOff). `BATTERY_LEDSTATE`: bit0 adapter connected, bit1 charging, bits[2:4] battery level (connected+not charging = fully charged). `WIFI_MACADDR` initialized by NWM from WiFi card EEPROM.
- `RUNNING_HW` (converted from MCU_HW_INFO by PTM): `0` invalid, `1` PRODUCT, `2` TS_BOARD, `3` KMC_DEBUGGER, `4` KMC_CAPTURE, `5` IS_DEBUGGER, `6` SNAKE_PRODUCT, `7` SNAKE_IS_DEBUGGER, `8` SNAKE_IS_CAPTURE, `9` SNAKE_KMC_DEBUGGER. `MCU_HW_INFO`: `0` PRODUCT, `1` TS_BOARD, `2` KMC_DEBUGGER, `4` KMC_CAPTURE, `5` IS_DEBUGGER, `6` IS_CAPTURE (N3DS only).

## HID Shared Memory

- Size `0x2b0` (System-version v4.4 - 9.0.0-20). Written by the HID module at different times per frame. Arrays update index0 first; index resets to 0 after the last entry (`7`, or `31` for gyro).
- **Offset `0x0`** (buttons/circle pad): `0x0` (8) current `svcGetSystemTick` tick output; `0x8` (8) previous tick value (copied before update); `0x10` (4) index of last-updated array entry; `0x18` (4) 3D slider f32 (`0.0f` off, `1.0f` max); `0x1C` (4) current PAD state; `0x20` (4) raw circle-pad info; `0x28` (`0x80`) array of 8 entries × `0x10` bytes.
- PAD state bits: `0` A, `1` B, `2` Select, `3` Start, `4` Right, `5` Left, `6` Up, `7` Down, `8` R, `9` L, `10` X, `11` Y, `12` inverted GPIO bit0, `13` inverted GPIO bit14, `28` circle pad right (X >= 41), `29` left (X <= -41), `30` up (Y >= 41), `31` down (Y <= -41). Bit set = pressed. Bits 28-31 come from codec commands (array entries only); bits 12-13 from GPIO commands.
- Button array entry (`0x10` bytes): `0x0` (4) current PAD state; `0x4` (4) buttons just pressed (0→1 masks); `0x8` (4) buttons just released (1→0 masks); `0xC` (4) circle pad: low s16 X, high s16 Y, center ≈ 0, range ≈ `-0x9C` to `0x9C`.
- **Offset `0xA8`** (touch screen, region `0x60`): same tick/index layout; `0x18` (8) raw touch entry (pre-pixel-conversion); `0x20` (`0x40`) 8 touch entries with pixel coordinates; entries all-zero when untouched. Entry: `0x0` (2) X, `0x2` (2) Y, `0x4` u8 = `0x0` no data / `0x1` actual data.
- **Offset `0x108`** (accelerometer, region `0x50`): `0x18` (6) current raw accelerometer entry; `0x20` (`0x30`) 8 converted entries. Entry: `0x0`/`0x2`/`0x4` s16 X/Y/Z. Data loaded from MCUHID service commands.
- **Offset `0x158`** (gyroscope, region `0xE0`; initially `0xFF`/`0x00`): `0x18` (6) current entry; `0x20` (`0xC0`) 32 entries. I2C gyroscope device. Entry at `+0x18`: s16 X/roll, Y/pitch, Z/yaw. Array entries: s16 X/roll, Z/yaw, Y/pitch (raw byte-swapped I2C data).
- **Offset `0x238`** (DebugPad, region `0x78`; initially `0xFF`/`0x00`): `0x18` (`0x60`) 8 entries. I2C deviceid 12; only updated when DebugPad hardware read succeeds (absent on retail). Entry: `0x0` (2) keys held, `0x2` (2) keys just pressed, `0x4` (2) keys just released, `0x6` (1) left stick X (~-32..+31), `0x7` (1) left stick Y, `0x8` (1) right stick X (~-16..+15), `0x9` (1) right stick Y, `0xA` (2) padding not written by HID. hid sysmodule: holding +, -, DPAD Left and A recalls calibrates sticks to zero.

## IRUSER Shared Memory

- Shared memory for `ir:USER`, provided by the application via `InitializeIrnop` or `InitializeIrnopShared`; size determined by Init parameters. Components adjacent, no padding (may be unaligned). `InitializeIrnopShared` puts more info in shared memory; `InitializeIrnop` stores the rest in ir service local storage.

| Size | Description |
|---|---|
| `0x10` | StatusInfo (only with InitializeIrnopShared) |
| `0x10` | ReceiveBufferInfo (only with InitializeIrnopShared) |
| Init param | ReceiveBuffer |
| `0x10` | SendBufferInfo (only with InitializeIrnopShared) |
| Init param | SendBuffer |

- **StatusInfo**: `0x0` (4) latest receive error result (IRUSER:GetLatestReceiveErrorResult); `0x4` (4) latest send error result; `0x8` (1) connection status; `0x9` (1) trying-to-connect status; `0xA` (1) connection role; `0xB` (1) machine ID (set by IRUSER:SetOwnMachineId); `0xC` (1) unknown, `0x1` observed after connection; `0xD` (1) network ID? random after connection; `0xE` (1) unknown, `0x1` after initialization; `0xF` (1) unknown.
- **Receive/SendBufferInfo**: `0x0` (4) start index of valid packets; `0x4` (4) end index; `0x8` (4) number of valid packets; `0xC` (4) unknown/unused.
- **Buffers**: circular. `0x0`: `0x8 * packet_count` PacketInfo entries `{u32 offset_to_data_buffer, u32 data_length}`; then data buffer of `buffer_size - 0x8 * packet_count`. New packets appended after the previous packet, wrapping to the beginning if they exceed the end.
- **Packet structure**: `0x0` (1) fixed value `0xA5`?; `0x1` (1) destination network ID?; `0x2` (1) length byte — highest bit unknown; if second-highest bit clear, bits[0:5] are the payload length, otherwise bits[0:5] are the higher byte; `0x3` (1) lower length byte (only when previous bit[6] set); payload; then CRC-8-CCITT over header+payload.

## Corelink DMA Engines

- XDMA cannot access the ARM9 bootrom at all.
- **DmaConfig** (24 bytes): `channel_sel` sint8 @0 (channel 0-7, `-1` = don't care); `endian_swap_size` u8 @1 (`0`=none, `2`=16bit, `4`=32bit, `8`=64bit); `flags` u8 @2 — bit0 `SRC_IS_PERIPHERAL`, bit1 `DST_IS_PERIPHERAL`, bit2 `SHALL_BLOCK`, bit3 `KEEP_ALIVE`, bit6 `SRC_IS_RAM`, bit7 `DST_IS_RAM`; u8 padding; then `dst_cfg` then `src_cfg` (DmaSubConfig).
- **DmaSubConfig**: `peripheral_id` sint8 @0 (if not `*_IS_RAM`, must be < `0x1E`); `allowed_burst_sizes` u8 @1 (accepted `4`, `8`, `4|8` = `12`, `1|2|4|8` = `15`); `gather_granule_size` sint16 @2; `gather_stride` sint16 @4 (>= 0; must not be 0 if `peripheral_id == 0xFF`); `scatter_granule_size` sint16 @6; `scatter_stride` sint16 @8 (may be negative).
- `*_IS_RAM` has priority over `*_IS_PERIPHERAL`: RAM mode forces byte0 of the cfg to `0xFF` (RAM) with incrementing addresses; peripheral mode transfers from/to a fixed address. If neither flag set, default config: `.peripheral_id = 0xFF`, `.allowed_burst_sizes = 1 | 2 | 4 | 8`, `.gather_granule_size = 0x80`, `.gather_stride = 0`, `.scatter_granule_size = 0x80`, `.scatter_stride = 0`. `SHALL_BLOCK` set → thread sleeps until engine ready; not set → SVC returns `0xD04007F0` if the channel is busy. Generated bytecode starts with FLUSHP on the specified src/dst peripheral_ids, then moves 0 into DAR, then src/dst addresses into SAR/DAR.
- **CDMA peripheral IDs**: `0x2` cam Camera Port 1; `0x3` cam Camera Port 2; `0x4`/`0x5` nwm (?); `0x6`-`0x9` camera (y2r) SetSendingY/U/V/YUYV; `0xA` y2r SetReceiving; `0xB` fs HASH; `0xD`/`0xE` TwlBg LGYFB0/1; `0x12`-`0x15` mvd (y2r2) SetSendingY/U/V/YUV; `0x16` y2r2 SetReceiving; `0x17`-`0x1A` mvd related to l2b.
- **XDMA peripheral IDs**: `0` Process9 CTRCARD1 (`0x10004000`?); `1` ? CTRCARD2 (`0x10005000`?); `2` ? TMIO1 (`0x10006000`); `3` ? TMIO3 (`0x10007000`); `4` ? AES in; `5` ? AES out; `6` ? SHA in; `7` Process9 SHA out.

## IRRST Shared Memory

- Shared memory for `ir:rst`; stores the additional New 3DS HID data; structure similar to HID shared memory. Total size `0x98` bytes.
- **Offset `0x0`**: `0x0` (8) tick output when IR module updates entry index0; `0x8` (8) previous tick value; `0x10` (4) index of last-updated entry; `0x18` (`0x80`) array of 8 entries × `0x10` bytes (index0 first, resets to 0 after 7).
- Entry format: `0x0` (4) PAD state; `0x4` (4) buttons just pressed (0→1 since last update); `0x8` (4) buttons just released (1→0); `0xC` (2) C-stick X (center exactly 0, range `-0x9C` to `0x9C`); `0xE` (2) C-stick Y (same range).
- Extra PAD bits: `14` ZL, `15` ZR, `24` C-stick right, `25` C-stick left, `26` C-stick up, `27` C-stick down. The ir:rst PAD entries use the same format as HID ones and are meant to be ORd with them (complementary, no overlap in used bits).

## MP Registers

- Registers used by the MP-module. MP-module seems to be used for 3DS<>DSi local-WLAN communications; these registers might be for the old DS wifi hardware. No layout documented here.

## PAD

- PAD button bit layout: `0` A, `1` B, `2` Select, `3` Start, `4` Right, `5` Left, `6` Up, `7` Down, `8` R, `9` L, `10` X, `11` Y.

## DMA

- REDIRECT to Corelink DMA Engines.

## Config Info Blocks

- REDIRECT to Config Savegame.

## IRQ

- REDIRECT to IRQ Registers.

## LCD

- REDIRECT to LCD Registers.

## CTRAging

- REDIRECT to Factory Setup.

## CODEC Registers

- REDIRECT to I2S Registers.