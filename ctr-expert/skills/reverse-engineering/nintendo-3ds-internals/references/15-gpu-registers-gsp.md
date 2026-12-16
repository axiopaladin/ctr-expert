# 3DS GPU External Registers and GSP

## GPU/External Registers

Address range accessible from the ARM11 to configure basic GPU functionality. `GSPGPU:WriteHWRegs` takes addresses relative to `0x1EB00000`.

### Map (external registers)

| User VA | PA | Length | Name | Comments |
|---|---|---|---|---|
| `0x1EF00000` | `0x10400000` | 4 | Hardware ID | Bit2: new model |
| `0x1EF00004` | `0x10400004` | 4 | ? | |
| `0x1EF00010` | `0x10400010` | 16 | Memory Fill1 "PSC0" | GX command 2 |
| `0x1EF00020` | `0x10400020` | 16 | Memory Fill2 "PSC1" | GX command 2 |
| `0x1EF00030` | `0x10400030` | 4 | VRAM bank control | Bits 8-11 = bank[i] disabled |
| `0x1EF00034` | `0x10400034` | 4 | GPU Busy | Bit26=PSC0, bit27=PSC1, Bit30=PPF, Bit31=P3D |
| `0x1EF00050` | `0x10400050` | 4 | ? | Writes `0x22221200` on GPU init |
| `0x1EF00054` | `0x10400054` | 4 | ? | Writes `0xFF2` on GPU init |
| `0x1EF00064` | `0x10400064` | 0xC | Hotspot Profiling registers | |
| `0x1EF000C0` | `0x104000C0` | 4 | Backlight control | `0x0` allows off; `0x20000000` forces always on |
| `0x1EF00400` | `0x10400400` | 0x100 | Framebuffer Setup "PDC0" (top) | |
| `0x1EF00500` | `0x10400500` | 0x100 | Framebuffer Setup "PDC1" (bottom) | |
| `0x1EF00C00` | `0x10400C00` | ? | Transfer Engine "DMA" | |
| `0x1EF01000`–`0x1EF01C00` | `0x10401000`–`0x10401C00` | | GPU internal registers | Normally written via command list, not directly |
| `0x1EF01080` | `0x10401080` | 4 | ? | Writes `0x12345678` on GPU init |
| `0x1EF010C0` | `0x104010C0` | 4 | ? | Writes `0xFFFFFFF0` on GPU init |
| `0x1EF010D0` | `0x104010D0` | 4 | ? | Writes 1 on GPU init |
| `0x1EF014??` | `0x104014??` | 0x14 | "PPF" ? | |
| `0x1EF018E0` | `0x104018E0` | 0x14 | Command List "P3D" | |

### Memory Fill (PSC0/PSC1)

| User VA | Description |
|---|---|
| `0x1EF000X0` | Buffer start physaddr >> 3 |
| `0x1EF000X4` | Buffer end physaddr >> 3 |
| `0x1EF000X8` | Fill value |
| `0x1EF000XC` | Control: bit0 start/busy, bit1 finished, bits 8-9 fill-width (`0`=16bit, `1`=`3`=24bit, `2`=32bit) |

- Triggered by setting bit0; aborts any running fill on that unit. On completion hardware clears bit0, sets bit1, fires interrupt PSC0. Addresses must be in VRAM. Used by GX SetMemoryFill.

### Hotspot Profiling (`0x1EF00064`)

- `0x1EF00064` bit0: enable. `0x1EF00068`: `0x0000FFFF` interval count, `0xFFFF0000` interval length − 1. `0x1EF0006C`: result FIFO.
- Count = 0 → runs until Result FIFO read once; counters reset on overflow. 8 pipeline-stage counters; per interval one stage's counter increments (sum equals interval count). Interval length = GPU clock cycles (GPU runs at 268 MHz). Interval length < 3 always increments first stage (untested note). Read FIFO 4 times; each u32 holds two u16 counters:
  - Word 0: array reads / vertex shader. Word 1: primitive setup-culling / rasterizer. Word 2: texture reads / lighting. Word 3: color combiners / framebuffer ops (mapping is educated guess).

