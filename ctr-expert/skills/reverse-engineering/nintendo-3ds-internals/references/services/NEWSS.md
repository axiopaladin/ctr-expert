# NEWSS — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 18 command pages, 11169 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## Aliases / redirects

- NEWSS:GetNotificationHeaderOther → NEWSS:SetNotificationHeaderOther


## NEWSS:AddNotification

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000100C6] |
| 1 | Header buffer size |
| 2 | Message buffer size |
| 3 | Image buffer size, can be zero |
| 4 | (HdrSize<<4) \| 10 |
| 5 | Header buffer ptr |
| 6 | (MsgSize<<4) \| 10 |
| 7 | Message buffer ptr |
| 8 | (ImageSize<<4) \| 10 |
| 9 | Image buffer ptr, can be 0x0 |

# Header structure

| Offset | Size | Description |
|---|---|---|
| 0x0 | 0x1 | u8 flag: 0 = invalid, 1 = valid ("notification exists" flag). |
| 0x1 | 0x1 | u8 flag: 0 = read, 1 = unread |
| 0x2 | 0x1 | u8 flag: 0 = image data is not JPEG, 1 = image data is JPEG. |
| 0x3 | 0x1 | u8 flag: 0 = non-SpotPass notification, 1 = SpotPass notification (zero for system notifications) |
| 0x4 | 0x1 | u8 flag: 0 = opted in to this notification, 1 = opted out of this notification |
| 0x5 | 0x1 | u8 flag: 0 = message doesn't have a browser link, 1 = message has a browser link |
| 0x6 | 0x1 | u8 flag: unknown |
| 0x7 | 0x1 | padding? |
| 0x8 | 0x8 | u64 programID: notification source (zero for system notifications) |
| 0x10 | 0x4 | u32 nsDataId: set by the sysmodule when handling BOSS notifications |
| 0x14 | 0x4 | u32 version: set by the sysmodule when handling BOSS notifications |
| 0x18 | 0x8 | u64 jumpParam: specified by source app and later retrieved via APT to identify which notification, if any, it was launched from |
| 0x20 | 0x8 | padding? |
| 0x28 | 0x8 | u64 datetime: milliseconds since January 1, 2000. |
| 0x30 | 0x40 | UTF-16 string for the notification title |

This structure is 0x70-bytes.

When NEWSS:GetNotificationHeader is used where the u8 flag at 0x3 is value 1, news-module then uses boss:P command 0x04070080 with the u64 programID at offset 0x8 in this header. When that's successful, NEWSS:GetNotificationHeader copies the output u8, the SpotPass opt-out flag, from that BOSS command to the u8 flag at 0x4. Otherwise, the opt-out flag is 0 for opted in.

# Message
This is an UTF-16 string for the notification message text, this buffer includes the null-terminator. When the message has the browser link flag set, the URL it's located after the null-terminator of the message text as a UTF-8 string, also with null-termination. The maximum size in bytes is 0x1780.

# Image
The MPO data is optional. This is displayed on the top-screen by the notifications applet. The maximum size in bytes is 0x10000.

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |

# Description
This adds a notification to the list of notifications, which is displayed by the notifications applet. This is added to the end of the list of notifications.


## NEWSS:GetNewsDBHeader

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000A0042] |
| 1 | Size |
| 2 | (Size<<4) \| 12 |
| 3 | Output buffer ptr |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |
| 2 | Actual copied size. |

# Description
This copies the header from the start of the news.db save-file in news-module memory, to the output buffer. The max size is 0x10-bytes.


## NEWSS:GetNotificationHeader

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000B0082] |
| 1 | Notification ID |
| 2 | Header buffer size |
| 3 | (HdrSize<<4) \| 12 |
| 4 | Header buffer ptr |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |
| 2 | Actual copied size. |

# Description
This writes the header structure for the specified notification, to the output buffer. The max size is 0x70-bytes.

This does additional processing with the output buffer after copying the data there, see here.


## NEWSS:GetNotificationImage

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000D0082] |
| 1 | Notification ID |
| 2 | Size |
| 3 | (Size<<4) \| 12 |
| 4 | Buffer ptr |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |
| 2 | Actual read size from the .mpo file. |

# Description
This reads the news-module .mpo save-file for the specified notificationID, into the output buffer.

The notifications applet uses hard-coded size 0x10000 for this.


## NEWSS:GetNotificationMessage

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000C0082] |
| 1 | Notification ID |
| 2 | Size |
| 3 | (Size<<4) \| 12 |
| 4 | Buffer ptr |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |
| 2 | Actual read size from the .txt file. |

# Description
This reads the news-module .txt save-file for the specified notificationID, into the output buffer.

The notifications applet uses hard-coded size 0x1780 for this.


## NEWSS:GetTotalArrivedNotifications

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00140000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |
| 2 | Total pending BOSS notifications |


## NEWSS:GetTotalNotifications

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00050000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |
| 2 | Total notifications |


## NEWSS:ResetNotifications

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00040000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |

# Description
This erases the internal database and then deletes the system savedata for the NEWS sysmodule and re-creates it again. The news.db file isn't created in this process.


## NEWSS:SetAutomaticSyncFlag

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00110040] |
| 1 | u8 Flag |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |

# Description
This sets the input value to an internal state, which is checked when handling BOSS notifications. If the state isn't set to zero, then any new BOSS notifications will not be synced automatically. The "unread notifications" flag on news.db will still be set, regardless of this value.


## NEWSS:SetInfoLEDPattern

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000E0040] |
| 1 | u32 array index, internally this is handled as an u8. When a certain state field is zero, news-module internally sets bit0 in this index, otherwise bit0 is cleared. |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This uses the input array index value to load data from an array, the loaded data is then used with PTMSYSM:SetInfoLEDPattern.

The array index is not validated at all. Using out-of-bounds values should not be attempted at all, since invalid data with PTMSYSM:SetInfoLEDPattern can cause a brick.


## NEWSS:SetNewsDBHeader

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00060042] |
| 1 | Size |
| 2 | (Size<<4) \| 12 |
| 3 | Buffer ptr |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |

# Description
This copies the input buffer to the header at the start of the news.db save-file in news-module memory, then writes the updated news.db to savedata. The max size is 0x10-bytes.


## NEWSS:SetNotificationHeader

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00070082] |
| 1 | Notification ID |
| 2 | Header buffer size |
| 3 | (HdrSize<<4) \| 10 |
| 4 | Header buffer ptr |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |

# Description
This writes the input header structure for the specified notification, to the stored news-module notification header.


## NEWSS:SetNotificationHeaderOther

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00120082] |
| 1 | Notification ID |
| 2 | Header buffer size |
| 3 | (HdrSize<<4) \| 10 |
| 4 | Header buffer ptr |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |

# Description
This is the same as NEWSS:SetNotificationHeader, but it only applies the changes in memory, and doesn't save the changes to the savedata.


## NEWSS:SetNotificationImage

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00090082] |
| 1 | Notification ID |
| 2 | Size |
| 3 | (Size<<4) \| 10 |
| 4 | Buffer ptr |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |

# Description
This writes the input buffer to the news-module .mpo save-file for the specified notificationID, the filesize is set to the input size.


## NEWSS:SetNotificationMessage

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00080082] |
| 1 | Notification ID |
| 2 | Size |
| 3 | (Size<<4) \| 10 |
| 4 | Buffer ptr |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |

# Description
This writes the input buffer to the news-module .txt save-file for the specified notificationID, the filesize is set to the input size.


## NEWSS:SyncArrivedNotifications

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000F0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |

# Description
This manually syncs all pending notifications that are present on the sysmodule "boss savedata". The news sysmodule queries the list of notifications with 
BOSS command 0x00100102 (GetNsDataIdList), then gets some NS data information for each data ID with command 0x002700C2 (GetNsDataHeaderInfo) type=5 and command 0x002D0040 (GetNsDataLastUpdate), and finally reads the notification data.

The sysmodule then extracts all the notification data from the BOSS notification and saves it to the savedata.

# BOSS notification
The BOSS notification data is a modified version of a regular notification. It combines a custom header, a fully allocated message (size: 0x1780 bytes) and an optional image, all appended in a single file.

# Header structure

| Offset | Size | Description |
|---|---|---|
| 0x0 | 0x1 | u8 flag: 0 = invalid, 1 = valid ("notification exists" flag). Always 0x1 |
| 0x1 | 0x1 | u8 flag: 0 = read, 1 = unread. Always 0x1 |
| 0x2 | 0x1 | u8 flag: 0 = image data is not JPEG, 1 = image data is JPEG. |
| 0x3 | 0x1 | u8 flag: 0 = non-SpotPass notification, 1 = SpotPass notification (zero for system notifications) |
| 0x4 | 0x1 | u8 flag: 0 = opted in to this notification, 1 = opted out of this notification. Always 0x0 |
| 0x5 | 0x1 | u8 flag: 0 = message doesn't have a browser link, 1 = message has a browser link |
| 0x6 | 0x1 | u8 flag: unknown |
| 0x7 | 0x1 | padding? |
| 0x8 | 0x8 | u64 programID: notification source (zero for system notifications) |
| 0x10 | 0x8 | u64 jumpParam: specified by source app and later retrieved via APT to identify which notification, if any, it was launched from |
| 0x18 | 0x8 | padding? |
| 0x20 | 0x40 | UTF-16 string for the notification title |


## NEWSS:SyncOneArrivedNotification

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00100040] |
| 1 | u8 Flag |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |

# Description
This is similar to SyncArrivedNotifications, but it only syncs the first entry of the NsDataList. If the input flag isn't zero, the BOSS notification flag 0x6 is set to 1.


## NEWSS:WriteNewsDBSavedata

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00130000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Resultcode |

# Description
This writes the news.db data stored in news-module memory to the save-file. This is done automatically when using any commands which write to the news.db data in memory.
