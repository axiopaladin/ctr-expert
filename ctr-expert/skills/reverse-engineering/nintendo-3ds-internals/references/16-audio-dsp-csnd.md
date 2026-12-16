# 3DS Audio, DSP, CSND and Media

Compact technical reference compiled from 3dbrew wiki pages covering CSND, DSP, audio container formats (BCSAR, BCSTM, BCWAV, CSEQ, BCFNT, MPO) and related hardware registers (I2S, Y2R, MIC). All values below are exactly as documented; unknowns are marked.

## CSND Shared Memory

CSND (sound hardware) is driven via a shared-memory command chain.

**Type0 command structure** (per command entry):

| Index | Size | Description |
|---|---|---|
| `0x0` | 2 | Offset of next command in shared memory (when not `0xFFFF`) |
| `0x2` | 2 | CommandID |
| `0x4` | 1 | `0` when written by user process; CSND sets to `0x1` when finished (only for first command of chain at service-command offset) |
| `0x5` | 3 | Padding? |
| `0x8` | 4 | Low 5 bits = channel index; also command parameters |
| `0xC` | `0x14` | Command parameters |

**Type0 commands:**

- **`0x0`** — value `1` begins playback, `0` stops and resets channel CSND registers (must re-init before playing again).
- **`0x1`** — play/pause: `1` starts/resumes, `0` pauses.
- **`0x2`** — sets encoding field in channel CNT register (field cleared to zero first; same values as cmd `0xE`).
- **`0x3`** — address (4B) + byte-size (4B) of the *second* audio data block.
- **`0x4`** — looping value (1B, same as cmd `0xE`); only written if CNT bit15 is zero.
- **`0x5`** — clears/sets CNT bit7 (value=0 clears).
- **`0x6`** — same as cmd5 for CNT bit6; only if CNT bit15=0.
- **`0x7`** — duty (3 bits) into CNT bits 0–2 for PSG square wave: `0`=12.5%, `1`=25.0%, `2`=37.5%, `3`=50.0%, `4`=62.5%, `5`=75.0%, `6`=87.5%, `7`=0.0%.
- **`0x8`** — sample rate: s32 `(s32)(6.7027964E+07f / ((float)samplerate * 1.0f))` written to CNT high-u16.
- **`0x9`** — volumes: left (2B), right (2B), left capture (2B), right capture (2B).
- **`0xA`** — physical address (4B) + byte-size (4B) of the *first* audio data block.
- **`0xB`** — IMA-ADPCM state for first block: `channelslotregister+0x18 = (u16)cmdword[3] | ((cmdword[4] & 0xFF)<<16)`; `channelslotregister+0x1C = 0`.
- **`0xC`** — IMA-ADPCM state for second block: `channelslotregister+0x1C = (1<<31) | (u16)cmdword[3] | ((cmdword[4] & 0xFF)<<16)`.
- **`0xD`** — bit31 of `channelslotregister+0x1C`: `0` = disable ADPCM state reload for second block, `1` = enable.
- **`0xE`** — main channel init. Initializes CSND channel registers at `0x1EC03400 + (channel_index*0x20)`. Manual mode: plays first block endlessly ignoring size; one-shot: plays first block then stops; looping: first block once, then second forever. Block size read once (mode 3) or before each block (mode 1).
- **`0xF`** — like `0xE` plus duty (0x14, 4B) for PSG Tone channels (8–13); channel format set to PSG.
- **`0x10`** — like `0xF` without duty; presumably PSG Noise channels (14, 15).
- **`0x100`–`0x103`** — write bit15/bit0/bit1/bit2 of `(u16*)(0x1EC03800+16*X)`.
- **`0x104`** — `(u16*)(0x1EC03800+16*X+4) = -Y`.
- **`0x105`** — `(u32*)(0x1EC03800+16*X+8) = Y`, `(u32*)(0x1EC03800+16*X+12) = Z`.
- **`0x106`** — same as all of 0x100–0x105 combined.
- **`0x200`** — sends some interrupt to the DSP?
- **`0x300`** — CSND writes state info (incl. CSND register state) for each audio channel to shared memory.

