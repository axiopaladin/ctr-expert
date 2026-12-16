# Firmware version notes (3dbrew system update pages)

Exact cleaned text for all individual firmware-version pages in the dump.


## 1.0.0-0

Initial firmware version

Category:Firmware Versions


## 2.1.0-3

The 2.1.0-3 system version released on June 15, 2011 for the original Nintendo 3DS.

# Change-Log
Official USA change-log:
*Improvement to system stability and convenience.

Beginning in early 2016, 2.1.0-3 was installed onto the system's NAND as a necessary installation step for arm9loaderhax, to retrieve a console-specific OTP dump.
As this firmware naturally didn't release for any console aside from the CTR-001 Nintendo 3DS, installation on newer devices nets known issues such as corrupted screen data, softlocks, and potential to software brick on FTR-001/Nintendo 2DS units upon formatting the console.

Category:Firmware Versions


## 2.2.0-X

This update is included in the gamecard System Update CFA starting with "Super Mario 3D Land".

## 00040030
ErrDisp, Home Menu, and the Friends-list applet were updated.

## System Modules
The following system modules were updated: codec, HID, PTM, cecd, dlp, http, NWM, friends, IR, BOSS, news, and NS.

## FIRM and other titles
NATIVE_FIRM and the DS whitelist were updated.

This updated NATIVE_FIRM added support for a new NCSD flag for gamecard savegames. When this flag[7] is set, the new CTR method is used, and the hashed keyY method implemented since 2.0.0-2 is used. This updated NATIVE_FIRM also added EncryptDecryptAes support for keytype8.

The kernels updated with this NATIVE_FIRM now checks the CXI exheader "kernel release version" field, when that field is higher than the current kernel version the kernel will return an error.

Category:Firmware Versions


## 4.0.0-7

Ability to add folders

Probably the biggest new feature, this lets you organise your Home Menu with folders. Here's how they work.
Select an unoccupied tile and select "Create Folder".
Tap "Edit Settings" if you want to name your folder, but remember: only the first letter shows up on its Home Menu icon. The full name appears on the top screen when you tap the folder.
Press your stylus onto an icon for a second and you'll 'pick it up'.
Drag it over to the folder and take your stylus off the screen to 'drop' the icon into the folder.
That's pretty much all there is to it. You can't put folders inside other folders, so don't try to nest them.

Video: http://youtu.be/Uo8cm9rpAA4

eShop Revamp

The other most noticeable improvement is to the eShop. Here's what's new:
* New layout — now split into two rows, the bottom is for easy access to 3DS Download Software, 3DS Virtual Console, DSiWare and 3DS Demos, while the top row is for the usual curated list and 'themes'. The search bar is now at the top, too.
* QR Code option — the 3DS has been able to scan QR codes for ever, but now the eShop gives you a bespoke option. Tap this in the Settings/Other menu, scan a QR code and it'll open the relevant page in the eShop.
* Download Later - You can now choose to download later when downloading. Meaning you can decide to download later after you chose to download it (kind of a cancel button for downloading).

Ability to patch games

This is a big one. Nintendo has added the ability for games — both retail and download — to receive updates in the form of patches or free add-on content. Here's what will be available in future.
Mario Kart 7 will get an update to address glitches. This update will be released in May, so don't go looking for it now.
Mighty Switch Force! will get five extra levels and a quick-retry button, all for free.

ErrDisp updated

ErrDisp was updated however it's unknown what changed. When the ARM11 kernel terminates an application process including when it crashed, the system now returns to Home Menu. Prior to this update, the system hanged when application processes terminated.

TWL_FIRM updated

TWL_FIRM and the whitelist was updated, blocking the savegame exploits for Cooking Coach and Classic Word Games, and blocked flash cards.

Category:Firmware Versions


## 4.4.0-10

# Updates

* NZone hotspot list updated
* TWL_FIRM updated

# Flashcards
TWL_FIRM now checks whether the game card has a savegame EEPROM, therefore blocking almost all flash cards.


## 5.0.0-11

## Official Changelog
* "Users will no longer need to close the Nintendo eShop application to ensure the "Download Later" feature works while the Nintendo 3DS is in Sleep Mode."
* "Other improvements to usability have been made, including the ability to download software update data in the background."
* "Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience."

## Update Failure
In some cases the system failed to install the updated NATIVE_FIRM to the NAND FIRM partitions, thus the system still booted from the previous version of the FIRM stored in the NAND partition which was not written to. This then caused launching the updated System Settings and eShop applications mentioned below to fail, since application CXIs built with the updated CTR-SDK moved the logo data from the ExeFS to a separate NCCH section.

This update failure was fixed with 5.1.0-11. When this FIRM install fails with this update the System Updater is still accessible via the UPDATEFLAG PAD button-combo, since the System Updater title was not yet updated when the FIRM install failed.

## Applications
System Settings, System Transfer, and eShop (including the mint applet) were updated.

Home Menu, Game Notes, Instruction Manual, ErrDisp, and Internet Browser were updated. ErrDisp now displays more debug info on dev/debug units, including what exactly triggered a data/prefetch abort etc.

## System Modules
All system modules were updated.

## NATIVE_FIRM and other titles
NATIVE_FIRM and the whitelist were updated. NGWord and the NZone hotspots title were updated as well.

Multiple NATIVE_FIRM vulnerabilities were fixed, this includes all known Process9 PXI-service code execution vulns at the time when the update was released. These were vulns in Process9 PXI services, the ARM11-kernel flaws which were fixed do not allow ARM11 kernel-mode code-execution. The system does not delete/block 3DS savegame haxx at all with this update, however the code execution haxx used by this was fixed.

The system can now optionally load the CXI logo from a cleartext region in the CXI instead of from ExeFS. NATIVE_FIRM versions prior to 5.0.0-11 can't access the logo data in applications built since 5.0.0-11. Therefore regardless of gamecard system-updates, applications built since 5.0.0-11 can only be run with the 5.0.0-11+ NATIVE_FIRM. Note that only home menu seems to use the NCCH logo data, system modules like NS don't use the logo data.

A new command was added for AMPXI.

Category:Firmware Versions


## 5.1.0-11

## Official Changelog
* "Resolves an issue that may prevent access to the System Settings or other features after a system update error."

## Summary
This update only fixed a FIRM update failure which occurred in some cases.

## System Modules
NS was updated. This updated NS checks Configuration Memory fields every time the system boots, and when those fields are set NS will use command AM:InstallNATIVEFIRM.

## NATIVE_FIRM and other titles
NATIVE_FIRM and CVer were updated. The NATIVE_FIRM changes were minor.

Category:Firmware Versions


## 6.0.0-11

The 6.0.0-11 system update was released on June 17, 2013, in USA. Elsewhere, the system-version is 6.0.0-12.

## Changelog
Official changelog:
* "Users can now back up save data for downloadable versions of Nintendo 3DS software and most Virtual Console games"
* "Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience "

See SD Savedata Backups regarding the SD file-copy .sav backup feature.

## Applications
System Settings and the SAFE_MODE System Updater application were updated. For each region except USA, the Nintendo 3DS Camera application, the StreetPass Mii Plaza application, and the Health and Safety Information application were updated.

The non-USA update for StreetPass Mii Plaza added support for DLC to this application.

## System Titles
Home Menu and NS CFA were updated for SD Savedata Backups. NS was updated for handling the new ctr_backup_black_list file in NS CFA. The Nintendo Zone hotspot list CFA was updated. SD Savedata Backups(for copying the .sav backups on SD etc) is implemented in either NS, or Home Menu / System Settings.

The following system modules were updated: AM, camera, cfg, DSP, GSP, MCU, PTM, CECD, NIM, PS, BOSS, and NWM(including the SAFE_MODE NWM).

## FIRM and other titles
All FIRM titles(NATIVE_FIRM, AGB_FIRM, and TWL_FIRM) were updated, the DS whitelist was updated as well.

All of the ARM11 modules stored in NATIVE_FIRM were updated.

Process9 had the following changes:
* Support for a new gamecard savegame keyY generation method was implemented, enabled via NCSD flags. Every gamecard which has a system-update >= 2.2.0-X(in the System Update CFA NCSD partition) uses the keyY generation method added with 2.2.0-X, therefore every game which would release with this 6.0.0-X system-update would use this new keyY generation method.
* Code which is likely gamecard-related was added/changed as well.
* Various other changes.
* Some cmd-handler code checking the buf-headers' value now uses "& 0xFD" instead of "& 0xFF".
* Process9 no longer uses the CTRSDK heap code.

Category:Firmware Versions


## 6.1.0-12U

The 6.1.0-12U system update was released on July 11, 2013, for USA.

## Changelog
Official changelog:
* "The option to update StreetPass Mii Plaza is now available from the Streetpass Mii Plaza menu"
* "Updating StreetPass Mii Plaza will provide new features, such as the ability to change your Mii character's expression and the ability to purchase new StreetPass Mii Plaza games"

## Updated titles
NVer was updated. The titles which were updated with the non-USA 6.0.0-11 update are now available with this update: Health and Safety Information, Nintendo 3DS Camera, and StreetPass Mii Plaza.


## 6.1.0-11

The 6.1.0-11 system update was released on June 27, 2013, in USA. Elsewhere, the system-version is 6.1.0-12.

## Changelog
Official changelog:
* "Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience."

## System modules and other titles
NS and the cfg module were updated. CVer for the system-version was updated as well.

## FIRM
NATIVE_FIRM was updated.

The only actual updated code in NATIVE_FIRM was FS module and the loader module.

Category:Firmware Versions


## 6.2.0-12

The 6.2.0-12 system update was released on August 6, 2013.

# Changelog
Official changelog:

## Added support for the StreetPass relay feature:
* "The Streetpass relay feature relays StreetPass data from one user that passes a Nintendo Zone to the next user that passes the same Nintendo Zone"
* "For more information on this feature, click here 
## Improved system stability and usability:
* "Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience."

# Updated titles
The following titles were updated: CVer, Nintendo Zone hotspot list, TWL_FIRM, CECD module, and BOSS module.


## 6.3.0-12

The 6.3.0-12 system update was released on September 13, 2013.

# Changelog
Official changelog:

Improved system stability and usability:
* Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience

# Updated titles
The following titles were updated: CVer and NS CFA. The following new title was added, see the title_list: 0004001B00010802. The SD_Savedata_Backups blacklist stored in the NS CFA title was updated to add a new uniqueID to the blacklist.


## 6.4.0-12

The 6.4.0-12 system update was released on November 11, 2013, for only KOR and TWN.

# System Titles
CVer and the Instruction Manual applet were updated.

# See Also
* System update report


## 7.0.0-13

The 7.0.0-13 system update was released on December 9, 2013.

# Change-log
Official change-log:

* Added support for Nintendo Network IDs
* Added support for Miiverse
* Added a Software Update Notification
* Removed the limit to system transfers
* Changed the start-up method of Nintendo 3DS Camera from the HOME Menu to require pressing the L and R Buttons simultaneously
* Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience

# Applications
The following applications were updated: System Settings, Activity Log(non-JPN), Nintendo 3DS Camera(non-JPN), Nintendo 3DS Sound, Mii Maker, StreetPass Mii Plaza, eShop, System Transfer, Face Raiders, and AR Games. A new title was added where the TID-High is the application TID-High.

# System Settings fix
The NVRAM DS settings vulnerability in System Settings was fixed by adding the following code for the string length fields: before copying the data, the updated function will use the actual max length of the string for copying data if the length from the settings is too large.

# System CFAs
NS CFA was updated, 3 new titles with TID-high 0004001B were added as well.

The "area:" archive, an unknown archive, and the "eula:" archive were updated.

The Nintendo Zone hotspot list, CVer, and NVer were updated.

# System Titles
Home Menu, Internet Browser, Friend List applet, swkbd applet, and mint applet were updated. 2 new titles with TID-High 00040030 were added.

# System Modules
The following system modules were updated: cfg, codec, MCU, PTM, AC, CECD, http, NIM, friends, BOSS, and NS were updated. A new system module was added: "act" for handling Nintendo Network accounts.

# FIRM and whitelist
NATIVE_FIRM and the DS gamecard whitelist were updated.

NATIVE_FIRM now supports a new encryption method for certain NCCH sections, when a flag in the NCCH header is set. The keyslot for this is now initialized during NATIVE_FIRM boot from the same function which initializes the 6.0 gamecard savegame keyY, see the NCCH page for details. No 7.0.0-13 system titles seem to use this new encryption, this is presumably enabled by default for all titles built starting with 7.0.0-13+ for non-system titles: the first known title to use this was the updated version of the eShop YouTube application.

Category:Firmware Versions


## 7.1.0-14

The 7.1.0-14 system update was released on December 19, 2013.

# Change-log
Official change-log:

* Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience.

# System Titles
The following titles were updated: eShop application, NVer and CVer, camera module, http module, and the "act" module.


## 7.1.0-15

The 7.1.0-15 system update was released on January 22, 2014.

# Change-log
Official change-log:

* Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience.

# System Titles
The following titles were updated: NVer and the 0004001B00018002 CFA title.


## 7.1.0-16

The 7.1.0-16 system update was released on February 26, 2014 .

# Change-log
Official change-log:

* Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience.

# System Titles
The following titles were updated: NVer and the Internet Browser.


## 7.2.0-17

The 7.2.0-17 system update was released on May 12, 2014.

# Change-log
Official change-log:

* Added e-mail support to Parental Controls, allowing parents that have forgotten their PIN to send themselves an e-mail with instructions on unlocking Parental Controls.
* Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience.

# System Titles
System Settings, eShop, and the NNID Settings application were updated. All three of these applications now use the NCCH encryption added with 7.0.0-13, none of the other updated titles were updated to use the new NCCH encryption.

The USA  0004009B00012302 USA title was updated, the other regions of that title were updated as well. The 0004001B00018002 title was updated. The NZone hotspot list was updated. NVer and CVer were updated. A new file named "masterkey.bin" was added to the CVer RomFS, see here. The mint and olv(Miiverse) applets were updated.

The "eula" CFA was updated, for only EUR.

