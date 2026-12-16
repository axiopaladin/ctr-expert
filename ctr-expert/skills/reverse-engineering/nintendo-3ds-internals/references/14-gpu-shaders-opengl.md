# 3DS GPU Shaders, Lighting and Nintendo OpenGL

Compact technical summary of 3Dbrew pages on the PICA200 GPU, Nintendo's OpenGL ES wrapper, shader instruction set, fixed-function fragment lighting, pitfalls, procedural textures and the primitive engine.

## Nintendo OpenGL

- The PICA200 is an OpenGL ES 1.1 compliant GPU manufactured by DMP, extended with features similar to OpenGL ES 2.0 (programmable vertex/geometry shaders).
- Nintendo wrapped GPU access in an OpenGL ES 2.0 implementation with limitations. The fragment stage is non-programmable, so fragment-related values are configured via `glGetUniformLocation` and `glUniformXX` ("uniforms").
- Reverse-engineering target used: *Steeldiver: Sub Wars* (free eShop, graphics-heavy). Handler notes: `R1` is a pointer to the current shader program object, `R12` a pointer to the data being set.
- Uniform values set in `shm_uniformfv`/`shm_uniformiv` are attached to the current shader program and stored into the shader program structure; later written to the GPU command buffer in `__shv_validateShaderValidator` or equivalent.

Shader program struct:

| Offset | Size | Description |
|---|---|---|
| `0x000` | `0x04` | Value `0x0` ? |
| `0x004` | `0x04` | Program ID |
| `0x008` | `0x04` | Value `-1` ? |
| `0x01C` | `0x04` | Pointer to program-specific uniform table |
| `0x020` | `0x04` | Total number of uniforms for program |
| `0x028` | `0x04` | Number of program-specific uniforms |
| `0x414` | `0x04` | Pointer to vertex shader struct |
| `0x64C` | `0x04` | Value for GPU register `0x0104` |
| `0x7C0` | `0x04` | Bitfield: `dmp_FragmentLightSource[n].shadowed` |
| `0x7D8` | `0x04` | Bitfield: `geomFactor0` / `geomFactor1` / `twoSideDiffuse` |
| `0xA20` | `0x70*8` | Table of 8 `dmp_FragmentLightSource` structs |

`dmp_FragmentLightSource` struct: `enabled` at `0x00` (size `0x01`), `ambient` float[4] at `0x04`, `diffuse` at `0x14`, `specular0` at `0x24`, `specular1` at `0x34`, `position` float[4] at `0x44`, `spotDirection` float[3] at `0x54`, `samplerSP` (u32) at `0x60`, `distanceAttenuationBias` at `0x64`, `distanceAttenuationScale` at `0x68` (sizes `0x10` for vec4s, `0x04` for scalars).

Vertex/geometry shader struct: pointer to shader code data at `0x0`, size in words at `0x4`, pointer to opdesc data at `0x8`, opdesc size in words at `0xC`.

RE methodology: pick a uniform, note its ID and type, find its handler in the `shm_uniformfv`/`shm_uniformiv` switches, note how values are written to the shader object, then trace usage in `__shv_validateShaderValidator` where fields reach the GPU command buffer directly or via `__cb_writeRegs`, `__cb_multiWriteReg`, `__cb_fillRegs`; document findings on 3Dbrew.

Fragment "uniform" list (condensed; `?` = unknown in source). Per-light IDs repeat one handler across 8 lights `n=0..7`:

| Uniform ID(s) | Name | Type | Handler | Struct offset | GPU register |
|---|---|---|---|---|---|
| `0x0` | `dmp_Texture[0].perspectiveShadow` | `GL_BOOL` | `0x0012A504` | ? | `0x008B` bit0 (0 = enable??) |
| `0x1`–`0x2` | `dmp_Texture[0].shadowZBias` / `.shadowZScale` | `GL_FLOAT` | `0x00155584` / `0x001556A0` | `0xE44` / `0xE48` | ? |
| `0x3`–`0x6` | `dmp_Texture[n].samplerType` | `GL_INT` | `0x0012A5D0`, `0x0012A6F8`, `0x0012A774`, `0x0012A7F0` | ? | tex3: `0x0080` bit10 (?) |
| `0x7` | `dmp_Texture[2].texcoord` | `GL_INT` | `0x0012A8B4` | ? | `0x0080` bit13 (1 = use texcoords from unit 1) |
| `0x8` | `dmp_Texture[3].texcoord` | `GL_INT` | `0x0012A97C` | ? | `0x0080` bit8-9 (0-2 = units 0-2, 3 = forbidden?) |
| `0x9`–`0x1C` | `dmp_Texture[3].pt*` procedural-texture uniforms: `ptRgbMap`, `ptAlphaMap`, `ptAlphaSeparate`, `ptClampU/V`, `ptShiftU/V`, `ptMinFilter`, `ptTexWidth`, `ptTexOffset`, `ptTexBias`, `ptNoiseEnable`, `ptNoiseU/V`, `ptSampler{RgbMap,AlphaMap,NoiseMap,R,G,B,A}` | `GL_INT`/`GL_BOOL`/`GL_FLOAT`/`GL_FLOAT_VEC3`/`GL_SAMPLER_1D` | `0x0012AA54`…`0x0012B670`, floats `0x001556B4`, `0x00155878`, `0x00155A7C` | `0xDF0`–`0xE20` (`ptTexBias` `0xE10`, `ptNoiseU` `0xE14`, `ptNoiseV` `0xE20`) | `0x00A8` bits 0-27, `0x00A9`, `0x00AA`, `0x00AB`, `0x00AC` bit0-2/11-18, `0x00AD` bit0-7 |
| `0x1E`–`0x26` | `dmp_FragOperation`: `mode`, `penumbraScale`, `penumbraBias`, `wScale`, `enableClippingPlane`, `clippingPlane`, `enableAlphaTest`, `alphaTestFunc`, `alphaRefValue` | `GL_INT`/`GL_FLOAT`/`GL_BOOL`/`GL_FLOAT_VEC3`/`GL_FLOAT_VEC4` | `0x0012B6BC`…`0x0015971C` | `0xE38`, `0xE40`, `0xE3C`, `0xE4C`, `0x568`, `0xE50`, `0x64C` | `0x0047` bit0 (clipping plane); alpha test at `0x64C` |
| `0x27`–`0x31` | `dmp_Gas`: `lightXY`, `lightZ`, `deltaZ`, `accMax`, `autoAcc`, `attenuation`, `colorLutInput`, `shadingDensitySrc`, `samplerTR/TG/TB` | `GL_FLOAT_VEC3`/`GL_FLOAT_VEC4`/`GL_FLOAT`/`GL_BOOL`/`GL_INT`/`GL_SAMPLER_1D` | `0x001560EC`…`0x0012B9A8` | `0xE84`, `0xE90`, `0xEA0`, `0xEA4`, `0xE74`, `0xEA8`, `0x640`, `0x624`, `0xE78`–`0xE80` | `0x0120`, `0x0121`/`0x0122`, `0x0126` bit0-23, `0x00E5`, `0x00E4`, `0x0122` bit8 (`0x6060`/`0x6061` → 0/1), `0x00E0` bit3 (`0x605E`/`0x605F` → 0/1) |
| `0x32` | `dmp_FragmentLighting.enabled` | `GL_BOOL` | `0x0012B9F4` | `0x590` | `0x00A8` bit0, `0x01C6` (0 = enabled) |
| `0x33`–`0x38` | `dmp_FragmentLighting.ambient`, `dmp_FragmentMaterial`: `emission`, `ambient`, `diffuse`, `specular0`, `specular1` | `GL_FLOAT_VEC4` | `0x00156744`, `0x00156E1C`, `0x0015696C`, `0x00157048`, `0x001572E0`, `0x0015756C` | `0xA10`, `0xDE0`, `0xDA0`, `0xDB0`, `0xDC0`, `0xDD0` | `0x01C0`? |
| `0x39`–`0x40` | `dmp_FragmentLightSource[n].enabled` | `GL_BOOL` | `0x0012BD24` | `0xA20+n*0x70+0x00` | `0x01C5` |
| `0x41`–`0x48` | `.ambient` | `GL_FLOAT_VEC4` | `0x001579CC` | `+0x04` | `0x0143`, `0x0153`, `0x0163`, `0x0173`, `0x0183`, `0x0193`, `0x01A3`, `0x01B3` |
| `0x49`–`0x50` | `.diffuse` | `GL_FLOAT_VEC4` | `0x00157C10` | `+0x14` | `0x0142`…`0x01B2` (step `0x10`) |
| `0x51`–`0x60` | `.specular0` / `.specular1` | `GL_FLOAT_VEC4` | `0x00157E5C` / `0x001580B4` | `+0x24` / `+0x34` | `0x01C8` ? |
| `0x61`–`0x68` | `.position` | `GL_FLOAT_VEC4` | `0x001584B0` | `+0x44` | `0x01C8` ? |
| `0x69`–`0x70` | `.spotDirection` | `GL_FLOAT_VEC3` | `0x001587E4` | `+0x54` | `0x01C8` ? |
| `0x71`–`0x78` | `.shadowed` | `GL_BOOL` | `0x0012C20C` | `0x7C0` | `0x01C8` ? |
| `0x79`–`0x90` | `.geomFactor0` / `.geomFactor1` / `.twoSideDiffuse` | `GL_BOOL` | `0x0012C018` / `0x0012C114` / `0x0012BF10` | `0x7D8` | `0x0149`/`0x0159`/…/`0x01B9` bit2 / bit3 / bit1 |
| `0x91`–`0x98` | `.samplerSP` | `GL_SAMPLER_1D` | `0x0012C31C` | `+0x60` | `0x01C8` ? |
| `0x99`–`0xA0` | `.spotEnabled` | `GL_BOOL` | `0x0012C380` | ? | `0x01C4` bit3-10 (1 = disable?) |
| `0xA1`–`0xB0` | `.distanceAttenuationBias` / `.Scale` | `GL_FLOAT` | `0x00158AE8` / `0x00158C44` | `+0x64` / `+0x68` | `0x01C8` ? |
| `0xB1`–`0xB8` | `.distanceAttenuationEnabled` | `GL_BOOL` | `0x0012C4A0` | ? | `0x01C8` ? |
| `0xB9`–`0xC0` | `.samplerDA` | `GL_SAMPLER_1D` | `0x0012C578` | `+0x6C` | `0x01C8` ? |
| `0xC1`–`0xC7` | `dmp_LightEnv.absLutInput{D0,D1,SP,FR,RB,RG,RR}` | `GL_BOOL` | `0x0012C5D8` | ? | `0x01D0` bit12-18 (1 = disable?) |
| `0xC8`–`0xCE` | `dmp_LightEnv.lutInput{D0,D1,SP,FR,RB,RG,RR}` | `GL_INT` | `0x0012C6E8` | ? | `0x01D1` bit0-2, 4-6, 8-10, 12-14, 16-18, 20-22, 24-26 |
| `0xCF`–`0xD5` | `dmp_LightEnv.lutScale{...}` | `GL_FLOAT` | `0x00155404` | ? | `0x01D2` bit0-3 … bit24-27 |
| `0xD6`–`0xDB` | `dmp_FragmentMaterial.sampler{D0,D1,FR,RB,RG,RR}` | `GL_SAMPLER_1D` | `0x0012C7D0` | ? | ? |
| `0xDC`–`0xE9` | `dmp_LightEnv`: `shadowSelector`, `bumpSelector`, `bumpMode`, `bumpRenorm`, `config`, `invertShadow`, `shadowPrimary`, `shadowSecondary`, `shadowAlpha`, `fresnelSelector`, `clampHighlights`, `lutEnabledD0/D1/Refl` | `GL_INT`/`GL_BOOL` | `0x0012CE44`…`0x0012C83C` | ? | `0x01C3` bit24-25 (shadow), bit22-23 (bump) |
| `0xEA`–`0x10D` | `dmp_TexEnv[n]` (n=0..5): `combineRgb`, `combineAlpha`, `srcRgb`, `srcAlpha`, `operandRgb`, `operandAlpha` | `GL_INT`/`GL_INT_VEC3` | `0x0012DC2C`, `0x0012DD9C`, `0x0012DF08`, `0x0012E0FC`, `0x0012E2F0`, `0x0012E51C` | ? | regs `0xC2`/`0xCA`/`0xD2`/`0xDA`/`0xF2`/`0xFA` (combine), `0xC0`…`0xF8` step 8 (src), `0xC1`…`0xF9` step 8 (operand) |
| `0x10E`–`0x119` | `dmp_TexEnv[n].scaleRgb` / `.scaleAlpha` | `GL_FLOAT` | `0x00155464` / `0x00158EDC` | ? | ? |
| `0x11A`–`0x11F` | `dmp_TexEnv[n].constRgba` | `GL_FLOAT_VEC4` | `0x00158FF4` | ? | `0xC3`, `0xCB`, `0xD3`, `0xDB`, `0xF3`, `0xFB` |
| `0x120`–`0x124` | `dmp_TexEnv[0].bufferColor`, `dmp_TexEnv[1..5].bufferInput` | `GL_FLOAT_VEC4` / `GL_INT_VEC2` | `0x001591C0` / `0x0012E6D0` | ? | ? |
| `0x125`–`0x128` | `dmp_Fog`: `mode`, `color`, `zFlip`, `sampler` | `GL_INT`/`GL_FLOAT_VEC3`/`GL_BOOL`/`GL_SAMPLER_1D` | `0x0012E7F8`, `0x00159338`, `0x0012E9DC`, `0x0012EAA4` | ? | `0x00E0` bit0-2 (5 → fog (`0x0B60`), 7 → gas (`0x6050`)), `0x00E0` bit16 (zFlip) |