### LCD Source Framebuffer Setup (PDC0/PDC1)

- All registers must be accessed with 32-bit operations. Naming follows physical display orientation (bottom screen in left hand, top in right). Timing fields are 12 bits each (u16 fields combined into one register are 12 bits).
- Horizontal order: `0x10 < 0x14 <= 0x60.LO <= 0x04 <= 0x60.HI <= 0x08 <= 0x0C <= 0x10`, `0x18 <= 0x60.LO`. Timing starts at HCount == 0; each register triggers a latch at HCount == value.
- Latched modes in order: HSync; back porch (min 16 pixel clocks); left border start; image start; right border start/image end; unknown sync; front porch (68 clock min).

| Offset | Name | Comments |
|---|---|---|
| `0x00` | HTotal | `HClock = PClock / (HTotal + 1)` |
| `0x04` | HStart | When image displays in visible region (reg `0x60`) |
| `0x08` | HBR | Right border start(?); does nothing but must be valid |
| `0x0C` | HPF | Front porch; image blanked, no pixels pushed |
| `0x10` | HSync | Needs ≥ one pixel clock |
| `0x14` | HPB | Back porch; must be ≥1 bigger than HSync |
| `0x18` | HBL | Left border trigger; must be ≤ HDisp start (reg `0x60` low u16) |
| `0x1C` | H Interrupt timing | Two u16s; IRQ asserted at HCount == low u16; GSP sets low u16 = HTotal so it never fires |
| `0x24` | VTotal | `VClock = PClock / (HTotal+1) / (VTotal+1)`; setting 494 → ~50.040660858 Hz ((268111856/24)/(450+1)/(494+1)) |
| `0x28` | ? | Vertical blanking interval; > HTotal skips vertical pixel data sync |
| `0x30` | ? | Total scanlines in pixel buffer |
| `0x34` | VDisp(?) | Displayed scanlines; if < VTotal rest slowly fade out |
| `0x38` | Vertical data offset(?) | Offsets screen upward if high enough |
| `0x40` | V Interrupt timing | Like `0x1C` but vs VCount/VTotal; VSync always fires at HCount == 0 |
| `0x48` | ??? | bit0 disables HSync, bit8 disables VSync; rest not writable |
| `0x4C` | Overscan filler color | 24 bits (top 8 ignored); fills region larger than framebuffer |
| `0x50` / `0x54` | HCount / VCount | Beam position counters |
| `0x5C` | ??? | low u16: image width (incl. offset?), high u16: image height (unused) |
| `0x60` | HDisp | low u16: image start, high u16: image end |
| `0x68` / `0x6C` | FB A first/second addr | Top screen: left eye 3D framebuffer |
| `0x70` | FB format | See framebuffer format |
| `0x74` | PDC control | bit0 enable; bit8 HBlank IRQ mask; bit9 VBlank IRQ mask; bit10 Error IRQ mask?; bit16 output enable? (0 = enabled) |
| `0x78` | FB select/status | bit0 next FB after VBlank; bit4 currently displaying; bit8 reset FIFO; bit16/17/18 HBlank/VBlank/Error IRQ ack (write 1) |
| `0x80` / `0x84` | Color LUT | Index (8-bit, write-only) / indexed element (24-bit RGB8 `0x00BBGGRR`; reading increments index) |
| `0x90` | FB stride | Bytes between rows, multiple of 8; 0 repeats first line; negative value VFlips image |
| `0x94` / `0x98` | FB B first/second addr | Top screen: right eye 3D; unused in bottom-screen userland |

