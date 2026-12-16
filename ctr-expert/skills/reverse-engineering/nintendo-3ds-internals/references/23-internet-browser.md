# 3DS Internet Browser

## Internet Browser

### Overview
- The 3DS Internet Browser was added in the June 2011 Update for JPN/EUR/USA. It is **NetFront Browser NX v1.0** based on the WebKit engine. LGPL source: `http://mediacontent.nintendo-europe.com/NOE/images/service/OpenSources.zip` and `http://www.nintendo.co.jp/support/oss/index.html`.
- Exheader name: `SPIDER` on O3DS, `SKATER` on New3DS. The only difference between the ExeFS `.code` for each region of the Old3DS/New3DS browser is byte values for the title uniqueID/region.
- A "dummy" browser replacing the actual browser ships with cartridge games with system updates starting `9.9.0-X`; real browser versions since `9.9.0-26X` check in with a Nintendo server for version checks.

### New3DS browser
- Separate title (exheader `SKATER`); adds video + HTML5 support. WebKit source was updated since Old3DS.
- Services used: `mvd:STD` (video decode) and `ir:rst` (DLC services also used, not N3DS-specific). Audio is via a browser-specific DSP binary; Old3DS used `CSND`, New3DS has no `CSND` access.
- JPN version has a filter enabled by default (Active Rating System by Digital Arts); disabling requires paid DLC via credit card.
- Filter protocol: plaintext HTTP POST to `http://ars.ifuser.jp:20080/ars2/rating` when visiting a URL; raw POST begins `"ARS/2.0\r\n\x00"`, rest encrypted (fixed xorpad, likely fixed CTR/IV). Blocked sites redirect to `http://ars.ifuser.jp/filter/44.html` (Referrer set to the actually-requested URL). Startup does various HTTPS comms.
- Video uses `libstagefright` from Android (licenses for Android and PacketVideo in the manual); very old version with back-ported fixes, missing some 3GP chunk-parsing code. HTTP handled internally with HTTPC, with a similar(?) set of RootCAs as browser-version-check.

#### User-Agent
- Normal: `Mozilla/5.0 (New Nintendo 3DS like iPhone) AppleWebKit/<WebKit version> (KHTML, like Gecko) NX/<Netfront version> Mobile NintendoBrowser/<Mobile NintendoBrowser version>.<region>`, region `JP`/`US`/`EU`.
- Mobile UA (always): `Mozilla/5.0 (iPhone; CPU iPhone OS 6_0 like Mac OS X) AppleWebKit/536.26 (KHTML, like Gecko) Version/6.0 Mobile/10A403 Safari/8536.25.`

| Mobile version | NX version | CDN title-version | Sysupdate |
|---|---|---|---|
| 1.0.9934 | 3.0.0.5.8 | v10 | 9.0.0-20 (initial) |
| 1.1.9996 | 3.0.0.5.10 | v1027 | 9.3.0-21 |
| 1.2.10085 | 3.0.0.5.13 | v2051 | 9.6.0-24 |
| None | — | v3075 | v9.9 CUP dummy |
| 1.3.10126 | 3.0.0.5.15 | v3077 | 9.9.0-26 |
| 1.4.10138 | 3.0.0.5.17 | v4096 | 10.2.0-28 |
| 1.5.10143 | 3.0.0.5.19 | v5121 | 10.4.0-29 |
| 1.6.10147 | 3.0.0.5.19 | v6144 | 10.6.0-31 |
| None | — | v7168 | v10.7 CUP dummy |
| 1.7.10150 | 3.0.0.5.19 | v7184 | 10.7.0-32 |
| 1.8.10156 | 3.0.0.5.20 | v8192 | 11.1.0-34 |
| None | — | v9217 | v11.4 CUP dummy |
| 1.9.10160 | 3.0.0.5.20 | v9232 | 11.4.0-37 |
| 1.10.10166 | 3.0.0.5.22 | v10272 | 11.9.0-42 |
| 1.11.10172 | 3.0.0.5.23 | v11264 | 11.14.0-46 |
| 1.12.10178 | 3.0.0.5.24 | v12289 | 11.15.0-47 |