Other symbols found (shader uniform names in CTRAging's `romfs:/gpu/GasCessna/shader.shbin`): `dmp_Point.viewport.xy`, `dmp_Point.distanceAttenuation`, `dmp_Point.Position`, `dmp_Point.PointSize`.

## GPU/Shader Instruction Set

- A compiled shader binary has two parts: the main instruction sequence and the operand descriptor table, sent to the GPU around the same time via separate GPU commands. Instructions may reference operand descriptors; the descriptor ID is the offset, in words, within the table. Both are little endian.
- Reference implementations: `https://github.com/smealum/aemstro` and `https://github.com/neobrain/nihstro`. The ISA is heavily inspired by Microsoft's `vs_3_0` and Direct3D shader code.
- Debug info in "Ironfall: Invasion" `code.bin` suggests limits of 512 instructions and 128 operand descriptors per shader.
- Naming: `I` suffix = inverted format (7 bits to SRC2 with constant-register access, 5 bits to SRC1); `U` suffix = executed conditionally on a constant boolean register; `C` suffix = executed conditionally on a logical expression in the instruction.

Instruction formats (bit offsets):

| Format | Use | Fields |
|---|---|---|
| 1 | register ops | DESC `0x0`/7, SRC2 `0x7`/5, SRC1 `0xC`/7, IDX_1 `0x13`/2, DST `0x15`/5, Opcode `0x1A`/6 |
| 1i | register ops (inverted) | DESC `0x0`/7, SRC2 `0x7`/7, SRC1 `0xE`/5, IDX_2 `0x13`/2, DST `0x15`/5, Opcode `0x1A`/6 |
| 1u | unary register ops | DESC `0x0`/7, SRC1 `0xC`/7, IDX_1 `0x13`/2, DST `0x15`/5, Opcode `0x1A`/6 |
| 1c | comparison ops | DESC, SRC2, SRC1, IDX_1, CMPY `0x15`/3, CMPX `0x18`/3, Opcode `0x1B`/5 |
| 2 | flow control | NUM `0x0`/8, DST `0xA`/12 (words), CONDOP `0x16`/2, REFY `0x18`/1, REFX `0x19`/1, Opcode `0x1A`/6 |
| 3 | constant-based conditional flow | NUM `0x0`/8, DST `0xA`/12, constant ID (BOOL/INT) `0x16`/4, Opcode `0x1A`/6 |
| 4 | SETEMIT | FLAG_WINDING `0x16`/1, FLAG_PRIMEMIT `0x17`/1, VTXID `0x18`/2, Opcode `0x1A`/6 |
| 5 / 5i | MAD / MADI | DESC `0x0`/5, SRC3 `0x5`/5, SRC2 `0xA`/7 (5i: `0x5`/7, SRC2 `0xC`/5), SRC1 `0x11`/5, IDX_2 (5i: IDX_3) `0x16`/2, DST `0x18`/5, Opcode `0x1D`/3 |

Opcodes (SRC1/SRC2 are indexed float[4] registers after swizzling; DST respects component masking):

- `0x00` `ADD`: `DST[i] = SRC1[i]+SRC2[i]`. `0x08` `MUL`: `DST[i] = SRC1[i].SRC2[i]`.
- `0x01` `DP3`, `0x02` `DP4`: dot products (3- and 4-component). `0x03` `DPH` / `0x18` `DPHI`: dot product with SRC1 homogenous (1.0 appended). `0x1A` `SGEI`, `0x1B` `SLTI`: inverted-format compare variants.
- `0x04` `DST`: `DST = {1, SRC1[1]*SRC2[1], SRC1[2], SRC2[3]}` (like Microsoft's dst). `0x19` `DSTI`: DST with sources swapped.
- `0x05` `EX2`: `DST[i] = EXP2(SRC1[0])`. `0x06` `LG2`: `DST[i] = LOG2(SRC1[0])`. `0x0B` `FLR`: floor. `0x0E` `RCP`: `1/SRC1[0]`. `0x0F` `RSQ`: `1/sqrt(SRC1[0])` (all format 1u).
- `0x07` `LITP`: partial lighting; `DST = {max(src.x, 0), max(min(src.y, 127.9961), -127.9961), 0, max(src.w, 0)}`; sets `cmp.x`/`cmp.y` based on whether `src.x`/`src.w` are `>= 0`; used with EX2/LG2 to build the lit function.
- `0x09` `SGE`, `0x0A` `SLT`: component-wise `>=` / `<` producing 1.0/0.0. `0x0C` `MAX`, `0x0D` `MIN`.
- `0x12` `MOVA`: truncates SRC1's float to integer, assigns to `(a0.x, a0.y, _, _)` respecting the mask. `0x13` `MOV`: `DST = SRC1`.
- `0x20` `BREAK`: breaks out of LOOP (do not use inside nested IF/CALL in LOOP). `0x21` `NOP`. `0x22` `END`: vertex/primitive processing done.
- `0x23` `BREAKC`, `0x24` `CALL`, `0x25` `CALLC`, `0x26` `CALLU`, `0x27` `IFU`, `0x28` `IFC`, `0x29` `LOOP`, `0x2C` `JMPC`, `0x2D` `JMPU`: flow control. LOOP iterates `INT.x+1` times; `aL` initialized to `INT.y`, incremented by `INT.z` per iteration. JMPU: bit 0 of NUM = 1 inverts the test (jump if BOOL false).
- `0x2A` `EMIT` (geometry shader only): emits a vertex (and primitive if FLAG_PRIMEMIT was set by the preceding SETEMIT). `0x2B` `SETEMIT`: sets VTXID (vertex ID within primitive), FLAG_PRIMEMIT (0 = single vertex only), FLAG_WINDING (output primitive winding). The 4-vertex output buffer is not cleared on emit, so previous-primitive vertices can be reused (unconfirmed hypothesis).
- `0x2E`-`0x2F` `CMP` (format 1c): sets `cmp.x`/`cmp.y` from operand x/y with CMPX/CMPY operators; unclear whether the destination mask is respected.
- `0x30`-`0x37` `MADI`, `0x38`-`0x3F` `MAD`: `DST[i] = SRC3[i] + SRC2[i].SRC1[i]`; not an FMA — the intermediate result is rounded.
- Opcodes `0x10`, `0x11`, `0x14`-`0x17`, `0x1C`-`0x1F` are unknown (`???`).

Operand descriptors (bits): destination component mask at `0x0`/4 (bit 3=x … 0=w), SRC1 negation `0x4`/1, SRC1 selector `0x5`/8, SRC2 negation `0xD`/1, SRC2 selector `0xE`/8, SRC3 negation `0x16`/1, SRC3 selector `0x17`/8. Component selector: four 2-bit fields (comp 3 at `0x0`, comp 2 `0x2`, comp 1 `0x4`, comp 0 `0x6`); values `0x0`=x, `0x1`=y, `0x2`=z, `0x3`=w. Example: selector `0x1B` = `.xyzw`, `0x55` = `.yyyy`. Source components are implicitly disabled via the destination mask (except e.g. DP4 which uses all inputs regardless of mask).

Relative addressing: IDX raw `0x0` = none, `0x1` = `a0.x`, `0x2` = `a0.y`, `0x3` = `aL`. For format 1, when IDX != 0 the address register value is added to SRC1 (e.g. IDX=2, `a0.y`=3, SRC1=`c8` → `c11`). Only constant registers support address registers; on attribute/temp registers the address register is ignored (read as zero). `a0.x`/`a0.y` set via MOVA (may be negative). Out-of-bounds uniform reads: offset < -128 or > 127 → treated as 0; offset added to constant index and masked by `0x7F`; resulting index > 95 → `(1, 1, 1, 1)`; otherwise the indexed constant. `aL` only set indirectly by LOOP; still valid after the LOOP block.

Comparison operators (CMPX/CMPY): `0x0` EQ, `0x1` NE, `0x2` LT, `0x3` LE, `0x4` GT, `0x5` GE, `0x6`/`0x7` ?? (seem to always return true).

Conditions (format 2): based on `cmp.x`/`cmp.y` set by CMP; parameters CONDOP, REFX, REFY (REFX/REFY tested for equality against cmp.x/cmp.y). CONDOP `0x0` = `(cmp.x == REFX) || (cmp.y == REFY)` (OR), `0x1` = AND, `0x2` = X only, `0x3` = Y only.

Registers:

| Name | Type | Access | Written by | Notes |
|---|---|---|---|---|
| `v0`-`v15` | float vector | read only | application/vertex-stream | input attributes |
| `o0`-`o15` | float vector | write only | vertex shader | outputs; semantic set via GPU_Internal_Registers; `o7`-`o15` vertex-shader only |
| `r0`-`r15` | float vector | read/write | vertex shader | temporaries |
| `c0`-`c95` | float vector | read only | application/vertex-stream | 96 float[4] constants |
| `i0`-`i3` | int vector | read only | application | 4 int[4] constants (special purpose) |
| `b0`-`b15` | boolean scalar | read only | application | boolean constants (text later says eight, `b0`-`b7`) |
| `a0.x`, `a0.y` | integer scalar | use/write | vertex shader | address registers |
| `aL` | integer scalar | use | vertex shader | loop counter |

- Writing to the same output register/component more than once appears to cause problems (e.g. GPU hangs).
- Most float-argument instructions provide only 7 bits for one SRC operand; other sources can only reference input attributes or temporaries, not float constants.
- DST mapping: `0x0`-`0xF` → `o0`-`o15`; `0x10`-`0x1F` → `r0`-`r15`. SRC mapping: `0x0`-`0xF` → `v0`-`v15`; `0x10`-`0x1F` → `r0`-`r15`; `0x20`-`0x7F` → `c0`-`c95`.

Floating-point behavior: PICA200 is not IEEE-compliant. Has ±inf and NaN but no negative zero; input/output subnormals flushed to +0. Internal format: 1 sign bit, 7 exponent bits, 16 explicit mantissa bits. Measured results (s = largest subnormal, n = smallest positive normal):

| Computation | Result | Notes |
|---|---|---|
| `inf * 0` | 0 | incl. inside MUL, MAD, DP4 |
| `NaN * 0` | NaN | |
| `+inf - +inf` | NaN | +inf is real inf, not FLT_MAX |
| `rsq(rcp(-inf))` | +inf | no -0.0 |
| `rcp(-0)` / `rcp(0)` | +inf | differs from IEEE (`rcp(-0) = -inf`) |
| `rcp(+inf)` / `rsq(+inf)` | 0 | |
| `rsq(-2)` / `rsq(-inf)` | NaN | |
| `max(0, +inf)` / `max(0, -inf)` | +inf / -inf | |
| `max(0, NaN)` | NaN | violates IEEE, matches GLSL spec |
| `max(NaN, 0)` | 0 | argument order matters |
| `min(0, NaN)` | NaN | |
| `min(NaN, 0)` | 0 | |
| `cmp(s, 0)` | false | cmp does not flush input subnormals |
| `max(s, 0)` | s | max flushes neither input nor output subnormals |
| `mul(s, 2)` | 0 | input subnormals flushed in arithmetic |
| `mul(n, 0.5)` | 0 | output subnormals flushed in arithmetic |

1.0 can be multiplied 63 times by 0.5 before comparing equal to zero — consistent with a 7-bit exponent and output subnormal flushing.

Control flow: described as four independent stacks; the page lists a 4-deep CALL stack, 8-deep IF stack, 4-deep LOOP stack, all initially empty. After every instruction but before JMP takes effect, the PC is incremented and a copy sent to each stack; each stack is checked against its copy; a popped entry updates the copied PC for the next check. IF/LOOP can pop only one entry per instruction; CALL is re-checked until it doesn't match or is empty. Priority of the updated PC copy: LOOP (highest), IF, CALL, JMP, original PC (lowest). Special cases: JMP overwrites the PC after stack checks (only if no stack popped); BREAK on an empty LOOP stack hangs the GPU; stack overflow discards the oldest element (queue/ring-buffer behavior); if the CALL stack pops four times in a row, the fourth PC update is missed (the third propagates) — probably a hardware bug.

## GPU/Fragment Lighting

- Fragment lighting is a DMP extension: per-pixel (rather than per-vertex) object lighting. Supports Blinn-Phong, Cook-Torrance, Ward, and microfacet-based BRDF models. Implemented as a fixed-function pipeline stage since the PICA200 has no programmable pixel shader.
- Lighting at point X is computed from dot products between vectors: face normal `N`, tangent `T`, bitangent `B` (orthogonal to both), view vector `V` ("into the camera"), light vector `L` (per light source; results for multiple lights simply add).
- Per-pixel normals: vertex shaders output quaternions instead of normal/tangent vectors. There is no vertex output attribute semantic for normal/tangent; the shader must output the quaternion semantic, converting via the surface-local matrix. Quaternion interpolation is much faster than vector interpolation (Kuijk and Blake); interpolation method on PICA200 unknown (architecture suggests plain linear; Slerp/Nlerp exist).
- Quaternions describe a transformation from surface-local space to eye space (or vice versa). In surface-local space, up to permutation: `N = (0,0,1)`, `T = (1,0,0)`, `B = (0,1,0)`.
- Two lighting equations exist: primary color and secondary color (section 3.2.2 of Kazakov and Ohbuchi). Fragment lighting can write to the alpha channel of the primary or secondary color depending on a selectable angle and a LUT. Equations: `http://mathb.in/26766`.
- Dot products serve as indices into configurable lookup tables, enabling effects like cell-shading (adjacent LUT values set to the same color).

Common model setups:

| Model | LutD0 | LutD1 | ReflectionLuts | Geometry factors | SpotlightLut |
|---|---|---|---|---|---|
| Blinn-Phong | Input: N dot H, Contents: `x^s` | -- | -- | Disabled | Spotlight setup or no-op |
| Cook-Torrance | -- | Input: N dot H, `D(x)` | Input: V dot H, `F(x)` | Enabled | Spotlight setup or no-op |
| Schlick-like | -- | Input: N dot H, Schlick `Z(x)` | Input: V dot H, `F(x)` | Enabled | Input: cos phi_i, Schlick `A(x)` |
| Subsurface scattering (uncertain) | -- | Input: N dot V, transmittance by angle | Input: L dot N, reflectance by angle | Disabled | Spotlight setup or no-op |

- `s` = Blinn-Phong specularity factor. Spotlight setup = input `-L dot P`, contents spotlight falloff. `F`/`D` from the Berkeley CS294 Cook paper; Schlick `Z`/`A` from Schlick 1994.
- The Fresnel LUT can blend two colours by view-angle obliquity, or additively blend white with exponential falloff for rim lighting.
- Output: lighting results are accessible as two inputs to the texture combiners (one primary color, one secondary color).
- Resources: Everitt "Per-Pixel Lighting" (GDC 2001); Kazakov and Ohbuchi "Primitive Processing and Advanced Shading Architecture for Embedded Space"; Ohbuchi and Unno "A Real-Time Configurable Shader Based on Lookup Tables"; Kuijk and Blake "Faster Phong Shading via Angular Interpolation".

## GPU/Programming Guide

- Higher-level explanation of 3DS GPU concepts; register-level detail lives in GPU/Internal Registers.

Fixed vertex attributes:

- For an attribute constant across a draw call, set the attribute's bit in `GPUREG_ATTRIBBUFFERS_FORMAT_HIGH` and ensure no vertex arrays are configured for it (configured arrays override the fixed value regardless of the bit). The attribute still counts toward the active-attribute count in the same register.
- Write the attribute index to `GPUREG_FIXEDATTRIB_INDEX`, then packed float24 4-tuples to the 3 `GPUREG_FIXEDATTRIB_DATA` registers. The value is always a float 4-component vector; the configured type is ignored.

Immediate-mode vertex submission:

- Vertex data written directly to registers, inlined in the command buffer; restricted to 4-component float data — suited to small draws (UI, debug displays).
- Configure attributes per vertex in `GPUREG_VSH_NUM_ATTR` (all vertex-loader registers ignored). Set up GPU/shaders as for a regular draw with `GPUREG_DRAWARRAYS`/`GPUREG_DRAWELEMENTS`, but instead write value `0xF` to `GPUREG_FIXEDATTRIB_INDEX`, then repeatedly write vertex data to `GPUREG_FIXEDATTRIB_DATA`.
- Each set of writes to the 3 data registers specifies one attribute; all attributes (per `GPUREG_VSH_NUM_ATTR`) must be written, in order, to specify a vertex. Drawing happens automatically as vertices are specified; finish with the same writes used after draw arrays/elements.
- For triangle strips/fans, use `GPUREG_RESTART_PRIMITIVE` to end the previous strip before (or while) drawing.

Drawing elements (`GPUREG_DRAWELEMENTS`) — standard GL command sequence:

| Command Index | Register | Description |
|---|---|---|
| 0 | `GPUREG_GEOSTAGE_CONFIG` | Set whether drawing triangle elements |
| 1-2 | `GPUREG_GEOSTAGE_CONFIG2` | Set whether drawing triangle elements |
| 3 | `GPUREG_PRIMITIVE_CONFIG` | Set primitive mode |
| 4 | `GPUREG_PRIMITIVE_CONFIG` | Set number of output map registers |
| 5 | `GPUREG_RESTART_PRIMITIVE` | Trigger reset |
| 6 | `GPUREG_GEOSTAGE_CONFIG2` | Set function indicator to 0 |
| 7 | `GPUREG_INDEXBUFFER_CONFIG` | Set offset and type |
| 8 | `GPUREG_NUMVERTICES` | Set vertex count |
| 9 | `GPUREG_START_DRAW_FUNC0` | Set mode to drawing |
| 10 | `GPUREG_DRAWELEMENTS` | Trigger draw |
| 11 | `GPUREG_START_DRAW_FUNC0` | Set mode to configuration |
| 12 | `GPUREG_VTX_FUNC` | Trigger post-vertex cache clear |
| 13 | `GPUREG_FRAMEBUFFER_FLUSH` | Flush framebuffer |
| 14 | `GPUREG_GEOSTAGE_CONFIG` | Clear drawing triangle elements |
| 15 | `GPUREG_GEOSTAGE_CONFIG2` | Clear drawing triangle elements |
| 16 | `GPUREG_PRIMITIVE_CONFIG` | Clear primitive mode |
| 17 | `GPUREG_VSH_ENTRYPOINT` | Clear entry point |

## GPU/Pitfalls

- Vertex attribute alignment (components defined through `GPUREG_ATTRIBBUFFERi_CONFIG1`): attributes align to their component element size; padding attributes (component type > 11) always align to 4-byte offsets into the buffer; the stride passed to the GPU should be unaligned.
- Vertex stride in `GPUREG_ATTRIBBUFFERi_CONFIG2` must match the actual vertex size in the buffer, or the PICA freezes or draws nothing. Use padding attributes to achieve a different stride.
- Output mapping in `GPUREG_SH_OUTMAP_MASK`: a disabled output consumes no slot in `GPUREG_SH_OUTMAP_Oi`; `GPUREG_SH_OUTMAP_TOTAL` configures the number of used consecutive slots. Example: `GPUREG_SH_OUTMAP_TOTAL = 0x00000002` (2 outputs), `GPUREG_SH_OUTMAP_MASK = 0x00000011` (`o0` and `o4` enabled), `GPUREG_SH_OUTMAP_O0 = 0x03020100` (`o0 = pos.xyzw`), `GPUREG_SH_OUTMAP_O1 = 0x0B0A0908` (`o4 = color.rgba`), `GPUREG_SH_OUTMAP_O2` unused.
- TEXUNIT1 corruption/instability: binding an L4-formatted (likely any 4-bit) texture in VRAM to TEXUNIT1 can make the PICA unstable, usually freezing after a seemingly random time. If the texture is 8x16 or larger, corrupt visuals appear until reboot and persist across other software; unbinding restores stability but not the visuals (severity depends on texture data). Does not seem to occur with other TEXUNITs or FCRAM textures. The writer could not reproduce it in a test program after initially hitting it in a real application — needs further investigation.
- Shaders: each configured output component must be written exactly once, or the PICA freezes.
- Two consecutive (adjacent) MOVA instructions freeze the PICA; insert a NOP between them or rearrange the code.

## GPU/Procedural Texture Generation

- Procedural texture generation uses texture unit 3; knowledge is solely based on reports of a DMP presentation. Related GPU registers documented separately.
- Four stages: Noise Module (outputs `u′,v′`), Repeat Module (outputs `u′′,v′′`), Base Shape `G(u′′,v′′)` (output `g`), then `F(g)` and a lookup table.
- Noise Module: applies noise to input coordinates; three parameters — Amplitude, Frequency, Phase.
- Repeat Module: basic texture-coordinate wrapping of the noised coordinates; supports symmetric and mirrored wrapping; not configurable beyond that.
- Base Shape: `U′′`/`V′′` generate a scalar in `[0;1]` via one of six documented functions; output named `g`.
- `F(g)` and LUT: `F` is a selectable transform of `g`; two known options — the identity function and a triangle function. Final texel color = value of `F(g)` used as index into a configurable lookup table.

## GPU/Primitive Engine

- Primitive Engine (PE) is one of the PICA200's four vertex processor units; provides unique features used to implement a geometry shader stage and variable-size primitive rendering. Full functionality not yet understood / reverse-engineered.
- Variable-size primitives: each per-primitive sequence of indices in an index array is prefixed with a primitive size. Used for effects such as Catmull-Clark subdivision and Loop subdivision. How the feature is enabled specifically is unknown.

## GPU Textures

- This page is obsolete; see the GPU register page for texture register information.

## GPU/Immediate-Mode Vertex Submission

- `#REDIRECT` to GPU/Programming Guide#Immediate-Mode Vertex Submission.

## GPU/Fixed Vertex Attributes

- `#REDIRECT` to GPU/Programming Guide#Fixed Vertex Attributes.

## Shader Instruction Set

- `#REDIRECT` to GPU/Shader Instruction Set.

## GPU/Commands

- Merged with GPU/Internal_Registers.

## GPU/GL Arrays

- Merged into GPU/Programming_Guide.

## GPU

- `#REDIRECT` to Category:GPU.

## GPU Commands

- `#REDIRECT` to GPU/Commands.