The following system modules were updated: cfg, HID, NIM, NWM, RO, NS, and act.

# FIRM

NATIVE_FIRM was updated. The only actual updated code in NATIVE_FIRM was Process9, and the FIRM ARM11 modules.

# See Also
* System update report

Category:Firmware Versions


## 8.0.0-18

The 8.0.0-18 system update was released on July 7, 2014.

# Change-log
Official change-log:

* Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience.

# System Titles
eShop, NVer, CVer, and the NZone hotspots list were updated. The "masterkey.bin" file in the CVer RomFS was updated(different u32 value at offset 0x0 and different random data). The "cup_list" file was removed from the CVer RomFS as well.

The 0004009B00012302 USA title(and the equivalent titleIDs for the other regions) was updated. "romfs:/300000.bin" was added, "romfs:/<Region>_<Language>/300000_msbt_LZ.bin" was added for all of the directories in the RomFS too(the msbt files contain messages involving eShop).

All non-SAFE_MODE system modules were updated. The CTRSDK crt0 code was updated: code was added for using svcGetProcessInfo with type=20, the output value is written to a state field. Due to this change, any titles using this additional new code will not work on pre-v8.0 NATIVE_FIRM: this triggers a fatal-error, when ErrDisp was launched successfully to begin with. The CTRSDK LINEAR-memory vaddr->physaddr conversion code was basically replaced with code which uses the above field, however when the vaddr is within the memory for the NS SharedFont the conversion code can use either of the mappings(0x14000000/0x30000000).

Certain modules had the actual module code updated as well, such as GSP and IR, and likely others. GSP and CSND modules were updated to support LINEAR addresses in the range 0x30000000-0x40000000.

Note that unlike past CTRSDK versions(specifically CTRSDK v7.* for system-version v7.x), the CTRSDK version for system-version v8.x is v9.*.

ErrDisp, eShop mint applet(used for accessing eShop outside of the eShop application, like DLC), and SNOTE_AP were updated, these now use the v7.0 NCCH encryption. None of the other updated titles use the v7.0 NCCH encryption(besides the ones which use it already). Due to ErrDisp being updated, this breaks booting 8.0.0-18 on physical <=v4.x systems where the key-data for the v7.0 NCCH crypto wasn't initialized correctly.

# FIRM

NATIVE_FIRM was updated. The ARM9-kernel, Process9, the ARM11-kernel, and all of the ARM11 FIRM-modules were updated.

Process9 had minor / various other changes, including gamecard-related code changes. Support for new exheader/accessdesc fields were implemented. FSPXI:GetSpecialContentIndex was updated to add support for a new value(unknown where the field for that originates). Process9 now uses VRAM size 0x600000 instead of 0x400000 for FIRM(during FIRM launch) section address+size verification, and for the memory-clear code for the FIRM-launch panic function.

The LINEAR memory region has been moved to virtual address 0x30000000, however in certain cases the 0x14000000 mapping is used instead for backwards-compatibility(see here and here). When the v8.0 NATIVE_FIRM is running, any process which uses the new 0x30000000 LINEAR-memory mapping will not work with <v8.0 system-modules for LINEAR memory(such as GSP/CSND module).

Most of the ARM11 FIRM-modules changes are likely minor. Certain code in pm-module was updated to clear bitmask 0xF0000000 in programID-lows(other code in pm-module was changed too). When handling the exheader dependency list, pm-module now skips handling titles in this list which have any bits in programID-low bitmask 0xF0000000 set(this is currently hard-coded). The exheader dependency list handling change is for the New 3DS system-module(s), which do not exist on 8.0.0-18.

ARM11 kernel changes(besides various other (minor) changes):
* Multiple SVCs were stubbed(that is, these only return an error now).
* The code for svcControlMemory was updated.
* The code for svcGetProcessInfo was updated: previously a total of 9 type values were handled, this now handles a total of 24 type values.
* The code for svcStartInterProcessDma was updated. When the DmaConfig userland->kernelmode data-copy fails(like when the DmaConfig address is not readable from userland), this SVC now returns an error. Certain fields in the DmaConfig structure are now validated.
* The end-address for process memory has been changed from virtual-address 0x20000000, to 0x40000000. Therefore, the L1 MMU table size for each process is now 0x1000-bytes, previously it was 0x800-bytes.
* The KProcess structure was changed.
* The privileged-mode memory layout was changed, see here.

# See Also
* System update report

Category:Firmware Versions


## 8.1.0-18

The 8.1.0-18 system update was released on July 24, 2014.

# Change-log
Official change-log:

* Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience.

# System Titles
CVer and the HTTP system-module were updated. The NCCH encryption used for both of these titles was not changed.

The HTTP-module update appears to be just a rebuild for the latest FIRM revision(from 8.0.0-18). The previous version had "[SDK+NINTENDO:Firmware-02_44_05]" in the NCCH plain region(old pre-release revision), the current version had that updated to "*_06]"(which matches the current FIRM revision). Note that there's other system-modules which were updated with 8.0.0-18, which were built for FIRM revision <6.

# See Also
* System update report


## 8.1.0-19

The 8.1.0-19 system update was released on August 7, 2014.

# Change-log
Official change-log:

* Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience.

# System Titles
The only titles which were updated are the eShop application, and NVer. The eShop title is still built with the CTRSDK for system-version v7.x. The only change was the "ExeFS:/.code": the .text size increased by 0x20-bytes.

# See Also
* System update report


## 9.0.0-?

#REDIRECT 9.0.0-20


## 9.0.0-20

The 9.0.0-20 system update was released on October 6, 2014.

# Change-log
Official change-log:
* Users can now use themes to customize the design and sounds of the HOME Menu
*      Five themes are pre-installed and additional themes can be purchased from the Theme Shop
*      Themes can be changed by using settings located within the HOME Menu settings
* A feature has been added that allows users to capture screenshots of their HOME Menu
* The Nintendo eShop Title Information page has been updated to provide easier access to any available videos, demos, user reviews, and other information
* Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience

See here regarding themes.

# System Titles
## 3DS
The following system-modules were updated: AM, camera, cfg, codec, gsp, hid, ac, cecd, CSND, dlp, http, ndm, NIM, NWM, SOC, SSL, PS, friends, IR, BOSS, news(notifications), RO, NS, and act. For at least some of these modules(including NWM), this was just a rebuild with the latest CTRSDK(only change in .code was the CTRSDK version value(s) used with ErrDisp).

The following applications were updated: System Settings, Download Play, Nintendo 3DS Camera, eShop, System Transfer, and NNID settings.

The following "applets" were updated: ErrDisp, Home Menu, camera, Instruction Manual, Game Notes, Friend List, Notifications, error, Software Keyboard, appletEd, PNOTE_AP, SNOTE_AP, extrapad, mint, Miiverse, and Miiverse memolib.

An applet with TID-low 00008B02 was added, "solv3". The description from the ExeFS icon is "Post to Miiverse".

The following titles were also updated: 0004009B00012302, EULA CFA, NGWord bad word list CFA, Nintendo Zone hotspot list CFA, NVer, CVer, 0004001B00018002, 0004001B00018102, and 0004001B00018202.

NS_CFA was updated, the following new file was added to the RomFS: "qtm_black_list".

### Old3DS FIRM
NATIVE_FIRM was also updated.

The Process9 FIRM-launch code now "clears" certain AES keyslots, see here.

### Application crashes
Starting with 9.0.0-20 on retail, the system may now triggers a fatal-error when an application crashes(this is the error-code fatal-error). At the time of writing this does not apply to New3DS.

This error(0xd8c3fbf3) is caused by Home Menu failing to allocate LINEAR-memory.

## New3DS
This update added the system-titles for New3DS to SOAP, for the following regions: USA, EUR, and JPN. See here for the launch-day JPN New3DS system-version.

Most of the New3DS titles listed from SOAP here are from the launch-day system-version available on CDN. Some of the actual New3DS-specific changes with 9.0.0-20, is that the following New3DS titles were updated: NATIVE_FIRM and NVer. The latest version of both of these titles have the same HTTP Last-modified date as the 8.1.0-0_New3DS.

The New3DS version of the Internet Browser was added, the exheader name is "SKATER"(original 3DS name was "spider").

The following New3DS-only system applications were updated: microSD Management, "menu" placeholder application, and the "cherry" placeholder application.

This update also added the newly updated System-Transfer application(not New3DS specific) to New3DS. This title is not installed with 8.1.0-0_New3DS.

The following New3DS-specific system modules were updated: Camera, nfc, mvd, and qtm.

See Title_list for the rest of the titles which got updated on New3DS with 9.0.0-20(note that 8.1.0-0_New3DS has certain 9.0.0-20 titles pre-installed).

# See Also
System update reports:
* http://yls8.mtheall.com/ninupdates/reports.php?date=10-06-14_08-05-03&sys=ctr
* http://yls8.mtheall.com/ninupdates/reports.php?date=10-06-14_08-15-03&sys=ctr
* http://yls8.mtheall.com/ninupdates/reports.php?date=10-06-14_08-25-03&sys=ctr
* http://yls8.mtheall.com/ninupdates/reports.php?date=10-06-14_08-35-12&sys=ctr

Category:Firmware Versions


## 9.1.0-20J

The Japan-only 9.1.0-20J system update was released on October 10(11 in Japan), 2014.

# Change-log
See here for the Japanese changelog. Among other things, this added theme support to the JPN Home Menu.

# System Titles
The following titles were updated: Home Menu and CVer.

The version of JPN-region New3DS application title 000400102002CA00 listed in SOAP was changed to v0, originally this title was added under SOAP with the Oct 2 JPN-only "update" as v1. Note that this title wasn't actually changed, the TMD is identical besides the title-version. Both versions of this title already existed.

# See Also
System update report: http://yls8.mtheall.com/ninupdates/reports.php?date=10-10-14_12-05-04&sys=ctr


## 9.2.0-20

The 9.2.0-20 system update was released on October 29, 2014.

# Change-log
Official change-log:
* Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience.

# System Titles
Home Menu and CVer were updated.

# See Also
* System update report


## 9.3.0-21

The 9.3.0-21 system update was released on December 8, 2014.

# Change-log
Official change-log:

Changes to the HOME Menu:
* A Shuffle Favorites feature has been added under Change Theme in HOME Menu Settings. Users can choose multiple themes and have their theme change when the system is left in Sleep Mode from the HOME Menu or turned on after being off
* Available software updates can now be downloaded from the HOME Menu
* Users can now capture screenshots with both the upper and lower screens included
Improvements to system stability and usability:
* Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience

Japanese New3DS-exclusive change log:
* Added support for various Japanese NFC wallets
* Added "amiibo Settings" in HOME Menu
* It is possible to delete the data which registered the owner and nickname of amiibo, written to amiibo.

# System Titles

The following new titles were added: Fangate_updater, Old3DS NFC system-module, and the amiibo Settings system-applet.

The following applications were updated: eShop and Nintendo Network ID Settings.

The placeholder New3DS "menu" application was updated for all regions, this is still stubbed. Likewise for the USA placeholder "friend" application. The JPN New_3DS Health and Safety Information application was updated.

The following applets were updated: Home Menu, Miiverse, memolib, appletEd, PNOTE_AP, and mint.

The New3DS Internet Browser was updated for all regions.

CVer, NVer, and New3DS NVer were updated. The bad-word list and the NZone hotspot list were updated.

0004009B00012302 + equivalent titleIDs for other regions and 0004001B00018002 were updated.

The following system-modules were updated: Cfg, HID, AC, NIM, IR, RO, NS, act, camera(Old3DS), GSP(Old3DS), and i2c(Old3DS).

The following New3DS system-modules were updated: camera, GSP, i2c, nfc, and qtm.

Old3DS and New3DS NATIVE_FIRM were updated.

# Details
Multiple system flaws were fixed, this includes a later-stage system flaw(separate from anything listed in the below NATIVE_FIRM section) used in Ninjhax. Ninjhax was not completely blocked.

Support for amiibo was added. Support for the Old3DS NFC peripheral(which communicates with 3DS via IR) was added.

All updated New3DS titles now use New3DS-specific NCCH crypto, see here.

# NATIVE_FIRM
Most of the ARM11 kernel changes were to fix an ARM11 kernel flaw.

All ARM9 kernel changes:
* The ARM9 kernel equivalent of the above code involved with the above ARM11 kernel flaw was updated, the changes for that are exactly the same.
* An unknown kernel function was updated, this function seems to be ARM9-kernel specific.

All Process9 changes:
* The code for validating the exheader was updated: the total number of service-access-control entries this uses was changed from 0x20 to 0x22, and the valid range for "ARM9 Descriptor Version" was changed.
* Keytype value 0x9 support was added to PSPXI:EncryptDecryptAes.
* The New3DS-only commands for Process_Services_PXI were removed, the code/data for those were moved into NFC module.
* Support for New3DS-only NCCH encryption was added.
* Support for gamecard savedata encryption using New3DS-only keyslots was added, see here.

# See Also
System update reports:
* http://yls8.mtheall.com/ninupdates/reports.php?date=12-08-14_07-05-03&sys=ctr
* http://yls8.mtheall.com/ninupdates/reports.php?date=12-08-14_07-15-03&sys=ctr
* http://yls8.mtheall.com/ninupdates/reports.php?date=12-08-14_07-25-04&sys=ctr
* http://yls8.mtheall.com/ninupdates/reports.php?date=12-08-14_07-35-04&sys=ctr
* http://yls8.mtheall.com/ninupdates/reports.php?date=12-08-14_07-45-04&sys=ctr

Category:Firmware Versions


## 9.4.0-21

The 9.4.0-21 system update was released on December 11, 2014.

# Change-log
Official change-log:
* Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience.

# System Titles
The following titles were updated: CVer and Home Menu.

# See Also
System update report: http://yls8.mtheall.com/ninupdates/reports.php?date=12-11-14_07-05-04&sys=ctr


## 9.5.0-22

The 9.5.0-22 system update was released on February 2, 2015.

# Change-log
Official change-log:
* Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience.