- All versions use `AppleWebKit/536.30`. Latest Old3DS WebKit at initial New3DS release was `532.8`. KOR browser (first v9.6) shares versions/title-versions with other regions but its ExeFS `.code` differs beyond region IDs; KOR updates track other regions.

#### Version notes (New3DS)
- v9.0→v9.3 OSS diff: `WKC_CUSTOMER_RELEASE_VERSION` `"0.5.8"`→`"0.5.10"`; added `curl_easy_setopt(d->m_handle, CURLOPT_SHARE, 0);` in `ResourceHandleManager::doRedirect()`.
- v9.6: WebKit/OSS updated; RomFS updates include `/browser/rootca.pem`, `/build/buildinfo.dat`, `/cairo.cro.lex`, `/.crr/static.crr`, `/lyt/Kbd/Swkbd.arc`, `skater.msbt` per locale, `/oss.cro.lex`, `/peer.cro.lex`, `/static.crs`, `/webkit.cro.lex`; added `/favicon/naver.dat` and `KO` dir under `/iwnn`.
- v9.9: `ExeFS:/.code` updated; RomFS only file-updates (rootca.pem, buildinfo.dat, CRO lex files, all `skater.msbt` locales). An exploitable vuln (known in 3DS webkit context) fixed; basis of Yellows8's private exploit.
- v10.2: main SKATER codebin updated only for libstagefright (fixes browserhax_fright vuln). OSS: `WKC_CUSTOMER_RELEASE_VERSION` `"0.5.15"`→`"0.5.17"`, `WKC_WEBKIT_VERSION "536.30"`; fixed SliderThumbElement::dragFrom use-after-free (`SliderThumbElement* thumb` → `RefPtr thumb` in `RangeInputType.cpp`).
- v10.4: NupCheck URL changed from `sprintf(out, "https://cbvc.cdn.nintendo.net/SNAKE/2/%s", region);` to `sprintf(out, "https://cbvc.cdn.nintendo.net/SNAKE/%d/%s", 3, region);`. libpng `1.5.21`→`1.5.24`.
- v10.6: browserhax_fright_tx3g fixed (tx3g handling matches latest libstagefright git); only `/build/buildinfo.dat` and `/static.crs` updated.
- v10.7: buildinfo.dat shows `10150 / applet / 2016-03-02 18:25` (6 days after browser-version-check bypass disclosure); fixes the bypass.
- v11.1: buildinfo `10156 / applet / 2016-08-26 19:47`. Only 1 real function updated: `LT_1a4004` = libstagefright `status_t MPEG4Extractor::parseChunk(off64_t *offset, int depth)`; added non-upstream `if((*offset + chunk_size) - data_offset < 0)fail` before the cprt block, fixing skater31hax and negative 64-bit chunk_size mp4 hax. Assert filepath base changed from `d:\Jenkins\workspace\MPSkaterBuild\MVPlayer\Skater\Base\...` to `d:\jenkins\workspace\MPSkaterBuild-Git\Base\...`.
- v11.4: only `/build/buildinfo.dat` and `/static.crs`; two codebin functions updated, not code-exec related. buildinfo `10160 / applet / 2017-03-08 19:44`.