Framebuffer format register (`0x70`): bits 2-0 color format; bits 5-4 interlacing (`0`=A none, `1`=AA scanline doubling, `2`=AB interlace, `3`=BA inverted; bottom screen always 0; top uses AB in 3D mode, A in 2D); bit6 alternative pixel output mode (bottom LCD: pixel/column doubling; top LCD: scanline doubling; 2DS: no effect top, shifts bottom 2 px right; GSP requires bit5=1 & bit6=0 for 3D); bits 9-8 DMA size (`0`=32 B, `1`=64 B, `2`=128 B, `3`=invalid — FCRAM bursts max 16 words, black screen); bits 31-16 unknown. GSP mode: bit5=0/bit6=1 → 2D (mode 0, default top); bit5=1/bit6=0 → 3D parallax barrier (mode 2); neither → full 240x800 top resolution (mode 1, default).

Color formats: `0` GL_RGBA8_OES, `1` GL_RGB8_OES, `2` GL_RGB565_OES, `3` GL_RGB5_A1_OES, `4` GL_RGBA4_OES; reverse byte order, MSBs first. Formats 5-7 blocked by GSP; behave as pixel-doubled RGBA8 in baremetal.

### Transfer Engine (DMA)

| Register | Description |
|---|---|
| `0x1EF00C00` | Input physical address >> 3 |
| `0x1EF00C04` | Output physical address >> 3 |
| `0x1EF00C08` | DisplayTransfer output width (bits 0-15) / height (16-31) |
| `0x1EF00C0C` | DisplayTransfer input width/height |
| `0x1EF00C10` | Transfer flags |
| `0x1EF00C18` | bit0 starts transfer; on completion bit0 unset, bit8 set |
| `0x1EF00C20` | TextureCopy total bytes |
| `0x1EF00C24` | TextureCopy input line width (0-15) / gap (16-31), 16-byte units |
| `0x1EF00C28` | TextureCopy output line width/gap |

Flags: bit0 vertical flip; bit1 linear→tiled; bit2 required crop bit (output width < input width); bit3 TextureCopy mode (overrides all); bit5 tiled→tiled (overrides); bits 10-8 input color format; bits 14-12 output color format; bit16 32x32 tiling (vs 8x8); bits 24-25 box-filter downscale (`0` none, `1` 2x1, `2` 2x2, `3` invalid).

- Tiled→linear: unswizzle, e.g. GPU framebuffer → LCD. Constraints: output ≤ input dims; width ≥ 64; height ≥ 16; width aligned 16 B for RGB8 else 8 B. Format conversions mostly work except to/from RGB8/RGBA8 combos lacking interrupt.
- Tiled→tiled: officially 2x2 downscale only (antialiasing/mipmaps); width ≥ 64, height ≥ 32, width aligned 64 B (RGB8/RGBA8) else 128 B.
- TextureCopy: raw copy, no conversion; control bits ignored except dimensions and bit2 (required with gaps). Size register = total bytes; gaps skipped per line, not counted in size. Line width/gap divided by 2 (example: left half of 32x32 RGB8: width `(16*24)>>4 = 24`, gap = width, size `1536`). Contiguous mode size ≥ 16; gap mode size ≥ 192, line width ≠ 0, else GPU hangs.

### Command List

| Register | Description |
|---|---|
| `0x1EF018E0` | Buffer size in bytes >> 3 |
| `0x1EF018E8` | Buffer physical address >> 3 |
| `0x1EF018F0` | bit0 enables processing; reset to 0 on completion |