# System Titles
The following titles were updated: eShop, Home Menu, CVer, and Old3DS/New3DS NVer.

The GPIO system-module and the NFC New3DS system-module were updated.

Old3DS/New3DS NATIVE_FIRM was updated. None of the Old3DS/New3DS system-titles updated with 9.5.0-22 actually require this NATIVE_FIRM.

## Home Menu
These changes are minor, this includes removal of some throw_fatalerr() func calls.

## GPIO system-module
These changes are minor. Code was added to the function handling GPIO service command 0x000A0042, for closing the input handle when an error occurs in this function.

## NATIVE_FIRM
In Old3DS/New3DS Process9 only *one* u32 was changed: the address of the FIRM header used during FIRM launch. This fixes firmlaunch-hax.

There was no actual code changes in the ARM11 kernel.

## New3DS NATIVE_FIRM
The ARM9-loader has added a new keyX with keyslot 0x16 that is generated on hard-boot. The ARM9 binary is now encrypted with this keyslot, instead of the original one.

This new crypto is rather useless due to Nintendo failing yet again. The flaws which allowed for this were fixed with 9.5.0-X.

# See Also
System update reports:
* http://yls8.mtheall.com/ninupdates/reports.php?date=02-02-15_07-05-07&sys=ctr
* http://yls8.mtheall.com/ninupdates/reports.php?date=02-02-15_07-17-33&sys=ctr
* http://yls8.mtheall.com/ninupdates/reports.php?date=02-02-15_07-38-28&sys=ctr
* http://yls8.mtheall.com/ninupdates/reports.php?date=02-02-15_07-55-18&sys=ctr

Category:Firmware Versions


## 9.5.0-23

The 9.5.0-23 system update was released on March 2, 2015.

# Change-log
Official change-log:
* Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience.

# System Titles
NVer and the 0004001B00010802 title were updated(contents of dummy.txt in RomFS was changed from 1-byte "0" to "1").

The Old3DS Internet Browser was updated, see here for details. The WebKit build used for the browser was updated which fixed a public Old3DS browser exploit, however this WebKit build is still old since other newer vuln(s) from the same year as that one are still not fixed.

# See Also
System update reports:
* http://yls8.mtheall.com/ninupdates/reports.php?date=03-02-15_07-05-03&sys=ctr
* http://yls8.mtheall.com/ninupdates/reports.php?date=03-02-15_07-05-11&sys=ktr


## 9.6.0-24

The 9.6.0-24 system update was released on March 23, 2015. 

# Change-log
Official change-log:
* A Home Menu Layout setting has been added to HOME Menu Settings. Users can save and load up to 8 layouts of the HOME Menu with different theme and software icon arrangements
* Additional categories have been added to the Theme Shop under “View More” for easier navigation
* Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience

* Nintendo 3DS, Nintendo 3DS XL, and Nintendo 2DS Systems Only:
** amiibo Settings has been added to HOME Menu Settings. amiibo Settings allows users to register an amiibo owner and nickname, delete data written to an amiibo by supported software, or reset an amiibo*
**This feature will require a peripheral device scheduled to launch in 2015

# System Titles
All updated New3DS-only titles except for NVer and NATIVE_FIRM were switched to the new NCCH crypto.

The following system applications were updated: System Settings, eShop, and System Transfer.

The New3DS-only placeholder menu system-application was updated(still a stub).

The following system applets were updated: Home Menu, error applet, mint, Miiverse applet, amiibo Settings, and the New3DS Internet Browser.

The following system-modules were updated: Config, GSP(Old3DS/New3DS), PTM(Old3DS/New3DS), Download Play, HTTP, NIM, SSL, IR, NS, act, and NFC(Old3DS/New3DS).

The following CFAs were updated: 0004009B00010402, 0004009B00012302(and the equivalent non-USA-region titles), NGWord bad word list, Nintendo Zone hotspot list, NVer(Old3DS/New3DS), CVer, and 0004001B00018002. CVer had a new file added to RomFS.

The Old3DS Fangate_updater title was updated.

Old3DS/New3DS NATIVE_FIRM was updated.

Many other titles were updated/added for only KOR-region.

## New3DS NATIVE_FIRM
### arm9loader
The arm9loader was updated. 

Old version of firm generated and initialized keyX for keyslots 0x15, 0x16, 0x18-0x1F. This version keeps the old algorithm for keyslots 0x11, 0x15, 0x18. 

For keyslots 0x16, 0x19-0x1F it uses a new key for keyslot 0x11, but the actual algorithm has not been changed. This time the keyslot 0x11 seed is loaded from (nand_sector96+0x10) instead of (nand_sector96+0). They also changed the initialization vector for the 0x19-0x1F key-generation to a new hardcoded key.

Since we don't know the decrypted value at (nand_sector96+0x10), we don't know the new key for keyslot 0x11, and we cannot generate keys for the updated keyslots 0x16, 0x19-0x1F. Thus they plugged their hole and we can no longer decrypt arm9-binary without an arm9 code-execution exploit compatible with 9.6.0-X or <tricks where some of these *require* nand-modding>.

On panic, arm9loader now clears keyslots 0x15, 0x16, 0x18, 0x19, 0x19-0x1F. Previous versions only cleared 0-7, 0x15, 0x16.

### Process9
The only actual code change for New3DS-only Process9 was that support for a new NCCH crypto flag 0xB was added.

## NATIVE_FIRM
The ARM11-kernel and Process9 were updated. All of the ARM11-modules were updated, FS-module had the most changes among these modules.

The following is all of the changes for the (Old3DS) ARM11-kernel:
* 4 functions all with the same following changes were updated, one of these functions is called by svcWaitSynchronization1. Code was added which checks whether a certain s64 variable is <=0, when it is the variable value is set to 0x7FFFFFFFFFFFFFFF.
* The only other updated function appears to be memory related?

# See Also
System update reports:
* http://yls8.mtheall.com/ninupdates/reports.php?date=03-23-15_08-05-03&sys=ctr
* http://yls8.mtheall.com/ninupdates/reports.php?date=03-23-15_08-05-13&sys=ktr

Category:Firmware Versions


## 9.7.0-25

The 9.7.0-25 system update was released on April 20, 2015. 

# Change-log
Official change-log:
* Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience.

# System Titles
Old3DS/New3DS NVer was updated. CVer was updated. The eShop application was updated.

Home Menu was updated.

The DSP and notifications(see here for the changes) system-modules were updated. The Old3DS(not New3DS) NFC module was updated.

The latest already-available versions of the following TWL titles were added to the New3DS system-update SOAP response title-list: DS Internet, Download Play, and card whitelist(previously those titles were not included in the New3DS SOAP title-list at all).

Many titles were added to the KOR New3DS SOAP title-list.

The following Old3DS KOR-only title was updated: 0004009B00015502.

# CTRSDK update
Each of the updated system-titles include the following updated CTRSDK function change.

Originally the "stack region" ctx init function just called another function with: ctx=<addr>, address=0x0E000000, and size=0x02000000. With this new version, svcQueryMemory is used to find the first 0x1000-byte unmapped memory starting at 0x0FFFF000(stopping at 0x0E000000 if it ever gets that far), decreasing the address by 0x1000 each time when the memory is mapped. Once finished, it then calls the above function with: ctx=<addr>, address=0x0E000000, and size=<locatedunmapped_memaddr>-0x0E000000. Hence, this region now ends at <allocatedmainstack-0x1000>.

# See Also
System update reports:
* http://yls8.mtheall.com/ninupdates/reports.php?date=04-20-15_08-05-03&sys=ctr
* http://yls8.mtheall.com/ninupdates/reports.php?date=04-20-15_08-05-11&sys=ktr


## 9.8.0-25

The Old3DS+New3DS 9.8.0-25 system update was released on June 1, 2015 for all available regions.

No security flaws were fixed.

# Change-log
Official change-log:
* Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience.

# System Titles
All of the following titles were updated for Old3DS+New3DS: Home Menu, CVer, NS, and mint (eShop applet).

Home Menu was only updated for USA, EUR, and JPN. 

## Home Menu
The *only* changes here(besides exheader .text size) was that the codebin got updated: .text was previously 0x00204C6C, it's now 0x00204D44. 4 functions were updated:
* L_105f38: This is the function handling application auto-booting. Previously auto-booting of the gamecard via the icon flag only happened when L_2317ec(L_2317ec address is for the current version) returned 0. Now, that function must return 0, or the gamecard uniqueID from AM:GetTitleIDList must match 0xF802A.
* L_1fc374: The following was added at the end right before "return 0;": if(L_215ba0()==0xc8613914)return 9;
* L_23ea9c: The code after the L_1fc374 call was updated: when retval==9, a new code-block is executed: ret=L_1fc374(...); if(ret!=2){return 1;} <jump to code which is also executed for the L_1fc374 call before this with retval==2>
* L_23f068:
** The value passed to L_1fc374() sp8 was changed from 500 to 400(r9 is set to 400, before entering the loop here).
** When L_1fc374 returns 9, the following is now done: r9-= 100; if(s32 r9<=0)return 1; <"continue;" the loop>
** Code was added @ 23f2c4: if(someval==0){<r0=ptr on the stack> <execute 3 nops> <"break;" from the loop>}
** The previously hard-coded "if(u32 val <= u32 otherval+500)someval = 0;"(someval is the same one as above) was changed to "if(u32 otherval+<above r9 variable> >= val)someval = 0;"
** The loop ends(besides "break;") once someval==0.

## NS
The only actual change in functionality was that the function initializing the NS internal titleID list was updated.

# See Also
System update reports:
* http://yls8.mtheall.com/ninupdates/reports.php?date=06-01-15_08-05-03&sys=ctr
* http://yls8.mtheall.com/ninupdates/reports.php?date=06-01-15_08-05-12&sys=ktr


## 9.9.0-26

The Old3DS+New3DS 9.9.0-26 system update was released on July 13, 2015 for all available regions.

# Change-log
Official change-log:
* Further improvements to overall system stability, system security, and other minor adjustments have been made to enhance the user experience

# System Titles
All of the following titles were updated for Old3DS+New3DS: Home Menu(only for certain regions), CVer, and NVer.

Both platforms' browsers (spider and SKATER) were updated, see here for details.

The Taiwan amiibo Settings system-applet was added.

# See Also
System update report(s):
* https://yls8.mtheall.com/ninupdates/reports.php?date=07-13-15_08-05-03&sys=ctr
* https://yls8.mtheall.com/ninupdates/reports.php?date=07-13-15_08-05-13&sys=ktr


## 10.0.0-27

The Old3DS+New3DS 10.0.0-27 system update was released on September 8, 2015. This Old3DS update was released for the following regions: USA, EUR, JPN, CHN, KOR, and TWN. This New3DS update was released for the following regions: USA, EUR, JPN, CHN, and KOR.

Security flaws fixed: yes, see the ARM11-kernel section here.

# Change-log
Official USA change-log:
* Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience

# System Titles
<fill this in (manually) later>

## NATIVE_FIRM
Minus configmem init, exactly 4 functions were updated in the ARM11-kernel(at least one was for fixing a security issue). See here for details on that.

Only the following FIRM ARM11 modules were updated with the codebin:
* FS module was updated.
* Loader module was updated, the only change was that the version value passed to FS:InitializeWithSdkVersion was changed from 0x0b0201c8 to 0x0b0400c8.

## Process9
One of the changes was that main() was updated. Three functions(two initialization functions + launch_firm()) which were previously called directly are now called via a wrapper function with a funcptr parameter. As a result, the main() prologue/epilog changed. This is for temporarily relocating the stack elsewhere(same relocated-stack-addr for all func-calls), just for calling the funcptr(all registers except for r0..r3 are saved/restored before/after calling the funcptr).

Some FS-related code seems to have been changed.

There's also some new UTF-16 strings in the .(ro)data, but there's no(?) known code which actually uses these.

### New3DS-only
No actual code/data was changed in the arm9loader.

During loading, kernel9 copies the entire Process9 NCCH to a relocated base-addr, which is: endaddr - ncchsize. On Old3DS, endaddr is 0x080fffe0. On New3DS, endaddr was 0x080fffe0 prior to v10.0-FIRM, now it's 0x0817ffe0.

The Process9 .bss(which contains the proc9 heaps too) is larger now: previously the .bss ended at address 0x080ff080, now it ends at 0x08117040.

Therefore, *all* of the extended New3DS-only arm9mem gets overwritten during FIRM boot with v10.0.

There were no New3DS-only Process9 code changes.

# See Also
System update report(s):
* http://yls8.mtheall.com/ninupdates/reports.php?date=09-08-15_09-34-44&sys=ctr
* http://yls8.mtheall.com/ninupdates/reports.php?date=09-08-15_09-34-53&sys=ktr

Category:Firmware Versions


## 10.1.0-27

The Old3DS+New3DS 10.1.0-27 system update was released on September 14, 2015. This Old3DS update was released for the following regions: USA, EUR, JPN, KOR, and TWN. This New3DS update was released for the following regions: USA, EUR, JPN, and KOR.

Security flaws fixed: no.

# Change-log
Official USA change-log:
* Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience

# System Titles
CVer and the mint applet were updated. For USA, EUR, JPN, and KOR, Home Menu was updated.

The TWN update was Old3DS-only, for that only CVer and mint was updated.

## Home Menu
The *only* changes in Home Menu was that the codebin was updated. Besides some UTF-16 strings in .(ro)data which gets updated for each Home Menu version, the only actual changes were with 2 functions:
* L_1bc7f8(previous version is at L_1bc7f8): When writing u64 ~0 in the first loop(the loop with 360 iterations), this now writes value 0x1 to u8 _this+8. Same change with the code at the end of this function.
* L_1bd8f4(previous version is at L_1bd8e4): Same change with the first loop as the above function.

These appear to be for icon handling, but this is very minor since this is just additional state writing.

# See Also
System update report(s):
* http://yls8.mtheall.com/ninupdates/reports.php?date=09-14-15_08-05-04&sys=ctr
* http://yls8.mtheall.com/ninupdates/reports.php?date=09-14-15_08-05-13&sys=ktr