#### Specifications (New3DS)
- Engine: NetFront® Browser NX v3.0. Protocols: `HTTP1.0/HTTP1.1/SSL3.0/TLS1.0/TLS1.1/TLS1.2`.
- Web standards: HTML4.01 / HTML5 / XHTML1.1 / Fullscreen API / Gamepad API / SVG / WebSocket / Video Subtitle / WOFF / Web Messaging / Server-Sent / Web Storage (partial) / XMLHttpRequest / Canvas / Video / DOM Levels 1-3 / ECMAScript / CSS1 / CSS2.1 / CSS3 (partial).
- Images: bmp/gif/ico/jpeg/png/svg; preview mpo/jpeg. Video: MP4, M3U8+TS (HLS); codec H.264 MPEG-4 AVC (max `854x480` level 3.2, 3D compatible). Audio: AAC (ISO/IEC 14496-3), MP3; MJPEG + .avi also supported. 3D video upload format `.mkv` (site must convert). No plugins (no Adobe Flash).
- Gamepad API (`navigator.webkitGetGamepads`, ID `New Nintendo 3DS Controller`): axes = `[0]` Circle pad X, `[1]` Circle pad Y, `[2]` C-stick X, `[3]` C-stick Y, each `-1.0` to `1.0` (0.0 neutral). Buttons: `0`=B, `1`=A, `2`=Y, `3`=X, `4`=L, `5`=R, `6`=ZL, `7`=ZR, `8`=Select, `9`=Start, `10`/`11` unused (reserved for stick presses), `12`=Up, `13`=Down, `14`=Left, `15`=Right; value 0/1. Arrays are reconstructed each access via the gamepad object.

#### Page-building notes/quirks
- Viewport specifiable via `<meta>`; html `color` type unsupported; 3D images show right-eye image.
- Pages locked to bottom screen when zoom disabled; initial scale 1; bottom view `320x212`.
- Favicons changeable via JS only until `readystatechange` fires with readyState `"complete"`. Focusing text-editable elements via JS always opens the keyboard.
- Rendering usually 30 FPS despite `webkitRequestAnimationFrame` allowing 60 FPS; display routines may show only half of updates; mitigate by rendering every other frame (inconsistent due to touch input/sleep mode).
- Pages render in RGB565. Acid3 score: 90/100. Drag-and-drop: WebKit code ready but not implemented in browser interface (HTML5Test claims supported). Images can be saved to SD and viewed in Camera / uploaded via share features.
- Screens: top `400x240` (viewable `400x215`), touch `320x240` (viewable `320x212` or `320x240` depending on bottom bar). New3DS bottom bar hideable by scrolling / C-stick zoom attempt. A page can span both screens but browser treats bottom screen as only active screen; CSS "bottom" positioning uses bottom-screen height, not cumulative.
- UA detection: `navigator.userAgent.indexOf("Nintendo 3DS")`; also `navigator.platform.indexOf("Nintendo 3DS") > -1`. Mobile-mode detection: `screen.pixelDepth == 16 && navigator.platform == "iPhone"`.
- Scrolling: `document.body.scrollTop`/`scrollLeft` return 0 and setting one resets the other; use `window.scrollTo` to set both.
- Key events: codes `13`=A, `37`=Left, `38`=Up, `39`=Right, `40`=Down fire `onkeydown`/`onkeypress`/`onkeyup`; defaults can't be cancelled; other buttons fire nothing. Old3DS dispatches keypress once per press; New3DS repeats until release. A button's keypress has keyIdentifier `""` (not `"Enter"`) on New3DS. Soft keyboard: keydown code `229`/keyIdentifier `"U+00E5"`, keyup code `0`/`"U+0000"`. Key events suppressed while touchscreen is touched.
- Mouse: `mousedown` only fires after stylus lift or text-selection mode (~1.05s Old3DS, ~0.41s New3DS); mouse events can't be cancelled. Touch events unsupported on Old3DS; `touchcancel` unused; touches can't start in the bottom browser bar but can move into it; rotation angle/radii/pressure always 0; single touch only; touch defaults CAN be cancelled (prevents scroll/highlight/zoom-out/bar interaction).
- System font private-use characters are viewable in the browser.
- Two-screen layout: viewport `width=400, initial-scale=1`; containers e.g. `#topscreen { width: 400px; height: 215px; }`, `#bottomscreen { width: 320px; height: 212px; margin: 0 40px 28px; }`; snap with `window.setInterval(function() { window.scrollTo(40, 215); }, 0);` and add `user-scalable=no` (New3DS only).