**Cmd `0xE` parameter word `0x8`** (flags + timer): bits 5–0 channel index; bit 6 linear interpolation enable; bits 11–10 repeat mode (`0`=manual, `1`=normal looping, `2`=one-shot, `3`=looping with constant block size); bits 13–12 encoding (`0`=PCM8, `1`=PCM16, `2`=IMA-ADPCM, `3`=PSG, similar to DS); bit 14 playback enable; bits 31–16 sample rate clamped to `0x42`–`0xFFFF`. Bits 0–5 written as zero to CNT. PSG: channels 8–13 play 32-sample square tones (duty via cmd 0x7); channels 14–15 play noise.

**Word `0xC`/`0x10`**: left/right channel volume and left/right capture volume, each u16 clamped to `0x0`–`0x8000`.

**Offset1 entries** (updated by cmd 0x300 and address-register updates): byte `0x0` playing flag (`0`/`1`, zero when CNT bits 14–15 all-zero); `0x4` low 16 bits of `chanregisterslot+0x18`; `0x6` `(*(chanregisterslot+0x18) & 0x7F0000) >> 16`; `0x8` physical address of sample data currently being played.

## BCSAR

BCSAR (Binary CTR Sound ARchive) is the 3DS equivalent of Wii BRSAR (same purpose, different structures). Located in RomFS, usually `romfs:/sound/<name>.bcsar`; contains CSTM, CWSD, CSEQ, CWAV.

