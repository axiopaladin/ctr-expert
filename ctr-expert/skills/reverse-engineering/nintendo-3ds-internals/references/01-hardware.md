# 3DS Hardware, Pinouts and Calibration

## Hardware calibration

File format: a `0x200`-big header (actual header only `0x30` bytes, rest zerofilled), plus data whose size is indicated in the header.

### Header

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x4` | Magic `"CCAL"` |
| `0x4` | `0x4` | Version |
| `0x8` | `0x4` | Data size, always `0x7D0` |
| `0xC` | `0x1` | Model version (?) |
| `0xD` | `0x1` | CAL revision (incremented each time the CAL file is updated) |
| `0xE` | `0x2` | Bitmask of successful Aging tests |
| `0x10` | `0x20` | Signature of the data section. HMACSHA256 always, except SHA256 on: devunits, PARTNER-DEBUGGER, PARTNER-CAPTURE, the SNAKE counterparts of the above, SNAKE-IS-DEBUGGER |
| `0x30` | `0x1D0` | Zerofilled, padding for the 512 byte block size |

### Aging masks

| Bit | Description |
|---|---|
| `0` | FCRAM |
| `1` | LCD "flicker"/contrast (always successful) |
| `2` | Camera |
| `3` | Touch panel (always successful) |
| `4` | Circle pad (analog stick) |
| `5` | Codec |
| `6` | Gyroscope |
| `7` | RTC |
| `8` | Accelerometer |
| `9` | Surround |
| `A` | Adaptive BackLight (ABL) |
| `B` | 3D screen (ULCD) |
| `C` | Backlight PWM |
| `D` | Analog stick A (???) |
| `E` | Camera extensions |
| `F` | Adaptive BackLight (ABL) in legacy (DSi/GBA) mode |

### Data blocks

| Offset | Size | ConfigInfoBlk | Since version | Description |
|---|---|---|---|---|
| `0x00` | `0x10` | `0x00040000` | | Touch panel |
| `0x14` | `0x08` | ??? | | Circle pad |
| `0x20` | `2*` | `0x00050000` | | Display panel contrast |
| `0x24` | `1*` | `0x00010000` | | RTC |
| `0x28` | `1*` | `0x00030000` | | DSPRAM related |
| `0x30` | `0x8A` | ??? | | Camera position |
| `0xBC` | `0x12` | `0x00040002` | | Gyroscope |
| `0xD0` | `0xC` | `0x00040003` | | Accelerometer |
| `0xE0` | `0x134` | `0x00020000` | ??? | Codec |
| `0x218` | `0x06` | `0x00050007` | `0x10` | Programmable Infrared Transmitter (PIT) |
| `0x220` | `0x214` | `0x00070000` | `0x7` | 3D filters |
| `0x440` | `0x20` | `0x00050003` | `0x8` | Adaptive BackLight / Power saving mode |
| `0x470` | `0x20` | `0x00050005` | `0xA` | ??? |
| `0x4A0` | `0x38` | `0x00050002` | `0xB` | Backlight PWM |
| `0x4E0` | `0x18` | ??? | | Circle pad extra |
| `0x500` | `0xC` | ??? | | ??? |
| `0x510` | `0x20` | `0x00050004` | `0x8` | ??? |
| `0x540` | `0x08` | `0x00120000` | `0x7` | MCU |
| `0x550` | `0x02` | `0x00050006` | `0x9` | 3D screen (ULCD) delay |
| `0x560` | `0x08` | `0x00070002` | `0xD` | Microphone echo cancellation |
| `0x570` | `0x10C` | `0x00050008` | `0xF` | Power saving mode (ABL) extra |
| `0x680` | `0x08` | `0x00040004` | `0xF` | CStick (Right stick) |
| `0x690` | `0x18` | `0x00180001` | `0x12` | Quad Tracking Module (QTM) |

### Data block formats

**Touch** — maps touch ADC values to display pixel co-ordinates: `[4096, 4096] --> [320, 240]`, i.e. `[RawX, RawY] --> [PointX, PointY]`. `[PointX0, PointY0]` is usually ~25% from the top-left corner, `[PointX1, PointY1]` ~25% from the bottom-right, because the touch film distorts outside that rectangle.

| Offset | Declaration |
|---|---|
| `0x00` | s16 RawX0 |
| `0x02` | s16 RawY0 |
| `0x04` | s16 PointX0 |
| `0x06` | s16 PointY0 |
| `0x08` | s16 RawX1 |
| `0x0A` | s16 RawY1 |
| `0x0C` | s16 PointX1 |
| `0x0E` | s16 PointY1 |

**Circle pad** — centering position (other settings in circle pad extra).

| Offset | Declaration | Description |
|---|---|---|
| `0x00` | s16 CenterX | Raw analog values corresponding to zero input position |
| `0x02` | s16 CenterY | |

**Screen flicker** — written to MCU register `0x03` and `0x04`; both set the display contrast voltage.

| Offset | Declaration | Description |
|---|---|---|
| `0` | u8 FlickerTop | Contrast voltage |
| `1` | u8 FlickerBottom | |
| `2*` | | Inline checksum, low byte, NOT THIS[0] |
| `3*` | | Checksum high byte, THIS[1] |

**RTC**

| Offset | Declaration | Description |
|---|---|---|
| `0` | u8 CompensationValue | (???) |
| `1*` | | Checksum byte, NOT THIS[0] |

**Camera position**

| Offset | Declaration |
|---|---|
| `0x00` | u32 flags |
| `0x04` | float scale |
| `0x08` | float RotationZ |
| `0x0C` | float TranslationX |
| `0x10` | float TranslationY |
| `0x14` | float RotationX |
| `0x18` | float RotationY |
| `0x1C` | float ViewAngleRight |
| `0x20` | float ViewAngleLeft |
| `0x24` | float ChartDistance(???) |
| `0x28` | float CameraDistance |
| `0x2C` | s16 ImageWidth |
| `0x2E` | s16 ImageHeight |
| `0x30` | u8 reserved[0x10] |
| `0x40` | u8 ???[0x40] |
| `0x80` | s16 aeBaseTarget(???) |
| `0x82` | s16 kRL |
| `0x84` | s16 kGL |
| `0x86` | s16 kBL |
| `0x88` | s16 ccmPosition |

**Gyro**

| Offset | Declaration |
|---|---|
| `0x00` | s16 ZeroX |
| `0x02` | s16 PlusX |
| `0x04` | s16 MinusX |
| `0x06` | s16 ZeroY |
| `0x08` | s16 PlusY |
| `0x0A` | s16 MinusY |
| `0x0C` | s16 ZeroZ |
| `0x0E` | s16 PlusZ |
| `0x10` | s16 MinusZ |

**Accel**

| Offset | Declaration |
|---|---|
| `0x00` | s16 OffsetX |
| `0x02` | s16 ScaleX |
| `0x04` | s16 OffsetY |
| `0x06` | s16 ScaleY |
| `0x08` | s16 OffsetZ |
| `0x0A` | s16 ScaleZ |

**CDC**

| Offset | Declaration | Description |
|---|---|---|
| `0x00` | u8 DriverGainHP | Headphone gain |
| `0x01` | u8 DriverGainSP | Speaker gain |
| `0x02` | u8 AnalogVolumeHP | |
| `0x03` | u8 AnalogVolumeSP | |
| `0x04` | s8 ShutterVolume[2] | |
| `0x06` | u8 MicrophoneBias | Capacitive microphone bias voltage |
| `0x07` | u8 QuickCharge | (???) |
| `0x08` | u8 PGA_GAIN | ??? (microphone gain) |
| `0x09` | u8 reserved[3] | |
| `0x0C` | s16 FilterHP32[3*5] | Headphone filter for 32728.49Hz sampling rate |
| `0x2A` | s16 FilterHP47[3*5] | Headphone filter for 47605Hz sampling rate |
| `0x48` | s16 FilterSP32[3*5] | Speaker filter for 32728.49Hz sampling rate |
| `0x66` | s16 FilterSP47[3*5] | Speaker filter for 47605Hz sampling rate |
| `0x84` | s16 FilterMic32[(1+2)+((1+4)*5)] | Microphone filter for 32728.49Hz sampling rate |
| `0xBC` | s16 FilterMic47[(1+2)+((1+4)*5)] | Microphone filter for 47605Hz sampling rate |
| `0xF4` | s16 FilterFree[(1+2)+((1+4)*5)] | Unknown |
| `0x12C` | u8 AnalogInterval | |
| `0x12D` | u8 AnalogStabilize | |
| `0x12E` | u8 AnalogPrecharge | |
| `0x12F` | u8 AnalogSense | |
| `0x130` | u8 AnalogDebounce | |
| `0x131` | u8 Analog_XP_Pullup | |
| `0x132` | u8 YM_Driver | ??? (circle-pad or touch panel related?) |
| `0x133` | u8 reserved | |

**PIT**

| Offset | Declaration |
|---|---|
| `0x00` | u16 VisibleFactor |
| `0x02` | u16 IRFactor |

**3D filters**

| Offset | Declaration |
|---|---|
| `0x00` | u16 SpecialFilter[0x100] |
| `0x200` | u32 IIRSurroundFilter[5] |

**ABL**

| Offset | Declaration |
|---|---|
| `0x00` | u32 DitherPattern |
| `0x04` | s16 StartX |
| `0x06` | s16 StartY |
| `0x08` | u16 SizeX |
| `0x0A` | u16 SizeY |
| `0x0C` | s16 GTH_Ratio |
| `0x0E` | u8 DitherMode |
| `0x0F` | u8 MinRS |
| `0x10` | u8 MaxRS |
| `0x11` | u8 MinGTH |
| `0x12` | u8 MinMax (???) |
| `0x13` | u8 ExMax (???) |
| `0x14` | u8 inertia |
| `0x15` | u8 LutListRS[9] |
| `0x1E` | u8 reserved[2] |

**BLPWM**

| Offset | Declaration |
|---|---|
| `0x00` | float coefficient[3][3] |
| `0x24` | u8 NumLevels |
| `0x25` | u8 padding |
| `0x26` | u16 brightnesses[7]; |
| `0x34` | u16 BaseDivisor |
| `0x36` | u16 MinimumBrightnessHw |

**Circle pad extra**

| Offset | Declaration |
|---|---|
| `0x00` | float ScaleX |
| `0x04` | float ScaleY |
| `0x08` | s16 MaxX |
| `0x0A` | s16 MinX |
| `0x0C` | s16 MaxY |
| `0x0E` | s16 MinY |
| `0x10` | s16 type |
| `0x12` | u8 unknown_padding[6] |

**MCU** — clamps the MCU's raw slider readings to comprehensible values.

| Offset | Declaration | Description |
|---|---|---|
| `0x00` | s16 SVR2_Min | Raw 3D volume slider values <= this map to 3D slider value 0.0 |
| `0x02` | s16 SVR2_Max | Raw 3D volume slider values >= this map to 3D slider value 1.0 |
| `0x04` | s16 VolumeSliderMin | Written to MCU reg `0x58`. Volume slider values <= this map to volume value `0x00` |
| `0x06` | s16 VolumeSliderMax | Written to MCU reg `0x59`. Volume slider values >= this map to volume value `0x3F` |

**ULCD delay** — VBlank events to wait before switching backlight curves after switching the parallax barrier (prevents jitter-caused mode switches); values usually 1 or 2.

| Offset | Declaration |
|---|---|
| `0x00` | u8 To2D |
| `0x01` | u8 To3D |

**Microphone echo cancel**

| Offset | Declaration |
|---|---|
| `0x00` | s8 params[8] |

**ABL extra**

| Offset | Declaration |
|---|---|
| `0x00` | u8 MaxInertia |
| `0x01` | u8 pad |
| `0x02` | u16 PWM_CNT_EX |
| `0x04` | u32 Histogram1 |
| `0x08` | u32 Histogram2 |
| `0x0C` | u32 adjust[0x40] |

**CStick**

| Offset | Declaration |
|---|---|
| `0x00` | u8 ThinningCountX(???) |
| `0x01` | u8 ThinningCountY(???) |
| `0x02` | u16 reserved[3] |

**QTM**

| Offset | Declaration |
|---|---|
| `0x00` | float DivisorAtZero (???) |
| `0x04` | float TranslationX |
| `0x08` | float TranslationY |
| `0x0C` | float RotationZ |
| `0x10` | float HorizontalAngle |
| `0x14` | float OptimalDistance |

### Reading

If `0x1FF81006` is 3, 4, 7, 8 or 9, calibration data is read from the EEPROM using the `i2c:EEP` service command `0x001000C0`, offset `0x000` for HWCAL0 and `0x800` for HWCAL1. Otherwise it is read from `CTRNAND:/ro/sys/HWCAL(0|1).dat`.

## Hardware

### Common hardware

| Type | Description |
|---|---|
| ARM11 Processor Core | Old3DS: ARM11 2x MPCore & 2x VFPv2 Co-Processor 268MHz (`268,111,856.0` ± 2-32 Hz, exactly twice the ARM9 clock). New3DS: 4x MPCore, 4x VFPv2, up to 804MHz; optional 2MB L2 cache |
| ARM9 Processor Core | ARM946 134MHz (`134,055,927.9` ± 2-32 Hz) |
| GPU | DMP PICA 268MHz |
| VRAM | 6 MB within SoC |
| Top screen | 800x240, only 400 usable pixels per eye per line |
| Bottom screen | 320x240, resistive touch overlay |
| DSP | CEVA TeakLite, 134MHz, 24ch 32728Hz sampling rates |

New3DS exclusives can clock the CPU at 804MHz, limited to the running app/app cores (timed via `svcGetSystemTick` around a long idle loop; the tick counter runs at 268MHz in this mode). On New3DS, Home Menu runs at 804MHz; everything else at 268MHz unless the app(let) has the required flag. New3DS hardware offers multiple clock-rate multipliers, but with official kernel code only 3x is available (code only implemented in the New3DS ARM11-kernel).

### Specifications

| Type | 3DS | 3DSXL | 2DS | N3DS | N3DSXL | N2DSXL |
|---|---|---|---|---|---|---|
| Model | CTR-001 | SPR-001 | FTR-001 | KTR-001 | RED-001 | JAN-001 |
| SoC | CPU CTR | CPU CTR A | CPU CTR B | CPU LGR A | CPU LGR A | CPU LGR A |
| FCRAM | 2x64MB Fujitsu MB82M8080-07L | Fujitsu MB82DBS16641 | Fujitsu MB82DBS1664 | ?? | Fujitsu MB82MK9A9A | Fujitsu MB82MK9A9A |
| Top Screen | 3.53 in, 3D | 4.88 in, 3D | 3.53 in cropped from a single panel | 3.88 in, 3D | 4.88 in, 3D | 4.88 in (?) |
| Bottom Screen | 3.00 in | 4.18 in | 3.00 in cropped from a single panel | 3.33 in | 4.18 in | 4.18 in (?) |
| Storage | Toshiba THGBM2G3P1FBAI8 1GB | varies by production date | Samsung KLM4G1YEQC 4GB (1.3GiB SLC mode) or Toshiba THGBMBG4P1KBAIT 2GB (MLC, ~1.8GiB usable) | Samsung KLM4G1FEPD 4GB | | |
| Speaker, Microphone, Circlepad, Touch controller | TI PAIC3010B 0AA37DW | ?? | TI AIC3010D 35AQ9NW | TI AIC3010B 39C4ETW | TI AIC3010D 48C01JW | ?? |
| Gyroscope | Invensense ITG-3270 MEMS Gyroscope | ?? | ?? | ?? | ?? | ?? |
| Accelerometer | ST Micro 2048 33DH X1MAQ, model LIS331DH | ?? | ?? | ?? | ?? | ?? |
| Infrared IC | NXP S750 0803 TSD031C | ?? | ?? | ?? | NXP S750 1603 TSD438C | NXP S750 0210 TSD651C |
| Custom Microcontroller | Renesas UC CTR | ?? | Renesas UC CTR 324KM47 KG10 | Renesas UC KTR | Renesas UC KTR 442KM13 TK14 | ?? |
| PMIC? | TI 93045A4 OAAH86W | ?? | ?? | TI 93045A4 38A6TYW G2 | TI 93045A4 49AF3NW G2 | TI 93045A4 72ASRHW G2 |
| Charging IC | CKP TI BQ24072 | | | | | |
| Wifi | Atheros AR6014 | ?? | ?? | ?? | Atheros AR6014G-AL1C | ?? |
| Wifi SPI Flash | Raw ID data: `20 58` | ?? | ?? | Raw ID data: `62 62` | ?? | ?? |

Wifi SPI Flash Raw ID data comes from command `0x9F`, RDID.

### FCRAM

One FCRAM (Fast Cycle RAM) IC, Fujitsu MB82M8080-07L, internally containing 2 dies branded MB81EDS516545 and MB82DBS08645. The MB81EDS516545 die is a CMOS FCRAM with LPDDR SDRAM interface, 512MBit storage, accessible in 64-bit format.

### SoC

The SoC is branded Nintendo 1048 0H and contains the CPU, GPU, DSP and VRAM. The CPU is a dual-core ARM11 at 268MHz: one core for system software (syscore), one for applications (appcore).

### GPU

Designed by Digital Media Professionals Inc. (DMP), codename PICA200, 268MHz, compatible with OpenGL ES 1.1. Features: per-fragment lighting ("Lighting Maestro"), hard/soft shadowing ("Shadow Maestro"), polygon subdivision ("Figure Maestro"), bump mapping and procedural textures ("Mapping Maestro"), gaseous object rendering ("Particle Maestro"). Three programmable vertex processors, plus a Primitive Engine (geometry shader unit, same ISA as vertex shaders, variable-size primitives) that can be disabled to act as a fourth vertex processor. Fragment lighting: the vertex shader outputs a per-vertex quaternion transforming to surface-local space, interpolated across screen space for dot products (e.g. light·normal), used as indices into programmable lookup tables; supports Blinn-Phong, Cook-Terrance, Ward, and microfacet-based BRDF models. Four texture units, the fourth exclusively for procedural texture generation.

### SDIO controller

Nintendo recommends SD cards up to 32 GB. The internal controller seems to support up to 2.199 TB (32-bit sector number); up to 2TB (AGI TF138) tested working. Larger cards increase boot time (64-128GB adds ~0.5-1.0 seconds). Format FAT32 with 64KB unit size for maximum compatibility.

| Capacity | Boot time (NEW2DS) | Boot time (OLD3DS) |
|---|---|---|
| No SD cards | 7 seconds | 8 seconds |
| 16GB | 10 seconds | 11 seconds |
| 64GB | 12 seconds | 11 seconds |
| 256GB | 19 seconds | 20 seconds |
| 2TB | 60 seconds | 60 seconds |

Tests on NEW2DS 11.16.0.49J and OLD3DS 11.15.0.47J; boot time is until the home menu appears after pressing power.

### NAND pinout

NAND dumping has been successful, but the image is encrypted. Pinout images exist for Normal, XL, 2DS, New 3DS, New 3DS XL models.

### WiFi dongle pinout

- SDIO (red): CLK, CMD, D0, D1, D2, D3
- DS-mode WiFi (yellow, proprietary): pins unknown
- I²C eeprom (blue): SCL, SDA
- SPI Flash (purple): CLK, CS#, SI, SO, WP#, NC

Interface for the 'NEW' WiFi module (based on Atheros AR6002), first included in DSi.

### Auxiliary Microcontroller (MCU)

Monitors HOME button, WiFi switch, 3D slider, volume control slider; controls LEDs and various power supplies via I²C to the PMIC. Two I²C buses: on one the SoC is master, on the other the MCU is master.

- MCU master I²C bus: MCU (master), Fuel Gauge, Accelerometer (slave address `0x18`), PMIC
- SoC master I²C bus: SoC (master), MCU, LCD, Camera, QTM (New3DS-only)

The MCU uses the RL78 ISA and some custom Special Function Registers.

## Serials

### Console Serial Numbers

Format: at least two letters followed by nine decimal digits; the ninth digit is a check digit (UPC algorithm).

Algorithm: `check digit = (10 - (((3 * evenSum) + oddSum) % 10)) % 10` — first digit is "odd"; odd group = odd-numbered positions, even group = even positions.

Example `CW404567772`: non-check digits `40456777`; Odds `4 + 4 + 6 + 7 = 21`; Evens `0 + 5 + 7 + 7 = 19`; `((3 * 19) + 21) % 10 = 8`, thus `10 - 8 = 2` = check digit.

First letter specifies the device, second the sales region; in some regions a third letter distinguishes factories.

| Model | Device Prefix (Retail) | Device Prefix (Dev/Test) |
|---|---|---|
| Wii | L | R |
| DSi | T | V |
| DSi XL/LL | W | D |
| Nintendo Zone Box | Z | N/A |
| Wii U | F/G | unknown |
| Wii U gamepad | J | J |
| 3DS | C | E |
| 3DS XL/LL | S | R |
| 2DS | A | P |
| New 3DS | Y | Y |
| New 3DS XL/LL | Q | Q |
| New 2DS XL/LL | N | N |

Some UK models include "UH" after the device model prefix. Test ("Panda") units sharing a retail prefix use 00 or 01 as the first two serial digits (00: New 3DS / New 3DS XL test units; 01: New 2DS XL test unit and press previews with dev titles deleted). Old 3DS development systems (Partner-CTR, IS-CTR-BOX, IS-SPR-BOX) use E/R prefixes with 90 (Partner-CTR) or 91 (IS-CTR-BOX, IS-SPR-BOX); the New 3DS development unit IS-SNAKE-BOX uses the Y prefix with 91. IS-CLOSER-BOX (New 3DS XL dev system) format unknown.

| Sales Region | Region Lock | Region Suffix |
|---|---|---|
| Japan | Japan | JE, JF, JH, JM |
| North America | North America | W |
| Brazil | North America | B |
| Middle East / Southeast Asia | North America | S |
| Europe | Europe | EE, EF, EH, EM |
| Australia | Europe | AF, AH, AG, AM |
| South Korea | Korea | KF, KH, KM |
| China (iQue) | China | CF, CH, CM |

### Console Models

| Device | Product Code |
|---|---|
| DS | NTR |
| DS lite | USG |
| DSi | TWL |
| DSi XL/LL | UTL |
| Wii U | WUP |
| 3DS | CTR |
| 3DS XL/LL | SPR |
| 2DS | FTR |
| New 3DS | KTR |
| New 3DS XL/LL | RED |
| New 2DS XL/LL | JAN |

### NCCH Product Code

Located in a NCCH's header (not its ExHeader). `CTR-P-CTAP` is the default generic product code; most NCCHs apart from the first in a title are CTR-P-CTAP. Nintendo-assigned format (not required to match, only length limit):

`[CTR/KTR]-[Category letter]-[Type][Identifier][Region]-[Sub ID]`

| Category letter | Description |
|---|---|
| P | Cartridge software, or downloadable versions |
| B | Cartridge demos |
| N | Digital-only releases, incl. system applications and applets |
| M | DLC |
| T | eShop Demos, excluding "special demos" (category N) |
| U | Patches for category P titles |

The sub ID applies only to DLC, demos, and local copies of Download Play titles: a 2-digit number associated with the Title ID Variation. Example: Japanese Ridge Racer 3D — product code `CTR-P-ARRJ`, serial `LNA-CTR-ARRJ-JPN`.

### Physical Serial

Format: `[Product][Retail/Demo]-[Platform]-[Type][Game ID][Region]-[Label Region]`

- Product (2): LN = Cartridge; MA = Instruction manual; TS = Game box; FA = Leaflet; MK = Quick-start Guide
- Retail/Demo (1): A = Retail; Z = Demo
- Platform (3): CTR = 3DS; KTR = New 3DS
- Type (1): A, B = retail; C = N3DS exclusive retail and default 'CTAP'; E = card 2 type retail cartridges; H = built in applications like Mii Maker; J = normal eShop Title; K = normal eShop Title?; S = 3D Classics; P = GBA eShop titles; T = NES eShop titles
- Identifier (2): Game ID (two alphanumeric characters)
- Region (1): E = English (US); P = PAL (Europe/Australia); J = Japanese (Japan); K = Korean (Korea); C = Chinese (China/Taiwan); Y = Multiple regions; W = Taiwan(?) (Taiwan/Hong Kong); Z = Multiple regions; A = All (region-free)
- Label Region (3): USA = United States; EUR = Europe; CAN = Canada (US version with additional French text on box); AUS = Australia; JPN = Japan; KOR = Korea; TWN = Taiw…onal"); CHN = China; UKV = United Kingdom ("United Kingdom version"); MDE = Saudi Arabia/U.A.E./Malaysia/Singapore ("Middle East")

Electronic Manuals store the product code at the end of the 'Health & Safety' section, sometimes in alternate forms:

- `CTR-[P/N/T/U]-[Type][Game ID][Region]-[Region]-[Digit]`
- `CTR-[Type][Game ID][Region]-[Region]-[Digit]`

[Region] is a three character region code like 'EUR' (not always present); [Digit] is usually '1' or '0', possibly revision or manual revision. These alternates appear only in the Home Menu manual, packaging and external labeling — not in the game's CXI.

### Back of Card Serial

Example `AREPY10111`, format `AAAABCDEEE`:

- A — Identifier (last 4 digits of product code)
- B — Production Month (numbers, then after Sep: X, Y, Z for Oct, Nov, Dec)
- C — Production Year (2010 + C, or 2020 + C if produced in that decade)
- D — Revision/Remaster Version (should match the main NCCH's Exheader Remaster Version)
- E — Production Run? (000-999); European demo/kiosk carts have "08B" or "08H"

## Pinouts

### CTR CPU B

Raw pad-map dump (color-coded in the original; orientation: triangle bottom right on the PCB). Signal identifiers appearing in the grid: G (ground), 3v3, 1v2, 1v8, CLK, CMD, D0-D7, IRQ, IRIRQ, IRTX, CS1, CSx, CSy, CS2, RST, DET, SCL, SDA, STRT, PADU, PADL, PADR, PADD, B, X, Y, L, SLCT, `3?`, `4?`, `5?`, and numerous `?` (unknown) pads. Legend categories: SoC clock crystal, RTC clock crystal, Gamecard, SDCARD SDIO, NAND SDIO, WIFI SDIO, SPI, I2C-1, I2C-2, I2C-3, Pad, FCRAM, Camera, WIFI, GPIO, LCD0 (small), LCD1 (big), CODEC0 (unknown), CODEC1 (unknown), MCU (unknown), POWER, Ground.

### UC CTR

The MCU most closely resembles an NEC (Renesas) 78K0R/Kx3-L 64-pin FBGA. Functional pin mapping is almost exactly the same, except the GPIO port assignment is almost completely different. Low port numbers mostly map to correct physical pins per the datasheet; around P7 and above the mapping is definitely altered. Orientation: Pin 1 marker in bottom left corner.

```
8 | + | G | TP75 | X | X | ?
7 | SCL | G | /RESET | ? | ? | +
6 | SDA | + | TP77 | TP76 | +
5 | ? | TP78 | PWRLED1 | CHRGLED
4 | G | G
3 | PWRBTN | BATTTHM
2 | PWRLED0 | HOMEBTN
1 | + | SCL | SDA | G
/ | A | B | C | D | E | F | G | H
```

Pin assignment (`und` = undocumented/custom; `SFR` = Special Function Register, bank 1, range `FFF00h`-`FFFFFh`; `ESR` = Extended Special Function Register, bank 2, range `F0000h`-`F0806h`; `/` = active low):

| TP | Pin | Port | Purpose |
|---|---|---|---|
| TP79 | A8 | EVdd | Digital voltage source input (positive) |
| TP74 | E7 | /RESET | Resets the MCU when grounded; also used when reprogramming |
| TP75 | E8 | FLMD0 | Flash mode(?) used when reprogramming with external programmer |
| TP76 | E6 | TOOL1 | Used when using an ICE or debugger |
| TP77 | D6 | TOOL0 | Multipurpose pin for reprogramming and debugging |
| A7 | SCL0 / P6.0 | DSi-side I2C SCL | |
| A6 | SDA0 / P6.1 | DSi-side I2C SDA | |
| E1 | SCL1 / ESR[510h].und | 3DS-side SCL | |
| F1 | SDA1 / ESR[510h].und | 3DS-side SDA | |
| F7 | /P0.1 | SocReset_n (one of the two SoC reset signals) | |
| G7 | /P0.0 | SocReset_n (one of the two SoC reset signals) | |
| | /P3.0 | Unknown. Probably resets something; poked in a similar pattern to the SoC reset signals | |
| | P5.0 | Toggles something (poked in conjunction with reset signals) | |
| | P2.0 | HOME button | |
| | P4.3 | Charging LED(?) | |
| | P5.1 | Charger "button" | |
| | P7.0 | ??? | |
| | P2.4 | BatteryChargeState (?) | |
| | P7.3 | Power button | |
| | P7.4 | WiFi button | |
| | P7.6 | External IRQ (MCU --> SoC) | |

### CODEC

Raw grid dump (signals: TOUCH, CPAD, MIC, JACK_R, JACK_L, SPEAKER1, SPEAKER2, CSx, CSy; G = ground, 3v3):

```
4? | 3v3 | 3? | 0? | ? | ? | G
3? | 5? | G | 1? | CSx | ? | G
G | 2? | 0? | G | 2? | CSy | SPEAKER1
TOUCH | TOUCH | 1? | G | G | G | G | G | G | SPEAKER1
TOUCH | TOUCH | G | G | G | G | G | G
CPAD | CPAD | G | G | G | G | G | G
G | G | G | G | G | G | SPEAKER2
MIC | G | G | G | G | G | G | G | SPEAKER2
JACK_R | G | G | G | G
3v3 | G | G | G | G
G | JACK_L | G | G
```

### LCD (old3DS bottom)

| Pin number | Name | Description |
|---|---|---|
| 01 | -6V | |
| 02 | 12V | |
| 03 | CLK | Pixel clock |
| 04 | /HBL | Horizontal blank (low while blanking) |
| 05 | /VBL | Vertical blank (low while blanking) |
| 06 | 2v2 | Loopback of pin 07? |
| 07 | 2v2 | Content latch? Shorting to ground or pin 06 "locks" screen memory while the screen still refreshes |
| 08 | GND | "chassi" ground |
| 09 | HCL | Horizontal clock |
| 10 | GND | "chassi" ground |
| 11 | BIAS 1 | Default ~ 4.5V - 4.8V; sets contrast |
| 12 | BIAS 2 | Usually matches BIAS 1; sets "flicker" |
| 13 | ??? | Might be a transistor? Shorted to ground if off, 2.36V if on |
| 14 | 6V | |
| 15 | ??? | Loopback of pin 14? Shorting with pin 14 or ground makes the 3DS turn off with a harsh pop sound |
| 16 | ??? | |
| 17 | ??? | |
| 18 [...] 25 | RED 0 [...] RED 7 | Red pixel bits |
| 26 | GND | "chassi" ground |
| 27 [...] 34 | BLUE 7 [...] BLUE 0 | Blue pixel bits |
| 35 | GND | "chassi" ground |
| 36 [...] 43 | GREEN 7 [...] GREEN 0 | Green pixel bits |

## Circle Pad Pro

Also known as CTR-009; sends commands to the console through the IR interface on the back of the console.

### IR Protocol

Communications use the `ir:USER` service with software-implemented obfuscation. The bitrate-value passed to IRUSER is `0x04`, hence the actual bps is 96000. Requests go via `IRUSER:SendIrnop`; responses come via `IRUSER:ReceiveIrnop` (or shared memory). Each request begins with a one-byte ID determining the request type.

**Request 1: Read Input** — Request (3 bytes):

| offset | Size | Description |
|---|---|---|
| `0x0` | `0x1` | Request ID (fixed value 1) |
| `0x1` | `0x1` | Response period in ms |
| `0x2` | `0x1` | Unknown |

Response (6 bytes), sent repeatedly per the specified period:

| offset | Size | Description |
|---|---|---|
| `0x0` | `0x1` | Response ID? Fixed value `0x10` |
| `0x1` | `0x3` | Right circle pad position: two little-endian 12-bit fields, first x-axis, second y-axis |
| `0x4` | `0x1` | bit[0:4] battery level? bit[5] ZL button, bit[6] ZR button, bit[7] R button; button bits are set when the button is NOT pressed |
| `0x5` | `0x1` | Unknown |

**Request 2: Read Calibration Data?** — Request (6 bytes):

| offset | Size | Description |
|---|---|---|
| `0x0` | `0x1` | Request ID (fixed value 2) |
| `0x1` | `0x1` | Expected response time in ms? |
| `0x2` | `0x2` | Data offset (aligned to `0x10`) |
| `0x4` | `0x2` | Data size (aligned to `0x10`) |

Response (5 bytes + requested size):

| offset | Size | Description |
|---|---|---|
| `0x0` | `0x1` | Response ID? Fixed value `0x11` |
| `0x1` | `0x2` | Data offset. Same as Request+0x2 |
| `0x3` | `0x2` | Data size. Same as Request+0x4 |
| `0x5` | data size | calibration data |

Calibration data:

| offset | Size | Description |
|---|---|---|
| `0x0` | `0x1` | Unknown |
| `0x1` | `0x3` | Right circle pad offset: two little-endian 12-bit fields, lower = x-axis, upper = y-axis |
| `0x4` | `0x4` | Right circle pad x-axis scale factor (floating-point) |
| `0x8` | `0x4` | Right circle pad y-axis scale factor (floating-point) |
| `0xC` | `0x3` | Unknown |
| `0xF` | `0x1` | CRC-8-CCITT over data above |

The Circle Pad Pro contains many calibration data sets; sets with an invalid CRC checksum should be ignored. Right circle pad position = subtract the calibration offset from the "Read Input" value, then multiply by the scaling factor; dividing by 8 gives a range similar to the left circle pad: `-0x9C` (bottom/left) to `0x9C` (top/right).

**Request 3** — Request (22 bytes?): ID fixed value 3, expected response time in ms?, then `...` = ?. Response (2 bytes?): ID fixed value `0x12`, then `0?`.

**Request 4: Reset Calibration Data?** — Request (3 bytes?): ID fixed value 4, expected response time in ms?, `?`. Response (2 bytes?): ID fixed value `0x13`, then `0?`.

**Request 5** — Request (2 bytes): ID fixed value 5, expected response time in ms?. Response (2 bytes?): ID fixed value `0x14`, then `?`.

## New 3DS

The "New 3DS" line (released 2014-2017) includes the New Nintendo 3DS, New Nintendo 3DS XL, and New Nintendo 2DS XL: improved internal hardware, an additional analog "nub" ("C-Stick"), ZL and ZR buttons, NFC for amiibo, a MicroSD slot (replacing the standard-size SD slot), and — on all but the New 2DS XL — head tracking via the internal camera to adjust the stereoscopic 3D effect.

Based on disassembly of sysmodules for code added/changed in the 8.0.0-18 update:

- FCRAM extended from 128MB to 256MB.
- Added another memory-block with size 4MB.

The JPN launch-day New3DS ships with 8.1.0-0_New3DS. New3DS has dedicated FIRM titles separate from old3DS FIRM titles; the New3DS FIRM pm-module always sets the New3DS TIDLow bitmask (the old3DS pm-module uses the input TIDLow directly), so New3DS can't boot old3DS FIRM this way. Old3DS applications on New3DS run under the New3DS FIRM with default New3DS FCRAM mem-region settings.

Product codes: New 3DS = KTR, New 3DS XL = RED. Per strings in system titles, the New3DS codename is likely "SNAKE".

JPN launch-day microSD pre-installs: Flipnote Studio 3D, JPN video app (video is just paper-airplanes), flipnote update title (v1.3), StreetPass Mii Plaza update title. Home Menu extdata exists on the microSD before first boot with system-setup.

## Peripherals

| Code | Peripheral |
|---|---|
| CTR-001 (region code) | Retail 3DS unit (EUR/JPN/USA/KOR/CHN/TWN) |
| CTR-001(-01) (region code) | Debug 3DS test unit (EUR/USA/JPN/AUS) |
| CTR-001(-04) (region code) | Kiosk 3DS unit (only 'EUR' spotted) |
| CTR-001(-06) | Louvre 'Audio Guide' 3DS unit (special debug units) |
| CTR-002 | AR cards pack |
| CTR-003 | 3DS/2DS battery pack |
| CTR-004 | 3DS stylus |
| CTR-005 | Retail game card |
| CTR-005(-01) | Developer flash card (same shape as regular CTR-005) |
| CTR-006 | Game box |
| CTR-006 (EUR) | European game box (slightly thicker than regular CTR-006) |
| CTR-007 | Charging cradle |
| CTR-008 | Developer flash card (large, clunky, replaceable save flash) |
| CTR-009 | Circle Pad Pro |
| CTR-010 | 3DS stand (bundled with Kid Icarus: Uprising) |
| CTR-012 | NFC adapter |
| NVL-001 | amiibo NFC tag |
| SPR-001 (region code) | Retail 3DS XL unit (EUR/JPN/USA/KOR/CHN/TWN) |
| SPR-001(-01) | Debug 3DS XL test unit |
| SPR-003 | (New) 3DS XL battery pack |
| SPR-004 | 3DS XL stylus |
| SPR-009 | Circle Pad Pro LL/XL |
| KTR-001 (region code) | Retail New 3DS unit (EUR/JPN/USA) |
| KTR-003 | New Nintendo 3DS battery |
| KTR-004 | New Nintendo 3DS Stylus |
| KTR-007 | New Nintendo 3DS Charging Cradle |
| KTR-009 | New Nintendo 3DS Front Cover Plate |
| KTR-010 | New Nintendo 3DS Back Cover Plate |
| RED-001 (region code) | Retail New Nintendo 3DS XL unit (EUR/JPN/USA) |
| RED-004 | New Nintendo 3DS XL Stylus |
| RED-007 | New Nintendo 3DS XL Charging Cradle |
| FTR-001 (region code) | Retail Nintendo 2DS unit (EUR/JPN/USA/KOR/CHN/TWN) |
| FTR-004 | 2DS stylus |
| JAN-001 (region code) | Retail New Nintendo 2DS XL unit (EUR/JPN/USA) |
| JAN-004 | New Nintendo 2DS XL stylus |
| WAP-002 | (New)3DS/2DS (XL) AC adapter |

## MAC Address

### List of known 3DS MAC prefixes

| MAC prefix | Found in model / version (region) |
|---|---|
| 04:03:D6 | |
| 18:2A:7B | |
| 2C:10:C1 | O3DS / Red (U) |
| 34:2F:BD | |
| 34:AF:2C | |
| 40:D2:8A | N3DS XL / Black (U) |
| 40:F4:07 | |
| 48:A5:E7 | |
| 58:2F:40 | |
| 68:BD:13 | |
| 58:BD:A3 | O3DS / Blue (U); O3DS / Zelda: OOT3D (E) |
| 5C:52:1E | |
| 60:6B:FF | |
| 64:B5:C6 | |
| 78:A2:A0 | |
| 7C:BB:8A | |
| 8C:CD:E8 | |
| 94:58:CB | |
| 98:41:5C | |
| 98:B6:E9 | |
| 9C:E6:35 | O3DS XL (J) |
| A4:38:CC | |
| A4:C0:E1 | O3DS / Blue (E) |
| B8:78:26 | |
| B8:8A:EC | |
| B8:AE:6E | O3DS XL / Zelda: Link Between Worlds (U) |
| CC:FB:65 | N3DS / White (E), launch day; N3DS XL / Zelda: Majora's Mask (E) |
| D8:6B:F7 | |
| DC:68:EB | |
| CC:9E:00 | |
| E0:0C:7F | O3DS / Zelda: OOT3D (E) |
| E0:F6:B5 | |
| EC:C4:0D | |

## Testpoints

- TP52: Powerbutton. Active low with pull-up.
- TP33 / TP34: I2C bus A, unknown.
- TP129 / TP130: I2C bus B, unknown.
- TP242: Clock signal, 32.7690kHz.
- TP149: Clock signal, ~47kHz.
- TP152: Clock signal, 16.7575MHz