### Old3DS browser
- Specs: NetFront® Browser; UA `Mozilla/5.0 (Nintendo 3DS; region; ; en) Version/1.7498.US`; protocols `HTTP1.0/HTTP1.1/SSLv3/TLS1.0`; standards HTML 4.01/XHTML 1.1/CSS 1/CSS 2.1/CSS 3 (partial)/DOM Levels 1-3/ECMAScript/XMLHttpRequest/Canvas (partial); images MPO/GIF/JPEG/PNG/BMP/ICO; no plugins. No `focusin`/`focusout` events.
- UA format: `Mozilla/5.0 (Nintendo 3DS; U; ; <lang>) Version/<version>.<region>.`

| Browser version | CDN title-version | Sysupdate | Notes |
|---|---|---|---|
| 1.7412 | v6 | 2.0.0-2 | initial |
| 1.7455 | v1024 | 2.1.0-4 | .code + CROs updated |
| 1.7498 | v2050 | 4.0.0-7 | .code + CROs + manual CFA |
| 1.7538 | v0 | 4.2.0-9 | first KOR; CROs differ from USA/EUR/JPN |
| 1.7552 | v3075 | 5.0.0-11 | .code + icon + CROs + CFA |
| 1.7552 | v3088 | 7.0.0-13 | main NCCH unchanged; manual CFA only |
| 1.7567 | v4096 | 7.1.0-16 | CXI .code + RomFS data; no CRO updates |
| 1.7585 | v5121 | 9.5.0-23 | fixes public spider webkit vuln + removewinframe |
| None | v6147 | v9.9 CUP dummy | |
| 1.7610 | v6149 | 9.9.0-26 | |
| 1.7616 | v7168 | 10.2.0-28 | |
| 1.7622 | v8192 | 10.6.0-31 | |
| None | v9216 | v10.7 CUP dummy | |
| 1.7625 | v9232 | 10.7.0-32 | |
| 1.7630 | v10240 | 11.1.0-34 | |
| 1.7636 | v11297 | 11.9.0-42 | |
| 1.7639 | v12288 | 11.14.0-46 | |
| 1.7642 | v13313 | 11.15.0-47 | |

- **Heap**: USA/EUR/JPN + KOR allocate heap at `0x08000000` size `0x01A97000`; CHN/TWN use `0x01997000` (exactly `0x100000` bytes smaller).
- v9.9: OSS `WKC_CUSTOMER_RELEASE_VERSION` `"1.8.14"`→`"1.8.16"`, `WKC_WEBKIT_VERSION "532.7"`; `RenderBox.cpp` null-layer guards added (`layer() && hasOverflowClip()` in `scrollLeft`/`scrollTop`, `hasOverflowClip() && layer()` in setters).
- v10.2: slider vuln fixed (`RenderSlider` destructor sets `m_thumb = 0`; `forwardEvent` checks `if (m_thumb)`); `.text` grew `0x10` bytes; OSS `1.8.16`→`1.8.17`.
- v10.6: spider28hax fixed ("2^32 characters long string" vuln); many WebKit vulns fixed; libpng `1.4.12`→`1.4.19`, zlib `1.2.7`→`1.2.8`; `.text` grew `0x478` bytes; `/manual/Manual.bcma` updated.
- v10.7: only version-string values in `.text` + browser-version-check code (no RomFS change).
- v11.1: only version values; RomFS `/cro/oss.cro`, `/cro/webkit.cro`, `/.crr/static.crr`.