**Header:**

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x4` | MAGIC `CSAR` |
| `0x4` | `0x2` | BOM (`0xFEFF` = Big Endian, `0xFFFE` = Little Endian) |
| `0x6` | `0x2` | BCSAR header length |
| `0x8` | `0x4` | Version |
| `0xC` | `0x4` | Total BCSAR length from `0x0` |
| `0x10` | `0x4` | Main partition count (STRG+INFO+FILE = `0x03`) |
| `0x14`–`0x1C` | `0x4` | STRG: ref ID (always `0x2000`), location, length |
| `0x20`–`0x28` | `0x4` | INFO: ref ID (always `0x2001`), location, length |
| `0x2C`–`0x34` | `0x4` | FILE: ref ID (always `0x2002`), location, length |
| `0x38`, `0x3C` | `0x4` | Reserved for 4th main partition location/length |

**STRG partition** — file names: header magic `STRG` (`0x0`), length (`0x4`), string table magic `0x2400` (`0x8`), table at +8 (always `0x10`), lookup magic `0x2401` (`0x10`), lookup at +8 (`0x14`), filename count (`0x18`), string offset table (`0x1C`, `0xC * count` entries). Offset-table entry: type `0x1F01`, offset from end of STRG header (`sizeof 0x18`), buffer length incl. NUL. Lookup entry (`0x14` each): nonzero if contains data; bit test condition (index `(this >> 3)`, bit `(~this & 7)`, -1 unused); fail/success leaf indices (-1 unused); string lookup index; 3-byte LE Resource ID; resource type (`01`=sound, `02`=sound list, `03`=sound bank, `04`=sound player name?, `06`=sound group, `FF`=unused).

**INFO partition** — connects STRG names to FILE data. Header: magic `INFO`, length, then table ref IDs/pointers: Audio Table (`0x2100`), Set Table (`0x2104`), Bank Table (`0x2101`), WAV Archive Table (`0x2103`), Group Table (`0x2105`), Player Table (`0x2102`), FILE Table (`0x2106`), Unknown (`0x220B`). Blocks: 4-byte length, then array of `{u32 type, u32 offset relative to length field}`. Extended-info struct types: `0x2200` (Audio: sound player ID at `0x4`, extended info type/offset at `0xC`/`0x10`), `0x2204` (Set: first/last Sound ID, two ext-info type/offset pairs), `0x2206` (Bank: ext-info type/offset at `0x4`/`0x8`). Table IDs: `0x2200` Audio, `0x2204` Set, `0x2206` Bank, `0x2207` WAV Archive, `0x2208` Group, `0x2208` Player (as documented), `0x220A` FILE.

**FILE partition** — all audio data: magic `FILE`, length, `0x24` padding. Multiple FILE partitions exist; only the header's "main" FILE partition is referenced and it contains the sub FILE partitions. No table in FILE — INFO links names to data. Tools: vgmtoolbox Advanced Cutter/Offset Finder, 3DSUSoundArchiveTool, BCSAR View, Citric Composer.

## DSP Memory Region

Behavior may vary by DSP firmware. DSP ↔ application share two `0x8000`-byte areas at `0x1FF50000` and `0x1FF70000` (double-buffered). Each area holds 15 structures, located by reading DSP pipe channel 2, in order: frame count; input configurations; input status; input ADPCM coefficients; DSP configuration; DSP status; output samples; intermediate mix samples; compressor table; DSP debug statistics; unknown coefficients ×3; surround sound biquad filter 1; surround sound biquad filter 2.

The DSP has 24 individually configurable inputs, each producing three sets of 4 audio channels (two left, two right), feeding three intermediate mixers (two used for effects and aux).

- **Frame count**: first region frame count must be even, second odd; higher count = "current region"; firmware only responds if first frame count is 4.
- **Input config** (192 bytes, ×24): `0` u32 dirty flags; `4` f32[3][2][2] input gain (12 channels each); `52` f32 rate multiplier (`1.0x` = native); `56` u8 interpolation mode; `57` u8 polyphase filter select; `58` u16 (bit0 simple filter, bit1 biquad filter); `60` SimpleFilter; `64` BiquadFilter; `74` u16 dirty buffer bitmap; `76` Buffer[4] queue; `160` u16 active; `162` u16 sync count; `164` u32 play position; `172` u32 embedded-buffer physical address; `176` u32 sample count; `180` u16 format; `182` AdpcmData; `188` u16 (bit0 ADPCM updated, bit1 looping); `190` u16 buffer ID. 2-sample preprocessing delay, likely from interpolation.
- **Format u16**: bits 0–1 channels (`0,1,3`=mono, `2`=stereo); bits 2–3 codec (`0`=PCM8, `1`=PCM16, `2`=ADPCM); bit 5 fade.
- **Buffer**: `0` u32 phys addr; `4` u32 sample count; `8` AdpcmData; `14` ADPCM dirty; `15` looping; `16` u16 buffer ID.
- **AdpcmData**: `0` u8 predictor/scale; `2` s16 y[n-1]; `4` s16 y[n-2].
- **Simple filter** (single-pole, 6dB/oct): `0` s1.15 b0; `2` s1.15 a1 (negated).
- **Biquad** (two poles two zeros): `0` a2 (neg), `2` a1 (neg), `4` b2, `6` b1, `8` b0 — all s2.14.
- **Input status** (read-only, 12B ×24): `0` enabled; `1` dirty flag for buffer id; `2` u16 sync count; `4` u32 position; `8` u16 buffer id just started.
- **Input ADPCM coefficients**: 32B ×24; `0` s5.11[16].
- **DSP configuration**: delay effect (delay in audio frames, 160 samples/frame; feedback arm gain + single-pole filter); reverb (two comb filters + one all-pass).
- **DSP status** (read-only, 32B): `2` u16 dropped frames; rest unknown.
- **Output samples** (read-only, 640B, stereo): `0` s16[160] left; `320` s16[160] right (separate arrays).
- **Intermediate mix samples** (R/W, 5120B): PCM32, aux for ARM11 custom effects; internal firmware format quadraphonic; left/right interleaved: each IntermediateSample = s32 Left A, Right A, Left B, Right B.
- **Compressor table**: precomputed response-curve lookup.

## BCSTM

CTR Streams (CSTM). Similar to BCWAV but different INFO format, adds a SEEK block, and DATA samples are organized into blocks. Found in `rom:\sound\stream\` or inside a CSAR.

**Header**: magic `CSTM` (`0x0`), endianness `0xFEFF` little / `0xFFFE` big (`0x4`), header size `0x40` (`0x6`, Info block alignment), version `0x02000000` (`0x8`), file size (`0xC`), block count 3 (`0x10`), reserved (`0x12`), 12-byte sized references to Info (`0x14`), Seek (`0x20`), Data (`0x2C`) blocks (offsets relative to file start).

**Block header**: magic + size. Block types: `INFO`, `SEEK`, `DATA`.

**Info block**: header (`0x0`), stream info reference (`0x8`, rel. to this field), track info ref table ref (`0x10`) and channel info ref table ref (`0x18`) (rel. to stream info ref field), stream info (56B at `0x20`), then tables/entries, plus DSP or IMA ADPCM info entries depending on encoding. Aligned to `0x20`. Encoding: `0`=PCM8, `1`=PCM16, `2`=DSP ADPCM, `3`=IMA ADPCM.

**Stream info**: encoding (`0x0`), loop flag (`0x1`), channel count (`0x2`), sample rate (`0x4`), loop start/end frame (`0x8`/`0xC`), sample block count/size/sample count (`0x10`–`0x18`), last sample block size/sample count/padded size (`0x1C`–`0x24`), seek data size (`0x28`), seek interval sample count (`0x2C`), sample data reference (`0x30`, rel. to Data block data field).

**Track info**: volume (`0x0`), pan (`0x1`), channel index byte table reference (`0x4`, rel. to volume field), byte table (count + elements, padded to 4).

**Channel info**: ADPCM info reference (`0x0`, 8B, rel. to this field). DSP ADPCM info: param 32B (16-bit coefficients), context 6B, loop context 6B. DSP ADPCM context: 4-bit predictor + 4-bit scale (`0x0`), previous sample (`0x2`), second previous sample (`0x4`). IMA ADPCM info: context 4B + loop context 4B; IMA context: data (2B), table index (1B).

**Seek block** and **data block**: header + data (`size-8`), aligned to `0x20` (sample data too). Reference table: count + `count*8` references (rel. to count field). Sized reference: 8B reference + 4B size. Reference: type ID (`0x0`), offset (`0x4`, null = `0xFFFFFFFF`). Reference types: `0x0100` byte table, `0x0101` reference table, `0x0300` DSP ADPCM info, `0x0301` IMA ADPCM info, `0x1F00` sample data, `0x4000` info block, `0x4001` seek block, `0x4002` data block, `0x4100` stream info, `0x4101` track info, `0x4102` channel info. Tools: Isabelle Sound Editor, vgmstream, Every File Explorer.

## BCFNT

`.bcfnt` bitmap fonts. System font uses same format with magic `CFNU` and absolute in-memory offsets.

- **CFNT header**: magic `CFNT`/`CFNU`/`FFNT` (`0x0`), endianness (`0x4`), header size (`0x6`), version `0x03000000` (`0x8`), file size (`0xC`), block count (`0x10`).
- **FINF v3 (BCFNT)**: magic `FINF`, section size, font type (`0x8`), line feed (`0x9`), alter char index (`0xA`), default width 3B left/glyph/char (`0xC`), encoding (`0xF`), TGLP offset (`0x10`), CWDH offset (`0x14`), CMAP offset (`0x18`), height/width/ascent (`0x1C`–`0x1E`).
- **FINF v4 (BFFNT)**: font type (`0x8`), height (`0x9`), width (`0xA`), ascent (`0xB`), line feed (`0xC`, 2B), alter char index (`0xE`, 2B), default width (`0x10`), encoding (`0x13`), TGLP/CWDH/CMAP offsets (`0x14`–`0x1C`).
- **TGLP v3**: cell width/height (`0x8`/`0x9`), baseline position (`0xA`), max char width (`0xB`), sheet size (`0xC`), sheet count (`0x10`), image format (`0x12`, 0–13: RGBA8, RGB8, RGBA5551, RGB565, RGBA4, LA8, HILO8, L8, A8, LA4, L4, A4, ETC1, ETC1A4), columns/rows (`0x14`/`0x16`), sheet width/height (`0x18`/`0x1A`), sheet data offset (`0x1C`). v4 reorders: sheet count at `0xA`, baseline at `0x10`.
- **CMAP**: magic `CMAP`, code begin/end (`0x8`/`0xA`), mapping method (`0xC`: `0`=Direct, `1`=Table, `2`=Scan), next CMAP offset (`0x10`). Direct: one u16 IndexOffset. Table: u16 array (`CodeEnd - CodeBegin + 1`). Scan: u16 entry count, then pairs of u16 per entry.
- **CWDH**: start/end index (`0x8`/`0xA`), next CWDH offset (`0xC`), char widths 3B each (`0x10`, `3 * (End-Start+1)`).

Tool: https://github.com/ObsidianX/3dstools (BFFNT extractor/creator, PNG + JSON manifest).

## BCWAV

Binary CTR Wave files; analogous to Microsoft WAV (RIFF/WAVE → `fmt `+`data`; here CWAV header points to INFO struct and DATA struct).

**Header**: magic `CWAV` (`0x0`), endianness (`0x4`), header size `0x40` (`0x6`), version `0x02010000` (`0x8`), file size (`0xC`), block count 2 (`0x10`), reserved (`0x12`), Info block sized reference (`0x14`), Data block sized reference (`0x20`).

**Info block**: header (`0x0`), encoding (`0x8`: `0`=PCM8, `1`=PCM16, `2`=DSP ADPCM, `3`=IMA ADPCM), loop (`0x9`), sample rate (`0xC`), loop start/end frame (`0x10`/`0x14`), reserved (`0x18`), channel info reference table (`0x1C`) + entries; DSP or IMA ADPCM info entries per encoding. Aligned to `0x20`.

**Channel info**: samples reference (`0x0`, 8B, rel. to Data block data field), ADPCM info reference (`0x8`, rel. to samples reference field), reserved (`0x10`). DSP ADPCM info: param 32B (16-bit coefficients), context 6B (4-bit predictor + 4-bit scale, previous sample, second previous sample), loop context 6B. IMA ADPCM info: context 4B + loop context 4B (data 2B + table index 1B).

**Data block**: header + data, aligned to `0x20`. Reference/sized-reference formats as in BCSTM. Reference types: `0x0300` DSP ADPCM info, `0x0301` IMA ADPCM info, `0x1F00` sample data, `0x7000` info block, `0x7001` data block, `0x7100` channel info.

## MPO

MPO = Multi-Picture Object (CIPA spec DC-007). Nintendo's common format for 3D pictures: two JPG files concatenated, each with EXIF headers.

Nintendo EXIF tags include: `0x010F` Manufacturer = Nintendo; `0x0110` Camera = Nintendo 3DS; `0x011A`/`0x011B` X/YResolution = 72:1; `0x0128` ResolutionUnit = 2; `0x0131` Software (`00204` Camera EU, `00227` Mii Editor EU, `00955` KH3D EU); `0x0213` YCbCrPositioning = 2; `0x9000` ExifVersion = 0220; `0x9101` ComponentsConfiguration `[0x01,0x02,0x03,0x00]`; `0x927C` MakerNote (174 bytes); `0xA000` FlashPixVersion = 0100; `0xA001` ColorSpace = 1; `0xA002`/`0xA003` Pixel dimensions 640×480; `0x5041` InteroperabilityIndex = R98; `0x501B` ThumbnailData; `0x5023` ThumbnailCompression = 6; `0x0201` JPEGInterchangeFormat = 682; `0x5091`/`0x5090` chrominance/luminance tables (128B each).

**MakerNote**: TIFF Exif (big-endian); first 2 bytes IFD count (usually 2); IFD = 12-byte tag {tag, type, count/value, value/offset}. Nintendo IFDs: `0x1100` software-specific data (type 7, value if count 1 else offset), `0x1101` Nintendo 64-byte note (type 7, offset). Then 4 zero bytes, then pointed data.

**64-byte note** (little-endian): `0x00` magic `{'3','D','S','1'}`; `0x04` uint32 (1/2/4/5); `0x08` timestamp (seconds since 2000-01-01); `0x10` Title ID low (without last two letters); `0x14` flags; `0x18` console ID byte[4]; `0x28` 3D parallax float ([-52,54]); `0x30` category uint16 (`0x2000` man, `0x4000` woman, `0x1000` mii...); `0x32` filter.

## DSP Registers

| Old3DS | Name | Physical Address | Width |
|---|---|---|---|
| Yes | DSP_PDATA | `0x10203000` | 2 |
| Yes | DSP_PADR | `0x10203004` | 2 |
| Yes | DSP_PCFG | `0x10203008` | 2 |
| Yes | DSP_PSTS | `0x1020300C` | 2 |
| Yes | DSP_PSEM | `0x10203010` | 2 |
| Yes | DSP_PMASK | `0x10203014` | 2 |
| Yes | DSP_PCLEAR | `0x10203018` | 2 |
| Yes | DSP_SEM | `0x1020301C` | 2 |
| Yes | DSP_CMD0 | `0x10203020` | 2 |
| Yes | DSP_REP0 | `0x10203024` | 2 |
| Yes | DSP_CMD1 | `0x10203028` | 2 |
| Yes | DSP_REP1 | `0x1020302C` | 2 |
| Yes | DSP_CMD2 | `0x10203030` | 2 |
| Yes | DSP_REP2 | `0x10203034` | 2 |

- **DSP_PDATA**: data (one stage of 16-stage read FIFO).
- **DSP_PADR**: lower 16 bits of address in DSP memory (upper 16 via DMA register inside DSP).
- **DSP_PCFG** (R/W, 16-bit): bit 0 DSP reset (hold 1 for 8 DSP clks); bit 1 address auto-increment; bits 2–3 read data length (`0`=1 word, `1`=8, `2`=16, `3`=free-run); bit 4 read start flag; bits 5–11 interrupt enables (read FIFO full/not-empty, write FIFO full/empty, reply regs 0–2); bits 12–15 memory transfer (`0`=data memory, `1`=MMIO register, `5`=program memory).
- **DSP_PSTS**: bit 0 read transfer underway; bit 1 write transfer underway; bit 2 peripheral reset flag; bit 5 read FIFO full; bit 6 read FIFO not-empty (ARM11 may read DSP_PDATA); bit 7 write FIFO full; bit 8 write FIFO empty; bit 9 semaphore IRQ; bits 10–12 reply register 0–2 update flags; bits 13–15 command register 0–2 read flags. Reset behavior of bits 10–15 unknown.
- **DSP_PSEM/PMASK/PCLEAR/SEM**: DSP-to-ARM11 semaphore 0..15 flags / interrupt disable / clear.
- **DSP_CMDX**: command/data to DSP; **DSP_REPX**: reply/data from DSP.

## DSP AAC Decoder

Some DSP firmware versions (dumped from e.g. Pokémon X/Y, Rhythm Heaven Megamix) contain an AAC codec decoder. Interface via DSP binary pipe (pipe 3). Messages are `0x20` bytes, same format for requests and responses: `0x0` u16 mode (`0`=None, `1`=Decode AAC, `2`=Encode AAC); `0x2` DecoderCommand; `0x4` u32 result code; `0x8` 24-byte request/response data.

DecoderCommand enum: `0` Initialize, `1` DecodeEncode, `2` Shutdown, `3` LoadState, `4` SaveState.

**AAC decode request** (24B): `0x0` phys addr of input AAC stream; `0x4` input byte size; `0x8` output PCM16 phys addr (left channel); `0xC` output PCM16 phys addr (right channel); `0x10`/`0x14` unknown.

**Decode response** (24B): `0x0` sample rate enum (not numeric); `0x4` channel count (?); `0x8` size; `0xC`/`0x10` unknown; `0x14` decoded sample count (?).

**SampleRate enum**: `0`=48000Hz, `1`=44100Hz, `2`=32000Hz, `3`=24000Hz, `4`=22050Hz, `5`=16000Hz, `6`=12000Hz, `7`=11025Hz, `8`=8000Hz.

## DSP Binary

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x100` | RSA signature over bytes `0x100`–`0x300` |
| `0x100` | 4 | Magic `DSP1` |
| `0x104` | 4 | DSP binary size |
| `0x108` | 2 | Memory layout (bits 0–7 program ram, 8–15 data ram; regions always `0x8000` bytes, first at `0x1FF00000`, then `0x1FF08000`, ...; HW regs CFG11_SHAREDWRAM_32K_DATA / CFG11_SHAREDWRAM_32K_CODE at physical `0x10140000`, mapped `0x1EC40000`) |
| `0x10C` | 1 | ? |
| `0x10D` | 1 | Special segment memory type (`0`/`1`=`0x1FF00000` program+, `2`=`0x1FF40000` data+) |
| `0x10E` | 1 | Num segments (must be 1–10) |
| `0x10F` | 1 | Flags: bit0 = module calls DSP:RecvData on all three registers expecting reply 1; bit1 = load special segment |
| `0x110` | 4 | Special segment start address (16-bit words) |
| `0x114` | 4 | Special segment size (bytes) |
| `0x118` | 8 | Zero |
| `0x120` | `0x30*10` | Segment records |

