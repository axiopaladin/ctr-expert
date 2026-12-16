# Public reference sources for 3DS SDK / middleware names

Use when a class or namespace in the target binary belongs to Nintendo's SDK or middleware (`nw::*`, `nn::*`, `sead`/`pead`, MessageStudio, H3d/lyt) and you need real API names, field layouts or method sets instead of inventing them from a decompiled body.

These are **decompilations, not official sources**: names are partly guesses, coverage is partial, and they target one version. Every name you adopt still gets validated against your own exefs address before it lands in a header.

## The ctrdecomp org (3DS)

| repo | covers | notes |
|---|---|---|
| `ctrdecomp/NintendoWare4Ctr` | NW4C middleware: `include/nw/{gfx,font,lyt,ut,snd,anim,math,os,io}` (~309 headers, 223 sources) | default branch `legacyModule` has no `h3d`/`ctrl`; branches `module1`/`module2` add H3d (Hitrus3D) and the Layout 2D Controller; `NW_VERSION` selects feature sets |
| `ctrdecomp/CTR_SDK` | `nn::*` SDK: 376 `nn/*` headers (`os` 43, `math` 24, `fs` 22, `gx` 14, `snd` 14, `ro` 12, `font` 9, `jpeg` 5, …) | branch `SDK_4_X_X`; the place for `nn::fnd::IAllocator`, `nn::fs`, `nn::ro`, `nn::gx` |
| `ctrdecomp/sead` | 3DS sead (first-party C++ standard library) | `pead` (Pokémon fork) is **not** here — use sead for interface shape only |
| `ctrdecomp/LibraryMessageStudio` | `msbt`/`msbf`/`msbp` (`MsgStdBn`/`MsgFlwBn`/`MsgPrjBn`), small (12 files) | not the same as a game's encrypted message container — check the format, not the feature name |
| others | `CtrFaceLib`, `Mobi-Clip`, `ImageDatabase` (JPEG/`nn::jpeg`), `CTR_PIA` + `CTR_SDK-NEX` (networking), `ctrdecomp.github.io` | ignore unless the ticket touches that subsystem |

Same API family on Wii is better covered by the nw4r ecosystem (`wiidev/ogws`, `doldecomp/brawl` PRs importing NW4R `ut`/`snd`/`lyt`/`g3d` splits, `pbr-ret/pbr-decomp`) — useful for semantics and field meaning when the 3DS tree is thin. `3dbrew.org` documents the retail-facing toolchain ("3DS Development Unit Software" lists NintendoWare for CTR).

## Fast lookup without cloning

```bash
# repo list / branch list
curl -sL https://api.github.com/orgs/ctrdecomp/repos?per_page=100
curl -sL https://api.github.com/repos/ctrdecomp/NintendoWare4Ctr/branches
# full header inventory, filter in python, print only matches
curl -sL "https://api.github.com/repos/ctrdecomp/NintendoWare4Ctr/git/trees/module2?recursive=1"
# read a single header
curl -sL https://raw.githubusercontent.com/ctrdecomp/NintendoWare4Ctr/legacyModule/include/nw/gfx/gfx_OnScreenBuffer.h
```

Filter the tree listing in Python before printing — 300+ paths per repo floods the context.

## Role-check before adopting a name (this is the trap)

A header proves the **name exists**, not that your class **is** it. Two real mis-attributions caught this way:

- `nw::gfx::RenderContext : GfxObject` is a **3D** render context (cameras, light sets, `RenderMode`/`ResetStateMode`, materials). A 2D `clear`/`draw_rect` helper named `RenderContext` is wrong even though the name is real.
- `nw::font::Font` is the **glyph source/resource** (atlas, `CharCode`, `internal::TextureObject`); the class that parses and draws a string is `TextWriterBase<CharType> : CharWriter`, with `RectDrawer` for quads. A parse-and-draw shim is a `TextWriterBase<char>`, not a `Font`.

So: read the reconstructed class's base, ctor and public method list first; if the role differs, either rename your class to the one whose role matches or keep it clearly ours and cite the real class as "no NW4C equivalent". When in doubt, fold our helper methods into the evidenced class they most plausibly belong to (`clear`/`draw_rect` → the on-screen drawable) and label the methods as ours.

Also useful from the real headers: `nw::gfx::OnScreenBuffer : IRenderTarget` has a private ctor `(nw::os::IAllocator*, const IRenderTarget::Description&)`, is constructed via a `friend` factory on `IRenderTarget`, and exposes only `GetDescription()`/`GetBufferObject()` with members `m_ColorBuffer`, `m_DepthBuffer`, `m_BackBufferObject`, `m_Description`. `IRenderTarget::Description` is `{s32 width, s32 height, RenderColorFormat, RenderDepthFormat, GraphicsMemoryArea colorArea/depthArea, u32 colorAddress/depthAddress, ShadowKind}` — model that struct when matching the ctor argument.

## Conventions worth copying

- Layout `include/<ns>/<lib>/<lib>_<Class>.h` + umbrella `<lib>.h`; sources under `sources/libraries/<lib>/`.
- `namespace nw { namespace gfx {` with brace-on-newline; interface classes (`IRenderTarget`) carry a nested `Description`, `NW_UT_RUNTIME_TYPEINFO`, private ctor + friend factory.
- Version feature switches via `NW_VERSION`, so one tree serves multiple games.
- Game-side counterpart: `gfl` keeps the same shape with a `gfl_` prefix per class under its module dir (`base/gfl_Singleton.h`, the path the original's assert string records), not one flat `<ns>/<module>.hpp` per module.
- Copy names and layout always; copy feature macros (`NW_VERSION`), RTTI macros and interface base classes only where the rebuild has the machinery — otherwise note in the header/report that they were skipped.

## Etiquette and scope

- Their README states names are partly guessed and not every function is present — treat the headers as a naming hypothesis set and the exefs as the arbiter.
- Version drift is real: a class that exists in `module2`/`h3d` may not be the one the target binary linked. Diff behaviour, not just names.
- Do not pull leaked SDK/source drops into the repo. The decomp headers plus your own `code.bin` are enough, and the leak is legally toxic.
- Upstream candidates are things you reverse-engineered that fall inside their library's scope (e.g. a CLIM/BCLIM loader from the `nw::lyt`/`ut` resource path, or an `OnScreenBuffer` ctor/config detail their reconstruction lacks). Game-side engine code (`gfl::*`, GARC/BTAF, encrypted message containers) is out of their scope — don't propose it there.