### Forced system-update / version check
- v9.9.0-26 added message strings ("In order to use the Internet browser, a system update is required..." / "The Internet browser cannot be used at this time..."). Removed in New3DS v10.2, re-added v10.4 (not Old3DS); New3DS v10.2 crashes via failed assert if these strings are used. Enforcement began October 26, 2015; triggers only on page load, first page access per browser session.
- URL strings from v9.9: Old3DS `https://cbvc.cdn.nintendo.net/CTR/1/<region>`, New3DS `https://cbvc.cdn.nintendo.net/SNAKE/1/<region>`; region = `JPN`/`USA`/`EUR`/`KOR`. From `10.2.0-28` browser: `"1"`→`"2"`; New3DS `10.4.0-29`: →`"3"`. As of Oct 26, 2015 the `"1"` URLs return v9.9's version (decimal string, no `.`), `"2"` returns `0`. Logic: `internal_browserver == server_browserver` triggers the update message (outdated check).
- HTTPC request flow: `HTTPC:InitializeConnectionSession` + `HTTPC:SetProxyDefault`; command `0x250080` twice with `cmd[1]=contexthandle` (`cmd[2]=0x3`, then `cmd[2]=0x6`); `HTTPC:AddTrustedRootCA` 48 times (every cert in `romfs:/browser/rootca.pem` converted to DER, same order); `HTTPC:BeginRequest`; `HTTPC:ReceiveDataTimeout` (recv-size fixed `0x20`); `HTTPC:GetResponseStatusCodeTimeout`; `HTTPC:GetDownloadSizeState`; close context. Raw request example: `GET /SNAKE/2/USA HTTP/1.1\r\nHost: cbvc.cdn.nintendo.net\r\n\r\n`.
- Result cached in savedata; request only re-done after ≥24 hours. Guardable by blocking URLs via proxy; Recovery Mode cannot remove the message. v10.7 fix: diff_timestamp calculation moved to immediately after the block that initializes when `<something>` is all-zero (fixed the version-check bypass).

### Dummy web-browser
- Gamecards v9.9+ include a dummy browser ("dummySpider" internally) that only displays the forced-update message; message files contain only that string; no `"http"` strings in codebin, no RO (no CRO data in RomFS). Updating below v9.8 with a v9.9+ gamecard renders the browser useless until a CDN system update. Gamecards v10.7 and v11.4 (New3DS only) updated it; only difference is title version.

### Savedata
- New3DS: on newer SKATER versions, *all* NAND savedata is under savedata `0x000200BB`, containing only `t.bin` (size `0xadf80`). Timestamps = milliseconds since January 1, 2000 (local time). "Initialize savedata" deletes the file/image then exits; recreated on next start.

| Offset | Size | Description |
|---|---|---|
| `0x68` | `0x4?` | Counter incremented each savedata write |
| `0x70` | `0x8` | Timestamp of last write |
| `0x94` | `0x15?` | All-zeros on non-JPN; JPN with filter disabled: string `"4110-%016llX"` |
| `0xD8` | `0x8` | s64 timestamp for forced-update; negative when update detected, else positive (last no-update check) |

### APT parameters / errors / misc
- URL to load can optionally come from `char[]` string at `paramblk+0` (used when scanning URL QR codes in Home Menu).
- "Failed to load part of this page" can result from failing to load `/favicon.ico` (e.g. plain-HTTP page whose HTTP favicon redirects to HTTPS, then cert-verify fails).
- Example sites: Nintendo 3DS Bookmarks (first pre-installed bookmark), ImageShare (image uploader, source available), jFox (`http://bit.ly/iB7FqW`), Ditto3D (dead link, `http://bit.ly/oVreWA`).

## How to make websites 3DS formatted/fitted

Tutorial by ジョシ (Joshi, Joshi 3DS / gjdog, creator of Joshi 3DS). Full example HTML:

```html
<html>
<meta name="viewport" content="width=320">
 <title>YOUR TITLE</title>
 <head>
 body{margin:0px;}
 #topscreen{height:220px;}
 #bottomscreen{height:212px;}
 </head>
 <div id="topscreen">TOP SCREEN CONTENT</div>
 <div id="bottomscreen">BOTTOM SCREEN CONTENT</div>
 window.setInterval(function(){
 window.scrollTo(40,220);
 }, 50);
</html>
```

Key points: viewport `width=320`, zero body margin, fixed-height `#topscreen` (`220px`) and `#bottomscreen` (`212px`) containers, and a `setInterval` loop calling `window.scrollTo(40,220)` every `50` ms to keep the view snapped to the two-screen layout. Credits: ウッド ジョシュア (Facebook), ジョシ™ (Twitter).