With special-segment flag set, `0x214` bytes are read from CfgS:GetConfigInfoBlk8 block `0x70000` and copied there (zeroes on failure); purpose unknown. Segment record: `0` offset data; `4` start address in 16-bit words (< `0x20000` type 0, < `0x10000` types 1,2); `8` size; `15` memory type (`0`/`1`=program+, `2`=data+); `16` SHA256 hash (32B). Files normally end `*.cdc`.

## CSND Registers

`0x1EC03000` — ?

`0x1EC03400` — channel registers (process virtual). Each channel slot is `0x20` bytes: base = `0x1EC03400 + (channel_index*0x20)`. Offsets relative to slot (values written by Type0 cmd `0xE`):

| Offset | Size | Description |
|---|---|---|
| `0x0` | 2 | REG_CSNDCHANX_CNT; CSND writes `u16 (cmdword[2] & 0xFFFF)` |
| `0x2` | 2 | CSND writes `0 - (cmdword[2]>>16)` |
| `0x4`, `0x6` | 2 | CSND writes 0 |
| `0x8` | 2 | CSND writes `(u16)cmdword[4]` |
| `0xA` | 2 | CSND writes `cmdword[4]>>16` |
| `0xC` | 4 | Audio data physical address (main channel) |
| `0x10` | 4 | Audio data total byte-size (masked with `0x7FFFFFF`) |
| `0x14` | 4 | Second block physical address; nonzero = stereo, `0x0` = mono |
| `0x18` | 4 | Set to zero when encoding != IMA-ADPCM; init via type0 cmd `0xB` |
| `0x1C` | 4 | Zero written immediately after writing `chanslotreg+0x18` |