Used by GX command 1. LCD framebuffers are drawn left-to-right, not top-to-bottom. With 3D slider off, left/right addresses are normally set equal; separate addresses cause alternating display per frame. nngxInitialize top-screen init values: `0x1EF00400 = 0x1C2`, `0x1EF00404 = 0xD1`, `0x1EF00408 = 0x1C1`, `0x1EF0040C = 0x1C1`, `0x1EF00410 = 0`, `0x1EF00414 = 0xCF`, `0x1EF00418 = 0xD1`, `0x1EF0041C = 0x1C501C1`, `0x1EF00420 = 0x10000`, `0x1EF00424 = 0x19D`, `0x1EF00428 = 2`, `0x1EF0042C = 0x1C2`, `0x1EF00430 = 0x1C2`, `0x1EF00434 = 0x1C2`, `0x1EF00438 = 1`, `0x1EF0043C = 2`, `0x1EF00440 = 0x1960192`, `0x1EF00444 = 0`, `0x1EF00448 = 0`, `0x1EF0045C = 0x19000F0`, `0x1EF00460 = 0x1c100d1`, `0x1EF00464 = 0x1920002`, `0x1EF00470 = 0x80340`, `0x1EF0049C = 0`; also `0x1EF00468 = 0x18300000` and `0x1EF0046C = 0x18300000` (later changed by GSP), `0x1EF00494/0x1EF00498 = 0x18300000`, `0x1EF00478 = 1` (reads as 0), `0x1EF00474 = 0x10501`.

## GSP Shared Memory

Stores interrupt, framebuffer, and GX command data.

- **Interrupt queue**: `sharedMemBase + (clientID * 0x40)`. Bytes: `0x0` save offset; `0x1` count (max `0x20` PDC, `0x34` others); `0x2` missed other interrupts (set to 1 when 0 and count ≥ `0x34`); `0x3` flags (bit0 = skip PDC); `0x4-0x7` missed PDC0; `0x8-0xB` missed PDC1; `0xC-0x3F` interrupt list u8 (`0`=PSC0, `1`=PSC1, `2`=PDC0/VBlankTop, `3`=PDC1/VBlankBottom, `4`=PPF, `5`=P3D, `6`=DMA). GSP fills list then triggers event registered via RegisterInterruptRelayQueue. PDC interrupts go to all processes; others only to the rendering-rights process. Memory Fill with both buffers → only PSC0 dispatched.
- **Framebuffer info**: top LCD at `sharedMemBase + 0x200 + (clientID * 0x80)`; bottom LCD at `sharedMemBase + 0x240 + (clientID * 0x80)`. Header: byte 0 entry index, byte 1 flags (bit0 = new data), bytes 3-2 padding. Structure words: 0 active FB (0 first/1 second), 1 left FB VA, 2 right FB VA (top only), 3 stride (offset `0x90`), 4 format, 5 status (offset `0x78`), 6 ? "Attribute". Protocol: app sets index `(index+1) & 1`, writes entry, sets flag 1; GSP loads after GX commands 3/4 finish, clears flag, writes LCD registers (and auto-toggles active FB even when shared data not updated). Two `0x1C`-byte entries at `framebufferinfo+4`.
- **GX command queue**: `sharedMemBase + 0x800 + (clientID * 0x200)`; header + at most 15 entries. Header bytes: 0 index of command to process (GSP increments before handling); 1 total commands (app increments on add, GSP decrements); 2 status (`0x1` halted, `0x80` error); 3 bit0 halts processing until client resets and calls TriggerCmdReqQueue; bytes 7-4 result code of last failed command. TriggerCmdReqQueue after adding (official code when total == 1).
- **Command entries**: 8 words; header word: byte 0 command ID; byte 2 bit0 stops further processing; byte 3 set = fail if GSP busy with any command, else only same kind. Parameters are VAs (linear, QTM or VRAM; alignment constraints apply).