## 10.2.0-28

The Old3DS+New3DS 10.2.0-28 system update was released on October 19, 2015. This Old3DS update was released for the following regions: USA, EUR, JPN, CHN, KOR, and TWN. This New3DS update was released for the following regions: USA, EUR, JPN, and KOR.

Security flaws fixed: see below.

# Change-log
Official USA change-log:
* Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience

# System Titles

The following titles were updated: Home Menu, CVer, Old3DS+New3DS NATIVE_FIRM, Old3DS+New3DS Internet Browser, and NVer.

## NATIVE_FIRM
The only FIRM sysmodule that was really updated is the following, minus a single word in the FS-module codebin.
* pm was updated. PMApp:LaunchTitle now executes svcBreak() when trying to launch safe-mode sysmodule/applet titles.

For Old3DS, the FIRM arm9-section wasn't changed at all: same FIRM section hash from the previous version. Nothing was really changed in the New3DS arm9-section either.

No code in the ARM11-kernel was changed(the binary is *exactly* the same minus two words involved with configmem version fields init).

## Home Menu
Only the codebin was changed. The size of .text only increased by 0x18-bytes.

Only one function was updated: the theme-loading function. The changes in this code block the latest version of menuhax at the time of sysupdate release. See here for details.

## Internet Browser
See here for details, vuln fixing included.

# See Also
System update report(s):
* http://yls8.mtheall.com/ninupdates/reports.php?date=10-19-15_08-05-19&sys=ctr
* http://yls8.mtheall.com/ninupdates/reports.php?date=10-19-15_08-05-28&sys=ktr

Category:Firmware Versions


## 10.3.0-28

The Old3DS+New3DS 10.3.0-28 system update was released on November 9, 2015. This Old3DS update was released for the following regions: USA, EUR, JPN, KOR, and TWN. This New3DS update was released for the following regions: USA, EUR, JPN, and KOR.

Security flaws fixed: no.

# Change-log
Official USA change-log:
* Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience

# System Titles
CVer, Home Menu, and the mint applet were updated.

## Home Menu
Exactly 4 functions were updated, these functions appear to be gfx related.

# Server-side NNID NVer update
The URL used for NNID login(domain is account.nintendo.net) now returns a sysupdate-required error when the 3DS sends a NVer value that's older than the one for X.X.X-28. With this change at the time this update was released, the installed NVer has to be at minimum the one from 10.2.0-28. This was a server-side change. This HTTPS request is done by the act sysmodule.

This apparently also affects systems which don't have NNID-linked, it's unknown when exactly this change was done server-side(it was after v10.3 release at least).

# See Also
System update report(s):
* http://yls8.mtheall.com/ninupdates/reports.php?date=11-09-15_07-05-19&sys=ctr
* http://yls8.mtheall.com/ninupdates/reports.php?date=11-09-15_07-05-28&sys=ktr


## 10.4.0-29

The Old3DS+New3DS 10.4.0-29 system update was released on January 18, 2016. This Old3DS update was released for the following regions: USA, EUR, JPN, CHN, KOR, and TWN. This New3DS update was released for the following regions: USA, EUR, JPN, CHN, and KOR.

Security flaws fixed: yes, see below.