`0x1EC03800` — two capture unit slots, each `0x10` bytes.

## I2S Registers

| Old3DS | Name | Address | Width | Used by |
|---|---|---|---|---|
| Yes | I2S1_CNT | `0x10145000` | 2 | Codec sysmodule, AgbBg, TwlBg |
| Yes | I2S2_CNT | `0x10145002` | 2 | Codec sysmodule, AgbBg, TwlBg |

**I2S1_CNT** (used by DSP, GBA hardware, microphone): bits 0–5 DSP volume (doesn't affect csnd); bits 6–11 GBA hardware master volume (and DSi?); bit 12 unknown (maybe mic input direction); bit 13 I2S frequency (`0`=32.728498046875 kHz, `1`=47.605088068181818181818 kHz); bit 14 first MCLK output (`0`=8.3784955 MHz, `1`=16.756991 MHz); bit 15 enable. Usually `0xC800` or `0xC820` when DSP is active.

**I2S2_CNT** (used by CSND): bits 0–12 unused (0); bit 13 I2S frequency (same values); bit 14 second MCLK output, connected to CODEC chip (same values); bit 15 enable. Usually `0xE000`.

## Y2R Registers

| Old3DS | Name | Address | Width | Used by |
|---|---|---|---|---|
| Yes | Y2R_PARAMS | `0x10102000` | 4 | Camera Services |
| Yes | Y2R_LINEW | `0x10102004` | 2 | Camera Services |
| Yes | Y2R_LINES | `0x10102006` | 2 | Camera Services |
| Yes | Y2R_COEFFICIENTS | `0x10102010` | `0x10` | Camera Services |
| Yes | Y2R_ALPHA | `0x10102020` | 2 | Camera Services |
| Yes | Y2R_??? | `0x10102100` | `0x20` | Camera Services |
| Yes | Y2R_INPUT_Y | `0x10302000` | `0x80`? | Camera Services |
| Yes | Y2R_INPUT_U | `0x10302080` | `0x80`? | Camera Services |
| Yes | Y2R_INPUT_V | `0x10302100` | `0x80`? | Camera Services |
| Yes | Y2R_INPUT_X? | `0x10302180` | `0x80`? | Camera Services |
| Yes | Y2R_OUTPUT_RGB | `0x10302200` | `0x80`? | Camera Services |

**Y2R_PARAMS**: bits 0–3 InputFormat; 8–9 OutputFormat; 10–11 Rotation; 12 BlockAlignment; 30 transfer end interrupt; 31 Enable/Busy; bits 15–17, 21–22, 24–29 unknown.

## CSEQ

Header nearly identical to CSAR:

| Offset | Size | Description |
|---|---|---|
| `0x0` | `0x4` | Magic `CSEQ` |
| `0x4` | `0x2` | BOM (`0xFEFF` BE, `0xFFFE` LE) |
| `0x6` | `0x2` | Header length |
| `0x8` | `0x4` | Version |
| `0xC` | `0x4` | Total file length from `0x0` |
| `0x10` | `0x4` | Main partitions (DATA + LABL = 2) |
| `0x14` | `0x4` | DATA ref ID (always `0x5000`) |
| `0x18` | `0x4` | Absolute offset of DATA partition |
| `0x1C` | `0x4` | Size of DATA partition |
| `0x20` | `0x4` | LABL ref ID (always `0x5001`) |
| `0x24` | `0x4` | Absolute offset of LABL partition |
| `0x28` | `0x4` | Size of LABL partition |
| `0x2C` | `0x14` | Padding / reserved for 2 more partitions |

## MIC Registers

| Name | Physical Address | Process Virtual | Width |
|---|---|---|---|
| REG_MIC_CNT | `0x10162000` | `0x1EC62000` | `0x2` |
| REG_MIC_DATA | `0x10162004` | `0x1EC62004` | `0x4` |

REG_MIC_DATA contains current microphone audio data. REG_MIC_CNT bits 3–2: sampling rate.

## MIC Shared Memory

MIC service shared memory holds recorded audio plus current end offset:

| Index | Size | Description |
|---|---|---|
| `0x0` | `sharedmem_size - 4` | Audio data |
| `sharedmem_size - 4` | 4 | u32, current audio end-offset |

## CODEC

Redirect page: CODEC Registers.

## CSND

Redirect page: CSND Registers.

## MIC

Redirect page: MIC Registers.

## Camera Registers

Redirect page: Y2R Registers.

## DSM

Redirect page: DSaveManager.

## DSP

Redirect page: Category:DSP.

## CSTRM

Redirect page: BCSTM.