| Command | ID | Key parameters |
|---|---|---|
| RequestDMA | `0x00` | src, dst, size; word 7 flush source (`0`/`1`). VRAM dst → GSP inserts itself as destination process; flush via svcFlushProcessDataCache when src above VRAM. Requires rendering rights |
| ProcessCommandList | `0x01` | buffer addr, size; word 3 update gas additive blend results; word 7 flush. Sets Command List registers; addr/size 8-byte aligned else PA 0 |
| MemoryFill | `0x02` | buf0 start/value/end (words 1-3), buf1 (4-6), word 7 `Control0 \| (Control1 << 16)`. 8-byte aligned, linear/QTM/VRAM else error `0xE0E02BF5` (GSP_INVALID_ADDRESS); start < end required; start 0 skips buffer |
| DisplayTransfer | `0x03` | src, dst, src dims, dst dims, flags (word 5). No error checking; unaligned → PA 0 |
| TextureCopy | `0x04` | src, dst, size; word 4 `line width \| (gap << 16)`, word 5 same for dst, word 6 flags. GSP does not enforce flags bit3. 8-byte aligned else PA 0 |
| FlushCacheRegions | `0x05` | up to 3 buffer addr/size pairs. Calls svcFlushProcessDataCache per buffer; size 0 skipped; error stops processing. No rendering rights → `0xD8202A06` (GSP_NO_RIGHT) |

**Bugs**: DMA request semaphore for CDMA never released on failure paths — with cache flushing GSP errors silently → DMA deadlock. For commands other than RequestDMA/ProcessCommandList, GSP sets busy flags before executing; if interrupts never fire (invalid params), busy flags never reset, blocking future same-kind commands.

## Video Capture

Procedure for capturing video signal of upper/lower screens (found by 3DBrew user Matyapiro31).

**Lower screen dump test points** (front of board):

| TP | Signal | TP | Signal | TP | Signal |
|---|---|---|---|---|---|
| 184 (CN2-31) | R0 | 186 (CN2-39) | G0 | 188 (CN1-34) | B0 |
| 178 (CN2-32) | R1 | 180 (CN2-40) | G1 | 182 (CN1-33) | B1 |
| 172 (CN2-33) | R2 | 174 (CN1-40) | G2 | 176 (CN1-32) | B2 |
| 166 (CN2-34) | R3 | 168 above 180 (CN1-39) | G3 | 170 (CN1-31) | B3 |
| 183 (CN2-35) | R4 | 185 (CN1-38) | G4 | 187 (CN1-30) | B4 |
| 177 (CN2-36) | R5 | 179 (CN1-37) | G5 | 181 (CN1-29) | B5 |
| 171 (CN2-37) | R6 | 173 below 179 (CN1-36) | G6 | 175 (CN1-28) | B6 |
| 165 (CN2-38) | R7 | 167 (CN1-35) | G7 | 169 (CN1-27) | B7 |

Sync/clock TPs: CLK = TP 189 (CN2-30), VSYNC = TP 191 (CN2-28), HSYNC = TP 190 (CN2-27).

- Captured at 50 MHz sample rate on a DE10-NANO FPGA with Intel signal tap and ~25 cm parallel wires soldered to EU-O3DS TPs. Full plot ≈ 2.6 ms; clock detail plot 1.28 µs. VCD viewable with GTK Wave. Commercial/other hardware links: 3DSCapture (DS), Nisetro Capture DS/DSi/3DS/New3DS/New3DS XL, Loopy's USB/HDMI devices.

## LCD Registers

Other formerly-documented registers now at GPU Registers.

| Name | Physical | Process VA | Kernel VA | Width |
|---|---|---|---|---|
| Parallax barrier enable | `0x10202000` | `0x1ED02000` | `0xFFFD6000` | `0x4` |
| Parallax barrier PWM | `0x10202004` | `0x1ED02004` | `0xFFFD6004` | `0x4` |
| LCD status | `0x10202008` | `0x1ED02008` | `0xFFFD6008` | `0x4` |
| LCD clock disable | `0x1020200C` | `0x1ED0200C` | `0xFFFD600C` | `0x4` |
| ? | `0x10202010` | `0x1ED02010` | `0xFFFD6010` | `0x4` |
| LCD reset | `0x10202014` | `0x1ED02014` | `0xFFFD6014` | `0x4` |
| Top Screen LCD Configuration | `0x10202200` | `0x1ED02200` | `0xFFFD6200` | `0x600` |
| Bottom Screen LCD Configuration | `0x10202A00` | `0x1ED02A00` | `0xFFFD6A00` | `0x600` |
| ? | `0x10203200` | `0x1ED03200` | `0xFFFD7200` | `0x40` |