Old3DS/New3DS browserhax and menuhax were not fixed(the Old3DS browser wasn't even updated).

# Change-log
Official USA change-log:
* Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience

# System Titles

## NATIVE_FIRM
memchunkhax2 was partially fixed by reading the MemoryBlockHeader next pointer before it is mapped to userland, but it can still be exploited using GPU. Only one function was changed in arm11kernel.

The only updated FIRM sysmodules were fs and loader, for fs only a version-field in .code was updated used with a debug NOP-instruction.

### loader
The loader process .text was previously 0x331C-bytes, it's now 0x36F0-bytes.

All code changes:
* Some code using svcGetSystemTick was added. This is used by L_14002670.
* L_140022b8(L_14002234 in previous loader version): This is the function which calls L_140025f0. Code was added between the code which loads the memregion value from exheader, and the func call for mapping it(L_140025f0). This new code determines what to pass for the L_140025f0 insp4 flag. By default the value passed for that flag is 0.
** When the process memregion is APPLICATION, the programID is for a CTR title, and the uniqueid matches the eShop system-application(all regions including CHN), the flag is set to 1.
** When the process memregion is SYSTEM, the flag is set to 1 when the reslimit_category is not LIB_APPLET.
* L_140025f0(L_140024e4 in previous loader version) now calls another function(L_14002670) instead of svcControlMemory directly, for mapping the codebin memory. The insp4 flag from the L_140025f0 input is passed to L_14002670 as sp0.
* L_14002670: New function used for mapping the codebin. When the insp0 flag is zero, this does the normal memory-mapping, otherwise a special memory-mapping codepath is used. This codepath still uses the same memregion specified in the exheader.

The special memory-mapping codepath is basically a method of mapping the codebin with svcControlMemory using up to 8 chunks, each with a random size. Each chunk is done in a random order. Since the allocation order is random, this also means the order of each .text chunk in physmem is random too. When the total size of the randomized page-count is less than the required amount, an 8th chunk is used to pad the total size to the exact required size. It appears the total combined size used with svcControlMemory is always exactly the same as what's required for the codebin.

Regarding chunk size calculation:
* s32 maxval = (codebin_totalrequiredpages - pagepos) >> 4;
* The above maxval field is set to 15 if it's >=15.
* pagecount = L_14001730(maxval);
* pagecount = (pagecount+1) << 4;
* chunksize = pagecount << 12;

This is an attempt at randomizing the layout of physmem .text, due to gspwn.

### ARM9
There were no New3DS-only changes in Process9, the arm9loader wasn't changed either.

There were exactly 4 updated functions in Process9, all of these involve NTRCARD:
* The first two functions had code added which clears a certain state field to 0 around the beginning of the function.
* The third function now passes value 0x1000 as inr2 when calling the fourth function.
* The fourth and last function, this is the function used for reading the card header. A buffer-overflow check was added in the NTRCARD reading loop: "if(out_bufpos >= inr2)".

## NS
NS added a new APT command used by Home Menu which now checks whether IronFall is on the latest version before launching; if it is on an exploitable version and the function is called to launch IronFall the system will refuse to launch the title(it's unknown what exactly caused a "reboot" here). This check is done again before launching the title, throwing an error if it fails.

All NS code changes:
* L_103e6c(prev ver at L_103e6c): APT cmd-handler, this was updated for the command mentioned above.
* L_1086f4: New function, this is called by the above cmd-handler. This basically just calls L_10b1cc.
* L_10b1cc: New function, this is the actual APT:IsTitleAllowed implementation. Returns 0 for blocked, 1 for allowed.
** The beginning of this function is the same as L_10d598, without the u16 check right away.
** This initializes amu, then uses AM:GetTitleInfo with the input programID(mediatype is hard-coded to SD). If the latter returns an error, this will exit with retval0.
** If u16 entry+4 is < (titleversion>>10), this then exits with retval1.
** Then the AM:GetTitleInfo + versioncheck code is repeated using the update-data title.
** This lastly exits, with retval1 if the update-data titlever is newer than the entry one.
* L_10d598: New function, only called by L_10df40. This is the internal-NS-only version of the APT:IsTitleAllowed code. Returns 0 for blocked, 1 for allowed.
** This immediately returns 1 when the mediatype isn't SD, or when the title isn't a CTR title.
** Then it loads the uniqueid from the input struct, for determining which entry to use from a table in .rodata. The uniqueid is compared with hard-coded constants in the function code itself, even though the table contains the uniqueids too. The code looks like: "if(uniqueid == constant0) {entryptr = addr0} else if ...". When no entry is found, this immediately returns 1.
** Lastly, if input_version_value is <= u16 entry+4, this returns 0, otherwise 1 is returned.
* L_10df40(prev ver at L_10ddd4): This appears to be the main function used by NS for launching titles in general(minus NSS:LaunchTitle used by the *hax payloads). Code was added for calling L_10d598() in two locations. The version value passed to L_10d598 here is the title NCCH remaster-version. When that function returns , this code returns error 0xC8A0CC04.

See here regarding the contents of that table.

## Home Menu
The code changes for Home Menu appear to be just title/AM related / GUI.

Code was implemented for using APT:IsTitleAllowed mentioned above. This is only done after VersionList handling(for example when one tries to launch the app without updating), prior to doing the actual application launch. When that returns 0, Home Menu will display a message using the following text from new message-strings:
 You need to update this 
 software before you can
 launch it.

## SpotPass sysmodule
Only one function was changed in the BOSS/SpotPass sysmodule, the changes in this function seem to be minor.

## Internet Browser
Only the New3DS Internet Browser was updated, see here for that.

## eShop system-application
Some ratings-related strings were added to the main codebin("ratPEGI_U_02" and "detailPEGI_D_01").

The message files were updated:
 diff --git a/v19465/tiger.msbt.lz.decom.wstrs b/v20482/tiger.msbt.lz.decom.wstrs
 index 2a3a24e..55358d0 100644
 --- a/v19465/tiger.msbt.lz.decom.wstrs
 +++ b/v20482/tiger.msbt.lz.decom.wstrs
 @@ -258,6 +258,7 @@ Charts
  Search Results: 
  Price: TBD
  Offers in-game purchases
 +Video 
  This software is currently unavailable.
  Page 
  Go to Page

## mint
Only the main codebin was updated, nothing changed with strings in that codebin(besides a string containing a version which gets updated for each mint update).

## 0004009B00012302
The USA 0004009B00012302 CFA(and the equivalent titleIDs for the other regions) was updated, the following message was added to 20000_msbt_LZ.bin:
 An error has occurred.
 Please check if there is corrupted data
 in Data Management 
  Nintendo 3DS
 in the System Settings.
 If the problem persists, please
 make a note of the error code
 and visit support.nintendo.com.

# See Also
System update report(s):
* http://yls8.mtheall.com/ninupdates/reports.php?date=01-18-16_07-00-49&sys=ctr
* http://yls8.mtheall.com/ninupdates/reports.php?date=01-18-16_07-00-58&sys=ktr

Category:Firmware Versions


## 10.5.0-30

The Old3DS+New3DS 10.5.0-30 system update was released on January 25, 2016. This Old3DS update was released for the following regions: USA, EUR, JPN, CHN, KOR, and TWN. This New3DS update was released for the following regions: USA, EUR, JPN, CHN, and KOR.

Security flaws fixed: <fill this in manually later, see the updatedetails page from the ninupdates-report page(s) once available for now>.

# Change-log
Official USA change-log:
* Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience

# System Titles
Only the following titles were updated: CVer, NVer, "Non-Nintendo TLS Root-CA Certificates CFA", 0004001B00010802, and friends sysmodule.

## friends sysmodule
A few u32s in .text were updated which are version-related. Minus SDK version-values used with ErrDisp, this just changed the fpdver value sent for HTTPS request(s) from 3 to 4(this is also used with the user-agent).

## 0004001B00010802
The only change here(even including the NCCH header) was that the contents of RomFS:/dummy.txt was changed from 1-byte '1' to '2'.

## Certs CFA
This just updated the RomFS:/CACERT_PUBLIC_CA_6.der file. This replaced the "VeriSign" cert with "CyberTrust ..."

# See Also
System update report(s):
* http://yls8.mtheall.com/ninupdates/reports.php?date=01-25-16_07-00-49&sys=ctr
* http://yls8.mtheall.com/ninupdates/reports.php?date=01-25-16_07-00-58&sys=ktr

# Online multiplayer sysupdate message
Following the server maintenance on February 1, 2016, the nasc URL now returns an error indicating a sysupdate is required when a pre-v10.5 3DS tries to send a request with that URL. The server now checks that the fpdver value sent in the request is the newer one described in the above friends-module section.

Hence, this blocks "everything" requiring friends-login including online-multiplayer where the 3DS has friends-module <v10.5 installed. This somehow doesn't affect the YouTube application even though it does a friends-login.


## 10.6.0-31

The Old3DS+New3DS 10.6.0-31 system update was released on February 22, 2016. This Old3DS update was released for the following regions: USA, EUR, JPN, CHN, KOR, and TWN. This New3DS update was released for the following regions: USA, EUR, JPN, CHN, and KOR.

Security flaws fixed: yes, see below.

Titles which uses friend-services(online multiplayer included) are not affected by this, since the friend-sysmodule wasn't updated. As long as the installed friend-module is for 10.5.0-30 no sysupdate-required message will be displayed with using friend-service functionality.

# Change-log
Official USA change-log:
* Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience

Official China change-log:
* 改善了运行性能和安全保护
** 为了能让用户更舒适地使用我公司的产品，改善了系统的运行性能和安全保护。

Official Japan change-log:
* システムの安定性や利便性の向上
** より快適にお楽しみいただけるよう、システムの安定性や利便性を向上させました。 

# System Titles
<fill this in (manually) later>

## Home Menu
Only one function was updated, the function which loads theme body-data with theme-shuffling enabled. This now does: if(loadedsize > input_max_size)fail. Hence, the latest exploit used by menuhax at the time of this sysupdate release is now fixed.

RomFS was not changed at all.

## Internet Browser
Old and New 3DS Internet Browser were updated. Both browserhax_fright_tx3g(New3DS) and spider28hax(Old3DS) were fixed.

As of "Wed, 24 Feb 16 20:00:01 -0500", updating to this browser version is now required since the server browser-version-check pages for Old3DS were updated. This does not affect New3DS currently.

## Socket sysmodule
Minus changes from an older CTRSDK version(CTRSDK version seems to be the latest now), only one actual SOC-specific function(L_11154c) was updated. The previous version did: <write u8 0x0 to ptr and increase ptr by 1>. The current version removed this so that L_11f9f0() is called with ptr, without writing data to ptr+0/changing ptr.

## IR sysmodule
Exactly two functions were changed. Originally the two functions for reading I2C-IR registers TXLVL and RXLVL just used i2c_ReadRegister8 then returned the output u8. Now each function reads the register, then returns the output value if it's <=0x40. Otherwise, the register is read again. If the output value is <=0x40, the output value is returned, otherwise 0x0 is returned.

With the original IR hardware the value returned by these registers are always 0x0..0x40 according to the datasheet.

This fixed the vuln described here.

## JPN-only titles
Multiple titles for JPN-only were updated. For System Settings and "Nintendo 3DS Camera", only the manual content was updated(the main contentid in the TMD wasn't changed at all). Other titles were updated for JPN-only too, presumably with the same manual-only change.

## CHN-only titles
The amiibo Settings system-applet was added for old 3DS, yet is identical to the Taiwan version.

# See Also
System update report(s):
* https://yls8.mtheall.com/ninupdates/reports.php?date=02-22-16_07-00-49&sys=ctr
* https://yls8.mtheall.com/ninupdates/reports.php?date=02-22-16_07-00-58&sys=ktr


## 10.7.0-32

The Old3DS+New3DS 10.7.0-32 system update was released on March 14, 2016. This Old3DS update was released for the following regions: USA, EUR, JPN, CHN, KOR, and TWN. This New3DS update was released for the following regions: USA, EUR, JPN, CHN, and KOR.

Security flaws fixed: only Internet Browser, see below.

# Change-log
Official USA change-log:
* Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience

# System Titles
<fill this in (manually) later>

## Friends-sysmodule
Exactly the same changes as before, fpdver was changed from 4 to 5.

This new fpdver is now checked server-side as of April 2, 2016(when this was actually updated is unknown).

## Old3DS NFC-sysmodule
Only the Old3DS NFC-sysmodule was updated, not New3DS. The size of .text decreased by 0x8-bytes.

Only one function was updated. Instead of doing "u64_someval0 += u64_someval1 + u64_someval1 + u64_someval1", this now uses a loop to do that addition 5 times.

## mint
No string-related changes, minus the usual version one.

## eShop application
The only string-related changes in the main codebin appear to  be related to the updated message files mentioned below.

The following files in RomFS were updated(USA title diff):
 /cad/Common.arc.lz
 /cad/CommonWin.arc.lz
 /cad/Entrance.arc.lz
 /cad/Register.arc.lz
 /cad/TitleInfo.arc.lz
 /message/america/US_English/RI.mstl.lz
 /message/america/US_English/tiger.msbt.lz
 /message/america/US_French/RI.mstl.lz
 /message/america/US_French/tiger.msbt.lz
 /message/america/US_Portuguese/RI.mstl.lz
 /message/america/US_Portuguese/tiger.msbt.lz
 /message/america/US_Spanish/RI.mstl.lz
 /message/america/US_Spanish/tiger.msbt.lz

 git diff v20482/tiger.msbt.lz.decom.wstrs v21506/US_English_tiger.msbt.lz.decom_wstrs
 diff --git a/v20482/tiger.msbt.lz.decom.wstrs b/v21506/US_English_tiger.msbt.lz.decom_wstrs
 index 55358d0..3c3938f 100644
 --- a/v20482/tiger.msbt.lz.decom.wstrs
 +++ b/v21506/US_English_tiger.msbt.lz.decom_wstrs
 @@ -357,10 +357,10 @@ Please read before purchasing
  this software license.
  Next
  Back
 -Please check the ESRB rating
 -information on the upper screen.
 +Please check the rating information
 +on the upper screen.
  Title Information
 -ESRB Rating
 +Rating Information
  Change of Address
  Your address information is out of date.
  You must enter your current address in
 @@ -421,6 +421,12 @@ Please enter the coupon code
  correctly. Do not use any special
  characters or symbols.
  K(incl. tax)
 +A Just for You offer is available.
 +Would you like to redeem it?
 +Redeem offer
 +Purchase without redeeming offer
 +K(incl. tax) 
 +K(incl. tax) 
  Downloadable-Content Information
  In order to view information about
  downloadable content, Nintendo
 @@ -461,7 +467,7 @@ Genre
  Languages
  Important Information
  Compatible Features/Accessories
 -ESRB Rating
 +Rating Information
  Related Keywords
  Repair
  Repair Software

## Internet Browser
The Old3DS/New3DS Internet Browser was updated for fixing the browser-version-check bypass, see here for details.

# See Also
System update report(s):
* https://yls8.mtheall.com/ninupdates/reports.php?date=03-14-16_08-00-49&sys=ctr
* https://yls8.mtheall.com/ninupdates/reports.php?date=03-14-16_08-00-58&sys=ktr


## 11.0.0-33

The Old3DS+New3DS 11.0.0-33 system update was released on May 9, 2016. This Old3DS update was released for the following regions: USA, EUR, JPN, CHN, KOR, and TWN. This New3DS update was released for the following regions: USA, EUR, JPN, CHN, and KOR.

Security flaws fixed: <fill this in manually later, see the updatedetails page from the ninupdates-report page(s) once available for now>.

# Change-log
Official USA change-log:
* Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience

# System Titles
<fill this in (manually) later>

## NATIVE_FIRM
The ARM9 FIRM section is larger.

The only updated FIRM sysmodules are loader and pm.

svcBackdoor has been removed (on ARM11).

### loader
Exactly one function was updated: L_140022b8 (same addr as previous version).

The codebin physical-memory randomization code introduced with 10.4.0-29 was updated so that it's now used for OoT3D and Cubic Ninja (checked in the same aforementioned order), for the USA+EUR+JPN titles. This means oot3dhax and ninjhax need to be updated to handle this. Using the pre-sysupdate exploit versions will result in the title randomly crashing. However, if you retry enough times, it should run fine.

### pm
Two functions were updated for calling a new function for exheader handling.

This new function at L_101cfc immediately returns when the input programID isn't a CTR title / Cubic Ninja (USA/EUR/JPN uniqueID). This function removes all services in the exheader service-access-control which match services from a blacklist stored in pm-module. This blacklist contains two services: "http:C" and "soc:U".

This breaks QR-code ninjhax with the version available at the time of sysupdate release, since the QR-code build downloads the payload via HTTPC.

### ARM11-kernel
57 functions were updated, 47 of these are the actual functions used for handling SVCs (see below). The lone function updated with v10.4 was updated with this version again: Checks were added to make sure all the previously allocated memchunks are actually located within the requested memory region. This was implemented with the following checks which are done for each memchunk separately - right before clearing and mapping each one to the requested vaddr.
 if((region_base > memchunk_addr) || ((region_base + region_size) < (memchunk_addr + memchunk_size<<12))) { kernel_panic(); }
The actual ToCToU race has not been fixed (see memchunkhax2.1).

3 new functions used for validation with memory management were added (kernelpanic() on failure). This is a new security feature for the kernel heaps. By adding a MAC to the kernel heap memchunkhdr they can detect when it is modified by an outside DMA device (gspwn).

The MAC itself is custom based on xor-rot-sub-mul, and is calculated as follows (pseudo-code):

 u32* crypto_state = (u32*) r4; // Safe kernel memory. This is actually the RegionDescriptor.
 u32* data_ptr = (u32*) lr; // Unsafe FCRAM pointer.
 
 r0 = crypto_state[16/4] // Load "key".
 r1 = crypto_state[20/4]
 r2 = crypto_state[28/4]
 r3 = crypto_state[24/4]
 
 for(size_t i=0; i<2; i++) {
     for(size_t j=0; j<5; j++) {
         r0 -= (r1 >>> 3) - data_ptr[j]
         r1 -= (r3 >>> ((r2 & 0xf) + 3)) ^ (r2 >>> ((r0 & 0xf) + 13))
         r3 -= (r2 >>> r0) * r1
         r2 -= (r0 >>> r1) * r3
     }
 }
     
 // Verify MAC.
 if(data_ptr[5] != (r0 ^ r1)) {
     kernel_panic()
 }

The function which initializes a memalloc heap had a major update (used for FCRAM memregions and the SlabHeap container). It generates a random MAC key based on svcGetSystemTick, like this:

 crypto_state[16/4] = 0 //This is actually the RegionDescriptor.
 crypto_state[20/4] = 0
 crypto_state[24/4] = 0
 crypto_state[28/4] = 0
 
 u32* key = &crypto_state[16/4];
 
 for(size_t i=0; i<0x40; i++) {
     for(size_t j=0; j<4; j++) { 
         r0 = key[j] - GetSystemTick()
         key[j] = r0 ^ ((r0 >>> 7) - (key[(i+j) % 4] >>> 17))
     }
 }

However, it's unknown how much the svcGetSystemTick() output really varies if anything(?) for each hard-boot during initialization of the heaps.

6 memory management functions were updated to use the above new functions, these func-calls replaced the validation code previously used in these functions in some cases. These were also updated for the above heap security implementation. One function had a validation func-call added where previously there wasn't any validation done in the beginning of the function for previous versions.

Another function(L_fff13b68 previously at L_fff13b68) was updated for offsets it uses, nothing else.

The function handling the arm11kernel exheader descriptors was updated, if anything changed besides the kernel-version value it seems minor.

The first 47 updated functions are used for the actual SVC handling. It seems each change just added code at the start of the function for initializing the output data. This includes SVCs which were already stubbed. All of the updated SVCs for this, in the same order as the arm11kernel code binary:

| SVC | Additional changes if any |
|---|---|
| svcCreatePort | None |
| svcOpenThread | None |
| svcCreateEvent | None |
| svcCreateMutex | None |
| svcCreateTimer | None |
| svcGetThreadId | None |
| svcRandomStub (SVC 0x74) | None |
| svcOpenProcess | None |
| svcQueryMemory | None |
| svcCreateThread | None |
| svcGetProcessId | None |
| svcAcceptSession | None |
| svcConnectToPort | None |
| svcControlMemory | None |
| svcCreateCodeSet (SVC 0x73) | None |
| svcCreateProcess (SVC 0x75) | None |
| svcCreateSession | None |
| svcGetHandleInfo | The code which clears the variables that get written into the output 8-byte buffer, was moved to before the code which checks the input type value (previously this was only executed for type 0x32107). |
| svcGetSystemInfo | None |
| svcGetThreadInfo | None |
| svcGetThreadList | None |
| svcSignalAndWait | None |
| svcGetProcessInfo | None |
| svcGetProcessList | None |
| svcCreateSemaphore | None |
| svcDuplicateHandle | None |
| svcReplyAndReceive | None |
| svcGetResourceLimit | None |
| svcReleaseSemaphore | None |
| svcReplyAndReceive1 | None |
| svcReplyAndReceive2 | None |
| svcReplyAndReceive3 | None |
| svcReplyAndReceive4 | None |
| svcCreateMemoryBlock | None |
| svcGetThreadPriority | None |
| svcDebugActiveProcess | None |
| svcQueryProcessMemory | None |
| svcCreateResourceLimit | None |
| svcCreateSessionToPort | None |
| svcCreateAddressArbiter | None |
| svcGetProcessIdOfThread | None |
| svcWaitSynchronizationN | None |
| svcGetThreadIdealProcessor | None |
| svcQueryDebugProcessMemory | None |
| svcGetProcessIdealProcessor | None |
| svcControlPerformanceCounter | None |
| svcStartInterProcessDma | None |

### Process9
Various data was moved around in the .data section (.data is  0x99C-bytes smaller than before).

The only actual change in .text was that only one function was updated. This function is only called by AMPXI:InstallTitlesFinish and AMPXI:InstallTitlesFinishFIRM. Right after the mediatype validation at the very beginning of the function, a code block was added for the functionality described below which is only executed on retail.

This AMPXI function will now check the high 6-bits of the title-version(major-version) of the title to finish-install against a hard-coded list of (titleID, minimumVersionRequired) pairs. This list is identical for Old3DS/New3DS Process9. This applies to  MSET, Home Menu, spider, ErrDisp, SKATER, NATIVE_FIRM, and every retail system module. When the title-version is invalid, this returns the invalid title-version error(0xD8E08027).

This prevents downgrading on the ARM11 side via AM-service access.

### New3DS
The arm9loader wasn't changed at all.

Nothing New3DS-only changed in Process9.

## friends-sysmodule
Only the value used for fpdver changed in the codebin, from 5 to 6. This is not required server-side yet, last checked on May 11, 2016.

## IR-sysmodule
Exactly two functions were updated with the same changes: L_1053b0 and L_10547c.

When the input value is zero, this now requires bitmask 0x2 to be clear in a certain state field before passing a ptr to a function, instead of 0x0.

## 0004001B00010802
The 1-byte content of "romfs:/dummy.txt" was changed from '2' to '3'.

# See Also
System update report(s):
* https://yls8.mtheall.com/ninupdates/reports.php?date=05-09-16_08-00-49&sys=ctr
* https://yls8.mtheall.com/ninupdates/reports.php?date=05-09-16_08-00-58&sys=ktr

Category:Firmware Versions


## 11.1.0-34

The Old3DS+New3DS 11.1.0-34 system update was released on September 13, 2016. This Old3DS update was released for the following regions: USA, EUR, JPN, CHN, KOR, and TWN. This New3DS update was released for the following regions: USA, EUR, JPN, CHN, KOR, and TWN.

Security flaws fixed: yes.

# Change-log
Official USA change-log:
* Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience

# System Titles
The updated titles were Home Menu, Internet Browser, NGWord bad word list CFA, Nintendo Zone hotspot list CFA, NVer, CVer, DSP, friends, NS and NATIVE_FIRM.  In JPN and KOR, the error string list CFA was additionally updated.

## NATIVE_FIRM

### ARM9
No changes to Old3DS/New3DS code at all(plaintext FIRM ARM9 binary / arm9loader).

Only differences are in the minversion list, which updated the minimum versions for Home Menu, Internet Browser, DSP, friends, NS, and NATIVE_FIRM to latest.

### ARM11-kernel
Exactly 3 functions were updated, these are for Memory_Management. Validation code for memchunk-headers was changed. In the New3DS kernel:
* L_fff1aab0, prev ver @ L_fff1aab0.
* L_fff1c730, prev ver @ L_fff1c6f0.
* L_fff26410, prev ver @ L_fff26394.

All three functions now prevent negative chunk sizes to be used, which could have been used with hypotetical kernel-memory-read vulnerabilities to exploit the memory-management code.

The first function ("validateChunk") now makes sure that:
 chunk + currentChunkSize >= currentChunk

when checking that the current chunk doesn't overlap with either the previous or next one.

The second function ("Kern::ControlMemory"), aside from other small changes, now makes additional checks on the previously allocated memory chunk; the code for that is now:
 if(chunkSizeInPages >= regionSize >> 12 || chunk < regionBase || chunk + chunkSize < chunk || chunk + chunkSize > regionBase + regionSize) panic;

The third function ("insertChunk") now makes the following checks:
 if(chunkSizeInPages >= regionSize >> 12 || regionBase + regionSize < chunk + chunkSize) panic;
 // ...
 if(leftChunk && leftChunk + leftChunkSize <= leftChunk) panic; // this check was already done on 'right'

### FIRM-modules
Only the following FIRM-modules were updated: fs and loader.

#### loader
It appears only one function changed in loader: L_140022b8 previously @ L_140022b8. Codebin physical memory randomization was enabled for all of the following titles:
* USA/EUR "VVVVVV"
* USA/EUR/JPN "Freakyforms Deluxe: Your Creations, Alive!"
* USA/EUR/JPN "Pokémon Super Mystery Dungeon"
* "Pokémon Omega Ruby" + "Pokémon Alpha Sapphire"
* USA/EUR/JPN "Citizens of Earth"
* "Pokémon Picross"

#### fs
0x18-bytes were added to an u32 array in .rodata containing a list of title uniqueIDs, with the additional data at address 0x00134094. This array was already in FS-module. A new UTF-16 string "/updated.dat" was added @ .rodata 0x0013411c.

The titles in this list are:
* "Pokémon X"
* "Pokémon Y"
* "Pokémon Omega Ruby"
* "Pokémon Alpha Sapphire"
* "Pokémon Sun"
* "Pokémon Moon"

A new FSUSER command was added. If the command returns an error, the caller assumes false.

All code changes:
* LT_10d8b0: New func, the actual handler for the new command.
* LT_111480: Updated, prev ver @ LT_111330. After writing 0x27 to struct+4, this now writes 0x6 to struct+16.
* L_129434: New func, calls LT_10d8b0. This function is called by the cmdhandler.
* L_12b4fc: Updated, prev ver @ L_12b330. FSUSER cmdhandler, now calls L_129434 for the new command.

### NS
The code for APT:IsTitleAllowed was updated.

It now adds a version check for SmileBASIC, and enforces minimum major-versions 7 for JAP and 2 for USA.
This means that smilehax is impossible on latest firmware.

Same function also now checks for the "Animal Crossing: New Leaf" title in EUR+JAP+USA, and checks if major-version is higher than 3.
If version is <=3, it calls the new fs command with the title-id of the Animal Crossing game.
If the new fs command returns true, it returns that the game is not allowed to be launched, otherwise it will launch it despite being too old.

This functionality appears to be for preventing the user from switching from an newer version of the application to an older version, where the newer version isn't released yet at the time the sysupdate was released. The newer version would (presumably) write to savedata "/updated.dat", which would trigger launch-not-allowed if the user tries to run an older version of the application.

The only other changes are for some initialization-related(?) code, which seem to be minor.

### DSP-sysmodule
The only actual code change was that the handler function called by the DSP:RegisterInterruptEvents function was updated. Validation code was added for the input at the beginning of the function.

### friends-sysmodule
Like past updates, the only codebin change was for updating the fpdver(6->7).

## Home Menu
The icon vulns were fixed, hence latest menuhax as of sysupdate release was fixed for this system-version. The only code changes were for updating 2 functions, for fixing these 2 vulns(RomFS wasn't changed).

## Internet Browser
See here for details. The browser-version-check pages for the old browser versions were updated just minutes after the sysupdate was released, unlike like past updates where it took weeks.

# See Also
System update report(s):
* https://yls8.mtheall.com/ninupdates/reports.php?date=09-13-16_12-05-19&sys=ctr
* https://yls8.mtheall.com/ninupdates/reports.php?date=09-13-16_12-05-28&sys=ktr

Category:Firmware Versions


## 11.2.0-35

The Old3DS+New3DS 11.2.0-35 system update was released on October 24, 2016. This Old3DS update was released for the following regions: USA, EUR, JPN, CHN, KOR, and TWN. This New3DS update was released for the following regions: USA, EUR, JPN, CHN, KOR, and TWN.

Security flaws fixed: yes.

# Change-log
Official USA change-log:
* Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience

# System Titles
## NATIVE_FIRM
### Process9
Actual code changed in Process9 .text. 2 functions were updated, and 1 new function was added which is called by the first function(see below).

The same function that was updated on 11.0.0-33 (to check minimum versions when installing titles) was updated again: the versions of the titles to install are now checked twice. This is an attempt to fix a race condition.

### New3DS arm9loader
The arm9loader wasn't changed.

### ARM11-kernel
3 functions were updated.

The first one is the actual handler function for svcWaitSynchronizationN.

After incrementing the counter with ldrex/strex, the last two functions now load the counter with plain ldr and executes kernelpanic() when it's zero.

### Modules
The only updated FIRM module was loader.

#### loader
Only one function was updated, the same function involved with codebin-physmem-randomization as the previous updates.

All added titles:
* JPN/USA/EUR/CHN/TWN Paper Mario: Sticker Star
* JPN/USA/EUR Steel Diver: Sub Wars

When handling an APPLICATION memregion process and the uniqueID doesn't match any of the hard-coded ones, this then loads the exheader kernel release version. If loaded successfully, the codebin-physmem-randomization is automatically enabled if the version is >=0x234(FIRM 2.52 for 11.2.0-35). Hence, all applications built for >=11.2.0-35 and have the kernel release version field will have codebin-physmem-randomization automatically enabled.

## friends-sysmodule
Like past updates the only change was updating fdpver(changed from 7 to 8).

## mint
Only updated for EUR. ExeFS .code and "romfs:/message/EU_Spanish/mint.msbt.lz" were updated.

## eShop
The eShop system-application was only updated for EUR. ExeFS .code was updated, no change for RomFS.

# See Also
System update report(s):
* https://yls8.mtheall.com/ninupdates/reports.php?date=10-24-16_08-00-49&sys=ctr
* https://yls8.mtheall.com/ninupdates/reports.php?date=10-24-16_08-01-02&sys=ktr

Category:Firmware Versions


## 11.3.0-36

The Old3DS+New3DS 11.3.0-36 system update was released on February 6, 2017. This Old3DS update was released for the following regions: USA, EUR, JPN, CHN, KOR, and TWN. This New3DS update was released for the following regions: USA, EUR, JPN, CHN, KOR, and TWN.

Security flaws fixed: yes.

# Change-log
Official USA change-log:
* Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience

# System Titles
## NATIVE_FIRM
### Process9
Actual code changed in Process9 .text. Exactly 2 functions were updated, and 1 new function was added which is called by the first function(see below).

Process9 now sets a global flag via the new function when starting certain titles. The flag is set when programID-high matches 0x00040000 or 0x00040010, unless the uniqueID is 0xF802A for programID-high 0x00040000. The flag is set for programID-high 0x00040030(applets) when the uniqueID doesn't match any of the 6 Home Menu regions. The flag is not set if the programID-high isn't one of these 3. This is implemented in the PXIPM cmdhandler function in the code for PXIPM:RegisterProgram, in the code prior to actually calling the PXIPM:RegisterProgram function.

The flag-write function just writes hard-coded value 0x1 to the u8 flag.

The firmlaunch function panics when attempting to launch SAFE_FIRM(New3DS programID-low bitmask is masked out) if that flag has been set, to prevent safefirmhax.

The anti-downgrade title-listing in Process9 was also updated.

### New3DS arm9loader
New3DS arm9loader wasn't updated.

### ARM11 kernel
fasthax was fixed.

Exactly 4 functions were added(includes the func for SVC 0x59 and the actual func for it). Exactly 14 functions were updated, 13 if not including the kernel-flags-parser func which verifies the exheader kernel-version etc(which only had compiler(?)-related changes minus version constant).

Code addrs listed below are from the Old3DS kernel.

* A new SVC was implemented: 0x59. See here for the kernel implementation. This is used by the updated GSP-module.
* svcGetProcessInfo type19 was implemented, this is used by the updated GSP-module.
* Additional bound checks were added to timer-handling code (setting and/or incrementing a timer's value, etc.) and to the KTimerAndWDTManager second virtual function, so that a timer's value can never be set to either a negative value or the past (which is what fasthax needed to do).
* The two functions that either add a KTimeableInterruptEvent instance to the global queue of pending KTimeableInterruptEvent (see KTimerAndWDTManager), or remove one from it, now return a boolean indicating whether the interrupt event already is/was in the queue (if that is true, the function that adds the interrupt event will now update the timer registers in that case as well). This is especially used for the below fixes.
* When adding a timer to that queue, its reference count is incremented (if it wasn't already in the queue). It is only decremented when needed, after actually signaling the timer by the interrupt-handling code.
* L_fff20d28(Prev ver @ L_fff20b40): Added a call to L_fff1bb74() before calling L_fff1d514(), in two locations.
* L_fff2131c(Prev ver @ L_fff21124): Same changes as L_fff20d28.
* L_fff26348(Prev ver @ L_fff2631c): Same changes as L_fff20d28 except with four locations.
* L_fff28058(Prev ver @ L_fff27e28): Same changes as L_fff20d28 except with just one location.
* A virtual method was added to the definition of abstract class KTimeableInterruptEvent. Prior to (re)adding KTimer instances as interrupt events (and some other objects) to the queue, objects of the queue with this method returning false are removed from it. Its implementations are the following:
** For KTimer instances, returns static_cast<KAutoObject *>(this)->referenceCount != 1 (L_fff2c37c)
** For instances of KThread and the dummy subclass of KTimerAndWDTManager+0x10: returns true (L_fff26790).

## Modules
No FIRM ARM11 sysmodule was changed.

### NS
Only two constants were actually changed: the minimal value required for the kernel's minor version number (now 0x35, ie. 11.3 NFIRM, it used to be 0x23, ie. 5.0 NFIRM), and the version number used for FS:InitializeWithSdkVersion. 

### GSP
GSP-module was updated for Old3DS+New3DS.

Exactly 4 functions were updated (11.3 N3DS addresses):

* L_102048, prev ver @ L_102048: Now writes 0 to LCD register 0x10202014 and ORs 0x1020200C with 0x10001.
* L_104CD0, prev ver @ L_104CD8: Code was added @ 0x104E6C(prev 0x104E78) for calling L_0x106C8C() when a certain field is non-zero.
* L_10B4F4, prev ver @ L_10B4A8: This is called by GSPGPU:AcquireRight. Code executed before successfully returning was moved into L_106058, this now calls that function before returning instead.
* L_10B7DC, prev ver @ L_L_10B800: This is GSPGPU:TryAcquireRight. Exact same changes as L_10B4F4.

Exactly 1 new function was added, L_106058:
* This function is just the code mentioned above that was moved into here, with some new code:
** val=0;
** svcGetProcessInfo with type19 is used with the handle from inr2.
** if(above_svc_succeeded){if((procinfo_outu32 & 0xF00) != 0x100)val=1;}//check for memregionid!=APPLICATION
** val is passed to the new SVC 0x59 as s8 r0.
** Lastly it will execute throw_fatalerr() on error.

### Friends
Exact same change as usual: only the byte for fpdver in exefs codebin was updated(changed from 8 to 9).

## Home Menu
Exactly 1 function was updated, this fixed bossbannerhax(the last exploit used by menuhax). Code was added to verify that the common and {region/language}-specific exbanner sections don't have a decompressed size >{max_size}, when that happens it jumps over the func-call for doing the actual decompression.

## eShop system-application
In RomFS, the message/ localization files and "/cad/Download.arc.lz" were updated.
Besides strings related to new localization messages, it appears the only new string in the exefs codebin is "integrated_account". Going by nearby strings this may be used with network requests.

  diff --git a/v21506/US_English_tiger.msbt.lz.decom_wstrs b/v23552/US_English_tiger.msbt.lz.decom_wstrs
  index 3c3938f..2890b25 100644
  --- a/v21506/US_English_tiger.msbt.lz.decom_wstrs
  +++ b/v23552/US_English_tiger.msbt.lz.decom_wstrs
  @@ -766,6 +766,11 @@ Continue
   Press 
    to return to
   the HOME Menu.
  +A receipt will be sent to the e-mail
  +address registered to your Nintendo
  +Account. If a child account is being
  +used, the receipt will be sent to the
  +parent or guardian's e-mail address.
   Do you want to continue shopping?
   Please read the information
   on the upper screen.
  @@ -783,6 +788,9 @@ more information.
   You can view the code at any time
   by checking the receipt within Account
   Activity in the Settings / Other menu.
  +The code will also be sent to the
  +e-mail address registered to your
  +Nintendo Account.
   Transaction complete.
   Generated Code(s)
   A software update is available.

## mint eShop applet
Seems to be about the same changes as eShop-app.

In the ExeFS codebin, besides message-related strings, multiple "integrated_account" strings were added + the following two strings: "privilege_infos" and "privilege_info".

The RomFS message/ files were updated.

  diff --git a/v16384/US_English_mint.msbt.lz.decom_wstrs b/v18432/US_English_mint.msbt.lz.decom_wstrs
  index 78a6c56..e32142a 100644
  --- a/v16384/US_English_mint.msbt.lz.decom_wstrs
  +++ b/v18432/US_English_mint.msbt.lz.decom_wstrs
  @@ -163,6 +163,15 @@ For details, refer to the receipt for this
   transaction via Account Activity in
   Nintendo eShop.
   Your download will commence shortly.
  +A code has been issued to you.
  +The code and information about its use
  +will be sent to the e-mail address
  +registered to your Nintendo Account.
  +If a child account is being used, the
  +receipt will be sent to the parent or
  +guardian's e-mail address.
  +Your download will be completed
  +shortly.
   Get All
   Downloading Software
   Software Download Complete
  @@ -212,6 +221,10 @@ For purchase details, please check
   Account Activity on Nintendo eShop.
   You can view your receipt at any time within
   Account Activity in the Settings / Other menu.
  +Your receipt will be sent to the email address
  +registered to your Nintendo Account. If a child
  +account is being used, the receipt will be sent
  +to the parent or guardian's email address.
   Added: 
   Balance: 
   Credit-Card Funding

# New issue
This update, even on systems not running modded-FIRM apparently, caused a slowdown in certain cases in some game(s). For example, with Sheikah Stones in "The Legend of Zelda: Ocarina of Time 3D", there's noticeable audio issues.

This was caused by the NATIVE_FIRM ARM11-kernel changes: when running v11.2 NATIVE_FIRM with v11.3-nandimage(with the required patches to get NATIVE_FIRM to run with v11.3-nandimage), this new issue doesn't occur.

# See Also
System update report(s):
* https://yls8.mtheall.com/ninupdates/reports.php?date=02-06-17_07-00-38&sys=ctr
* https://yls8.mtheall.com/ninupdates/reports.php?date=02-06-17_07-00-47&sys=ktr

Category:Firmware Versions


## 11.4.0-37

The Old3DS+New3DS 11.4.0-37 system update was released on April 10, 2017. This Old3DS update was released for the following regions: USA, EUR, JPN, CHN, KOR, and TWN. This New3DS update was released for the following regions: USA, EUR, JPN, CHN, KOR, and TWN.

Security flaws fixed: yes.

# Change-log
Official USA change-log:
* Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience

# System Titles
## NATIVE_FIRM
### Process9
Exactly two functions were changed.

The global boolean preventing SAFE_FIRM from being launched is now set in Process9's main() if CFG9_BOOTENV has bit0 set, that is to say, if it has been launched from a firmlaunch (this register is set to 1 just before a firmlaunch). The following code has also been added in the firmlaunch function itself, immediately after the code-block where the boolean is checked: if(!(CFG9_BOOTENV & 1) /* not a firmlaunch */ || (CFG9_BOOTENV & 6) /* firmlaunched from LGY_FIRM (if even possible at all) */) goto panic.

This is to properly fix safehax.

### New3DS kernel9loader
New3DS kernel9loader wasn't updated.

### ARM11 kernel
There's exactly three code changes:

* CFG11_WIFIUNK is now set to 0x10 in Kernel11's crt0
* A new SVC, svc 0x5A has been introduced, to enable or disable wifi
* The code handling svcArbitrateAddress with type = SIGNAL, has been changed. It now counts the actual number of threads arbitrating on that address, and if it is non-zero, it executes the following hack: if(coreId == 0 && currentThread->dynamicPriority >= 50) waitCycles(0x64E). This supposedly works around the lag issue in some games, which has been introduced on 11.3.0-36

## Modules
No FIRM ARM11 sysmodule was changed.

## NWM-sysmodule
The CONFIG11_Registers are no longer directly mapped under userland for NWM-sysmodule.
This prevents anything under NWM-module from modifying the GPUPROT register. This was used by both *hax payload(prior to v11.4 release) and udsploit.

The codebin was updated.

The crt0-poke in PDN that NWM previously did:
  0x1EC4010C |= 0x10

.. has been removed from NWM. This one has been moved into kernel bootup.

All accesses to 0x1EC40180 have been replaced by a new syscall, 0x5A.

This now includes code from old CTRSDK update(s). A new func was added for calling a func, previously that func was directly called via vtable funcptr. The only other changes was new heap code(and the code for using it basically), for fixing the NWMUDS sharedmem vuln. This includes code which actually validates heap memchunkhdrs, with svcBreak being executed on failure.

A new string was added at 0x13E200: "used"(with 3 0xFF bytes afterwards), this is used by the new heap code. The wifi-fw was moved from .data to .rodata.

## HTTP-sysmodule
There were exactly 3 changes in the HTTP-sysmodule codebin.

Two functions, the memalloc and memfree functions used with HTTP sharedmem, were updated to use the new function. The new function is for heap memchunkhdr validation. This additional code is the same new heap code as NWM-sysmodule. This fixed the vuln used by ctr-httpwn at the time of sysupdate release.

## Friends-sysmodule
Like past updates the only change in this codebin was the fpdver(0x9->0xA).

## NS-sysmodule
The only changes for NS was version values in the codebin, nothing else.

## Internet Browser
The web-browser was updated, only for New3DS. See here for details.

## Nintendo_3DS_Sound
soundhax was fixed, it appears other vulns were fixed too.

Exactly 8 functions were changed in the codebin.

  L_1d3ba8
  updated, prev ver @ L_1d3ba8.
  Added only the following code:
  if(len<2)return;
  if(len>=0xfe)len=0xfe;
  *lenstorage = len;
  
  L_1d3d10
  updated, prev ver @ L_1d3cfc.
  When L_1ea0b8 returns non-zero, this now clears the 4-bytes at inr1.
  
  L_1f32c4
  updated, prev ver @ L_1f329c.
  This now writes u32 val0 to inr0+0x34 immediately after the nop instruction.
  
  L_275754
  updated, prev ver @ L_27572c.
  This now executes the following each time L_1ea0b8 returns non-zero: sp20 = 0;
  
  L_275ed4
  updated, prev ver @ L_275e94.
  Added the following code after the branch for "if(*(inr1+8)==0)":
  if(len>0xfe){len=0xfe;<jump over the code which checks len0>}
  Identical changes were added at 0x276054, except with len val 0x82.
  Likewise at 0x276138 except with len val 0x76.
  
  L_280000
  updated, prev ver @ L_27ff90.
  This was added at 0x280444: if(len>0xfe)len=0xfe;
  Minor(?) other changes.
  
  L_280c74
  updated, prev ver @ L_280b60.
  This now writes u32 val0 to inr0+0x34 immediately after the nop instruction.
  
  L_281ab0
  updated, prev ver @ L_281998.
  Added the following: if(len>=0xfe)len=0xfe;
  This was added at 0x281b94:
  if(somelen>=0xfe)
  {
  	len=0xfe;
  }
  else
  {
  	len=somelen;
  }
  *r4 = val;
  Then len is used for a string data-copy(ASCII/UTF16), unless it's UTF16 and len is <=0.

## SNOTE_AP
This was updated with vuln fixes similar to the sound-app.

  LT_1004d6
  updated, prev ver @ LT_1004d6.
  Added a func call for LT_1017c8 at 0x100508.
  
  LT_1017c8
  new func.
  Only called by LT_1004d6.
  return LT_10250c(0x405, 5, 0x5109d503);
  
  LT_103368
  updated, prev ver @ LT_1032f8.
  The first func call was removed, it's now located in LT_1017c8.
  
  LT_11ea6c
  updated, prev ver @ LT_11ea60.
  Added the following: if(len>0xfe)*lenptr = 0xfe;
  
  LT_11f210
  updated, prev ver @ LT_11f1fc.
  The following was added at 0x11f49c: if(len>0xfe)len=0xfe;
  Before executing "return ~0x63;" this now calls LT_12f542.
  minor other changes.
  
  LT_11f84c
  updated, prev ver @ LT_11f828.
  This now clears inr0+0x34 after calling L_14cabc.
  
  LT_11f9ac
  updated, prev ver @ LT_11f984.
  Added the following: if(len>0xfe)*lenptr=0xfe;
# New 2DS XL Version
On June 15, 2017 a new version of 11.4.0-37E was released pre-installed with the AU/NZ debut of the New 2DS XL model of the 3ds family. There are 13 updated titles over the base NUS version included this new model, apparently to ensure compatibility with the New 2DS XL's unique 3D-less hardware configuration. A list of changed titles can be found here.

## MCU sysmodule
Differences between v8192 and v9216 (New2DSXL):

* The SDK crt0 and functions seem to have been updated
* The MCU firmware has been moved into .rodata
* Other minor changes (?)

The MCU firmware itself was updated, see below.

### MCU firmware
With u16 *g_model = (u16 *)0x000ff908;, the function that were actually changed are:

* 00000189: adds if(*g_model == 2DS) *g_model == N2DSXL; in the function that converts model numbers to their XL versions. However the function hardcodes N3DS even on N2DSXL.
* *(u8 *)0xffe3a |= (model == N3DS || model == N3DSXL) ? 8 : 0; becomes *(u8 *)0xffe3a |= (model == N3DS || model == N3DSXL || model == N2DSXL) ? 8 : 0
* 00002be5 (previously 00002be1):
    u8 *v = (u8 *)0xffe3b;
    if(g_model == N3DS || g_model == N3DSXL)
    {
        v[0] = 0x54;
        v[1] = 0x44;
    }
    +else if(g_model == N2DSXL)
    +{
    +    v[0] = 0x4e;
    +    v[1] = 0x3f;
    +}
    else
    {
        v[0] = 0x4b;
        v[1] = 0x3d;   
    }

Reminder: The MCU is similar to the rl78-g13 model; to build a reconstruct the MCU firmware, copy 0x1000 bytes after "jhl" twice, and 0x1000 bytes thereafter.

# See Also
System update report(s):
* https://yls8.mtheall.com/ninupdates/reports.php?date=04-10-17_08-00-38&sys=ctr
* https://yls8.mtheall.com/ninupdates/reports.php?date=04-10-17_08-00-47&sys=ktr

Category:Firmware Versions


## 11.5.0-38

The Old3DS+New3DS 11.5.0-38 system update was released on July 10, 2017. This Old3DS update was released for the following regions: USA, EUR, JPN, CHN, KOR, and TWN. This New3DS update was released for the following regions: USA, EUR, JPN, CHN, KOR, and TWN.

Security flaws fixed: <fill this in manually later, see the updatedetails page from the ninupdates-report page(s) once available for now>.

# Change-log
Official USA change-log:
* Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience

# System Titles
## Modules
### GSP
Only one function was changed at all, L_1098C8 (N3DS address), previously L_109B20, to add support for the New 2DS XL. Inside the block executed when bit2 of the 32-bit register 0x1EF00000 is set:

 - if(R_FAILED(CFGS_GetInfoBlk8(n3dsBacklightControl, 8, 0x50009))) *n3dsBacklightControl = 0ULL;
 + if(systemModel == 5 || R_FAILED(CFGS_GetInfoBlk8(n3dsBacklightControl, 8, 0x50009))) *n3dsBacklightControl = 0ULL;

### ACT
...

The New2DSXL model-string("JAN") was added to ACT-sysmodule.

## Home_Menu
...

RomFS:
  "/message/<dirname>/menu_msbt_LZ.bin" Updated with strings which are used on New2DSXL.
  "/news/US_news/news002_jan_LZ.bin" New file.
  "/news/US_news/news012_jan_LZ.bin" New file.

# See Also
System update report(s):
* https://yls8.mtheall.com/ninupdates/reports.php?date=07-10-17_08-00-24&sys=ctr
* https://yls8.mtheall.com/ninupdates/reports.php?date=07-10-17_08-00-30&sys=ktr


## 11.6.0-39

The Old3DS+New3DS 11.6.0-39 system update was released on September 18, 2017. This Old3DS update was released for the following regions: USA, EUR, JPN, CHN, KOR, and TWN. This New3DS update was released for the following regions: USA, EUR, JPN, CHN, KOR, and TWN.

Security flaws fixed: <fill this in manually later, see the updatedetails page from the ninupdates-report page(s) once available for now>.

# Change-log
Official USA change-log:
* Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience

Official China change-log:
* 改善了运行性能和安全保护
** 为了能让用户更舒适地使用我公司的产品，改善了系统的运行性能和安全保护。

Official Korea change-log:
* 시스템 안정성 및 편리성 향상
** 보다 쾌적하게 이용하실 수 있도록 시스템 안정성 및 편리성이 향상되었습니다.

# System Titles
<fill this in (manually) later>

## NS
For .(ro)data, all 3 regions of "Flipnote Studio 3D" was added to the APT:IsTitleAllowed list, or at least next to it.

EUR Flipnote v1056 (1.2.0) is blacklisted from launching.

## Friends
fpdver version string bumped to 0xB

## Mint applet (in-app purchases)

## Error string CFA
Only for JPN, USA, EUR, KOR

romfs:\180000.bin

romfs:\{RGN_Language}\180000_msbt_LZ.bin

Added errors 018-0311, 018-0312, 018-0701, 018-0702 about the use of an outdated application on your console (018-0??1) or other players' (018-0??2)

# See Also
System update report(s):
* https://yls8.mtheall.com/ninupdates/reports.php?date=09-18-17_08-00-39&sys=ctr
* https://yls8.mtheall.com/ninupdates/reports.php?date=09-18-17_08-00-44&sys=ktr


## 11.7.0-40

The Old3DS+New3DS 11.7.0-40 system update was released on June 18, 2018. This Old3DS update was released for the following regions: USA, EUR, JPN, CHN, KOR, and TWN. This New3DS update was released for the following regions: USA, EUR, JPN, CHN, KOR, and TWN.

Security flaws fixed:
* Reddit users reported minor issues with "basehaxx" (See: https://www.reddit.com/r/3dshacks/comments/8s4h0y/3ds_update_1170_is_out_smea_says_use_standard/e1726qn/) however the payloads seem to of been updated to work around this issue.

# Change-log
Official USA change-log:
* Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience

# System Titles
<fill this in (manually) later>

## Nintendo Zone network settings
Most third-party-operated hotspots removed from the list, after the Nintendo Zone service was officially discontinued at the end of March 2018; curiously, the already standing out Best Buy and a number of Nintendo hotspots are still listed.

## Home Menu
No changes in European romfs

## System Settings
Network > Spotpass > Send system data: "opting out while online also stops the usage of [already] collected data" (or so is claimed)

Network > Spotpass > Send system data: renamed from "Send usage data"

Initial setup: "and agree to the privacy policy" added to the EULA prompt

## Error display/EULA viewer applet
"accept the Nintendo 3DS Service User Agreement and acknowledge the Privacy Policy" > "accept the Nintendo 3DS Service User Agreement and Privacy Policy"

## EULA text
Doesn't claim anymore the right to collect "your name, your address, birth date, gender".

"If this agreement is terminated, your personal data will be deleted [... limitations about eShop records]"

Other crap hardly any common person cares about in a practical manner.

# See Also
System update report(s):
* https://yls8.mtheall.com/ninupdates/reports.php?date=06-18-18_08-00-36&sys=ctr
* https://yls8.mtheall.com/ninupdates/reports.php?date=06-18-18_08-00-41&sys=ktr


## 11.8.0-41

The Old3DS+New3DS 11.8.0-41 system update was released on July 30, 2018. This Old3DS+New3DS update was released for the following regions: USA, EUR, JPN, CHN, KOR, and TWN.

Security flaws fixed: <fill this in manually later, see the updatedetails page from the ninupdates-report page(s) once available for now>.

# Change-log
Official USA change-log:
* Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience

# System Titles
<fill this in (manually) later>

## NATIVE_FIRM
### Process9
Actual code changed in Process9.

pxi:am9 command 0x6d0184 was added, see AMPXI:ExportTicketWrapped

The anti-downgrade list was updated (versions bumped and new titles were added, such as TWL_FIRM).

### Kernel11
3 functions were updated, besides the descriptor parsing func (which had the version value updated):

* svcControlProcessMemory: At the start, this was added: if (Addr0==NULL || ((Type==MEMOP_MAP || Type==MEMOP_UNMAP) && Addr1==NULL)) return 0xD8E007F6;
* svcConnectToPort: The string comparison func was removed and is now inlined.
* The SlabHeap object allocator func will now panic if the ptr it would have returned is NULL.

### KIPs
No changes.

## AM
New am:net command 0x8290184 was added, see AMNet:ExportTicketWrapped. This is used by nim.

## Friends
fpdver version string bumped to 0xC

## nim
Added 2 new strings in the codebin: "X-Authentication-Key" and "X-Authentication-Data".

Now uses AMNet:ExportTicketWrapped during code related to downloading contents(?) (function at 0x143B9C; its caller at 0x123ABC uses amnet:Begin/ResumeImportContent)

If ExportTicketWrapped succeeded, then the new http headers are passed: "X-Authentication-Key" set to base64(wrapped_aes_key) and "X-Authentication-Data" set to base64(crypted_ticket).

# Server-side changes
When 11.8.0-41 launched, the X-Authentication headers were not required; however, if they were indeed "voluntarily" sent, unsigned tickets would still have resulted in the download being blocked.

On 2018-8-9, at approximately the later half of 13h GMT, ticket-less downloads (of contents as well as TMDs) started being blocked for a small number of titles, mainly 1st and 2nd party (but not their entirety: list as of 2018-8-11)

The selection of affected titles appears to be manually maintained, and it is speculated (but not readily provable) that contractual limitations may influence Nintendo's ability to implement this change without consent of the original developers, hence the still very limited number of affected titles.

At a similiar time on 2018-8-22, this restriction started being enforced for all 3DS commercial applications (titleID 00040000-*).

# See Also
System update report(s):
* https://yls8.mtheall.com/ninupdates/reports.php?date=07-30-18_08-00-36&sys=ctr
* https://yls8.mtheall.com/ninupdates/reports.php?date=07-30-18_08-00-40&sys=ktr

Category:Firmware Versions


## 11.9.0-42

The Old3DS+New3DS 11.9.0-42 system update was released on December 3, 2018. This Old3DS update was released for the following regions: USA, EUR, JPN, CHN, KOR, and TWN. This New3DS update was released for the following regions: USA, EUR, JPN, CHN, KOR, and TWN.

Security flaws fixed: <fill this in manually later, see the updatedetails page from the ninupdates-report page(s) once available for now>.

# Change-log
Official USA change-log:
* Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience

# System Titles
## Hotspots list
Removed 7/11 and "Nico Nico".

## Web browser
TLS 1.2 support

any further changes to be determined

# See Also
System update report(s):
* https://yls8.mtheall.com/ninupdates/reports.php?date=12-03-18_07-00-37&sys=ctr
* https://yls8.mtheall.com/ninupdates/reports.php?date=12-03-18_07-00-42&sys=ktr


## 11.10.0-43

The Old3DS+New3DS 11.10.0-43 system update was released on May 27, 2019. This Old3DS update was released for the following regions: USA, EUR, JPN, CHN, KOR, and TWN. This New3DS update was released for the following regions: USA, EUR, JPN, CHN, KOR, and TWN.

Security flaws fixed: <fill this in manually later, see the updatedetails page from the ninupdates-report page(s) once available for now>.

# Change-log
Official USA change-log:
* Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience

# System Titles
CVer, NVer, BOSS-sysmodule, EUR-only Home Menu, and title 0004001B00010802 were updated.

## BOSS-sysmodule
Codebin was updated.

## Home Menu
Only the EUR Home Menu was updated.

Codebin was updated, no change with RomFS.

## 0004001B00010802
Content of RomFS "/dummy.txt" was bumped from '4' to '5'.

# See Also
System update report(s):
* https://yls8.mtheall.com/ninupdates/reports.php?date=05-27-19_08-00-37&sys=ctr
* https://yls8.mtheall.com/ninupdates/reports.php?date=05-27-19_08-00-41&sys=ktr


## 11.11.0-43E

The Old3DS+New3DS 11.11.0-43E system update was released on August 26, 2019. This Old3DS update was released for the following regions: EUR. This New3DS update was released for the following regions: EUR.

Security flaws fixed: <fill this in manually later, see the updatedetails page from the ninupdates-report page(s) once available for now>.

# Change-log

# System Titles
<fill this in (manually) later>

# See Also
System update report(s):
* https://yls8.mtheall.com/ninupdates/reports.php?date=08-26-19_08-00-37&sys=ctr
* https://yls8.mtheall.com/ninupdates/reports.php?date=08-26-19_08-00-40&sys=ktr


## 11.12.0-44

The Old3DS+New3DS 11.12.0-44 system update was released on November 4, 2019. This Old3DS update was released for the following regions: USA, EUR, JPN, CHN, KOR, and TWN. This New3DS update was released for the following regions: USA, EUR, JPN, CHN, KOR, and TWN.

Security flaws fixed: <fill this in manually later, see the updatedetails page from the ninupdates-report page(s) once available for now>.

# Change-log
Official USA change-log:
*  Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience.

# System Titles
<fill this in (manually) later>

# See Also
System update report(s):
* https://yls8.mtheall.com/ninupdates/reports.php?date=11-04-19_07-05-06&sys=ctr
* https://yls8.mtheall.com/ninupdates/reports.php?date=11-04-19_07-05-11&sys=ktr

Category:Firmware Versions


## 11.13.0-45

The Old3DS+New3DS 11.13.0-45 system update was released on December 2, 2019. This Old3DS update was released for the following regions: USA, EUR, JPN, CHN, KOR, and TWN. This New3DS update was released for the following regions: USA, EUR, JPN, CHN, KOR, and TWN.

Security flaws fixed: <fill this in manually later, see the updatedetails page from the ninupdates-report page(s) once available for now>.

# Change-log
Official USA change-log:
*  Resolved an issue where StreetPass would not work in some cases.

# System Titles
<fill this in (manually) later>

# See Also
System update report(s):
* https://yls8.mtheall.com/ninupdates/reports.php?date=12-02-19_07-00-36&sys=ctr
* https://yls8.mtheall.com/ninupdates/reports.php?date=12-02-19_07-00-40&sys=ktr

Category:Firmware Versions


## 11.14.0-46

The Old3DS+New3DS 11.14.0-46 system update was released for all regions on November 17, 2020 (UTC). This Old3DS update was released for the following regions: USA, EUR, JPN, CHN, KOR, and TWN. This New3DS update was released for the following regions: USA, EUR, JPN, CHN, KOR, and TWN.

Security flaws fixed: yes.

# Change-log
Official USA change-log:
* Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience.

# System Titles
## NATIVE_FIRM
### Kernel11
* svcBindInterrupt and svcUnbindInterrupt will now only accept to handle Arm11 interrupt 15 (FIQ helper) if its running on development hardware, otherwise 0xD8E007EE is returned:
** this is because the affected code path in svcUnbindInterrupt is vulnerable to a double-free vulnerability; this change makes it impossible to trigger on consumer hardware
* When mapping the firmlaunch parameter to the user-specified VA, svcKernelSetState now checks that the provided VA is within the 0x10000000..0x14000000 range (an attacker could previously pass VA=0)
* The compiler seems to have been upgraded (or the optimization parameters changed)

### KIPs
No changes.

### Process9
The anti-downgrade list has been updated accordingly. No other changes.

### Kernel9
Kernel9 has been updated, presumably it's just a rebuild with the latest sources and toolchain.

## Friends-sysmodule
* Reported fpdver upgraded to 0xF.

## SSL-sysmodule
SSLoth was fixed.

Unknown whether there's other changes.

## Internet Browser
* Fix for both exploits used in zoogie's browserhax 2020.
* {...}

## Hotspot list
* "nintendo[1-5]", "NCL-NZSERVICE[2-5]", and "nzae200818" removed
* All remaining SSIDs except "NintendoSpotPass[1-2]" are not Nintendo Zones anymore.

# See Also
System update report(s):
* https://yls8.mtheall.com/ninupdates/reports.php?date=2020-11-17_00-00-33&sys=ctr
* https://yls8.mtheall.com/ninupdates/reports.php?date=2020-11-17_00-00-38&sys=ktr

Category:Firmware Versions


## 11.15.0-47

The Old3DS+New3DS 11.15.0-47 system update was released on July 27, 2021 (UTC). This Old3DS update was released for the following regions: USA, EUR, JPN, CHN, KOR, and TWN. This New3DS update was released for the following regions: USA, EUR, JPN, and KOR.

Security flaws fixed: <fill this in manually later, see the updatedetails page from the ninupdates-report page(s) once available for now>.

# Change-log
Official USA change-log:
*   
*    Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience.
*    
*   

# System Titles
<fill this in (manually) later>

# See Also
System update report(s):
* Old 3DS
* New 3DS

Category:Firmware Versions


## 11.16.0-48

The Old3DS+New3DS 11.16.0-48 system update was released on August 30, 2022 (UTC). This Old3DS update was released for the following regions: USA, EUR, JPN, CHN, KOR, and TWN. This New3DS update was released for the following regions: USA, EUR, JPN, CHN, KOR, and TWN.

Security flaws fixed: <fill this in manually later, see the updatedetails page from the ninupdates-report page(s) once available for now>.

This update does NOT break Luma3DS.

# Change-log
Official USA change-log:
*   
*    Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience.
*    
*   

# System Titles
The following was updated: NVer/CVer, eShop, friends-sysmodule, NATIVE_FIRM, mint, Web browser Data (title 0004001B00018002). EULA was also updated only for JPN.

The following changed in the RomFs for 0004001B00018002:
* "/js/cave.js differ" updated
* "/js/cave.min.js" updated
* "/json/": The "message_" files for localization were updated.
* "/version.txt" updated

## FIRM
Besides the usual changes (version bumps / anti-downgrade list), the only other change was updating sm.

The changes in SM added bound checks to RegisterService and RegisterPort, thereby fixing smpwn (the only other change was removing an unused field in a structure).

# See Also
System update report(s):
* https://yls8.mtheall.com/ninupdates/reports.php?date=2022-08-30_00-00-33&sys=ctr
* https://yls8.mtheall.com/ninupdates/reports.php?date=2022-08-30_00-00-41&sys=ktr

Category:Firmware Versions


## 11.16.0-49

The Old3DS+New3DS 11.16.0-49 system update was released on September 13, 2022 (UTC). This Old3DS update was released for the following regions: USA, EUR, and JPN. This New3DS update was released for the following regions: USA, EUR, and JPN.

Security flaws fixed: <fill this in manually later, see the updatedetails page from the ninupdates-report page(s) once available for now>.

# Change-log
Official USA change-log:
*   
*    Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience.
*    
*   

# System Titles
The following was updated: NVer and Web browser Data (title 0004001B00018002).

# See Also
System update report(s):
* https://yls8.mtheall.com/ninupdates/reports.php?date=2022-09-13_00-00-33&sys=ctr
* https://yls8.mtheall.com/ninupdates/reports.php?date=2022-09-13_00-00-39&sys=ktr


## 11.17.0-50

The Old3DS+New3DS 11.17.0-50 system update was released on May 23, 2023 (UTC). This Old3DS update was released for the following regions: USA, EUR, and JPN. This New3DS update was released for the following regions: USA, EUR, and JPN.

Security flaws fixed: yes.

# Change-log
Official USA change-log:
*   	Further improvements to overall system stability and other minor adjustments have been made to enhance the user experience.
*     

# System Titles
The following titles were updated: CVer/NVer, System Settings, eShop, Home Menu (USA-only), 0004001B00018002 (Web browser Data).

## System Settings
Mset can now display the full DSiWare export banner string length without corrupting the stack. This fixes a nearly 4 year-old exploit, Bannerbomb3.

The codebin in ExeFs was updated. RomFs only had localization updated, for USA-region this is: "/message_US_LZ.bin".

## eShop
The codebin in ExeFs was updated. No RomFs changes.

## Home Menu
The codebin in ExeFs was updated. No RomFs changes.

Code was added to POST a JSON to https://ctr-o2fgs.cdn.nintendo.net/flags with some privacy related settings. This mimics what the european Home Menu had been doing for some time. It's currently unknown if there are any more changes.

## 0004001B00018002
RomFs changes:
* "/index_US_English.html", "/index_US_French.html", "/index_US_Portuguese.html", "/index_US_Spanish.html" updated
* "/json/message_US_English.json", "/json/message_US_French.json", "/json/message_US_Portuguese.json", "/json/message_US_Spanish.json" updated
* "/version.txt" updated

# See Also
System update report(s):
* https://yls8.mtheall.com/ninupdates/reports.php?date=2023-05-23_00-00-33&sys=ctr
* https://yls8.mtheall.com/ninupdates/reports.php?date=2023-05-23_00-00-41&sys=ktr