- On screen-init (error screen), Boot11 sets `0x10202004` to `0xA390A39`.
- LCD configuration block: `0x00` flags (bit0 ABL on; bits 8-9 control dither); `0x04` fill color (bits 7-0 R, 15-8 G, 23-16 B, bit24 enable — solid color replaces framebuffer); `0x10` ABL area (X begin/end, Y begin/end at +0x00/0x04/0x08/0x0C, coordinates refer to 90°-rotated screens); `0x20` GTH ratio; `0x24` min GTH; `0x28` MinMax; `0x2C` ExMax; `0x30` inertia; `0x38` MinRS; `0x3C` MaxRS; `0x40` backlight level (bits 9-0 PWM duty, 0 = off); `0x44` backlight interval (bits 9-0 PWM interval − 1, bit16 LCD enable, bit17 RS on(?), bit18 ? — on old 2DS disabling top LCD does nothing, bottom affects both; bit18 darkens screen); `0x60` dither (0x20); `0x80` LutListRS (0x24); `0xF0` ? (0xC); `0x100` LCD calibration data from `nand:/ro/sys/HWCAL0.dat` offset `0x77C` (N3DS only; zero-filled and not writable on old3DS); `0x200` ? (0x400).

## MTX Registers

Control how framebuffer data is DMA'd from the DS GPU and configure the upscaling matrix. Physical address = virtual address − `0xEB00000`.

| VAddress | Name | Width |
|---|---|---|
| `0x1EC1x000` | MTX_CNT | 4 |
| `0x1EC1x004` | MTX_SIZE | 4 |
| `0x1EC1x008` | MTX_ACK | 4 |
| `0x1EC1x00C` | MTX_IE | 4 |
| `0x1EC1x020` | ??? | 4 |

- **Matrix units**: two units — `+0x200` vertical (Y) scaling, `+0x300` horizontal (X) scaling. Each: `0x1EC1xn00` KRN_WIDTH (kernel width − 1, 1 ≤ width ≤ 8, pixels per batch); `0x1EC1xn04` KRN_PATTERN_BITS (bit per batch iteration → read new pixel; 8-bit value written with 32-bit write; bits past KRN_WIDTH ignored); `0x1EC1xn40` KRN_MTX (0xC0 bytes, `int kerneldata[6][8]`, height always 6).
- **MTX_CNT**: bit0 enable; bit1 enable vertical matrix; bit2 enable horizontal matrix; bits 8-9 input pixel mode (`0`=4-byte, `1`=3-byte, `2`/`3`=2-byte color); bits 10-11 output rotation (`0` normal, `1` 90° CW, `2` 180°, `3` 270°); bit12 GPU tiling (output w/h multiples of 8); bit15 start (raises MTX interrupt 0); bit16 data-still-available flag (?).
- **MTX_SIZE**: bits 0-8 output width − 1 (1..512); bits 16-25 output height − 1 (1..512).
- **MTX_ACK**: read returns pending interrupts; write acks set bits. Bit0 FIFO ready (start DMA signal); bit1 FIFO overrun (DMA too slow); bit2 FIFO underrun (on VBlank).
- **MTX_IE**: interrupt enable for the above.

## GPU Internal Registers

Redirect to GPU:Internal Registers.

## GSPGPU

Redirect to GSP_Services#GSPGPU.

## GSPLCD

Redirect to GSP_Services#GSPLCD.

## GX Commands

Redirect to GSP Shared Memory.

## GPU Registers

Redirect to Category:GPU.

## GSP

Redirect to GSP_Services.