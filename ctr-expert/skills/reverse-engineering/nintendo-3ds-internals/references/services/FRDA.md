# FRDA — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 17 command pages, 4915 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## Aliases / redirects

- FRDA:UpdateFriendDisplayName → FRDA:UpdateFriendScreenName


## FRDA:AddFriendOffline

# Request

  Header: Cmd=0x0407, Param=54, Xlat=0
- [4 words] FriendKey
- [24 words] Friend Mii Data
- [18 words] FriendProfile
- [6 words] 10-Character UTF-16 Screen Name (10 characters + null termination)
- bool, profanity flag
- u8, Mii Character Set

# Response

  Header: Cmd=0x0407, Param=1, Xlat=0
- Result code

# Description
Adds a friend to the local friends list, without registering it to the friends server.


## FRDA:AddFriendOnline

# Request

  Header: Cmd=0x0406, Param=1, Xlat=2
- Principal ID of friend to add
- handle descriptor for copying 1 handle(s)
- Completion handle

# Response

  Header: Cmd=0x0406, Param=1, Xlat=0
- Result code

# Description
Adds a friend to the local friends list and registers the friend with the friends server.


## FRDA:CreateLocalAccount

# Request

  Header: Cmd=0x0401, Param=4, Xlat=0
- u8, local account ID of to be created account
- NASC Environment (0: Production, 1: Testing, 2: Development)
- Server type letter value
- u8, Server type number value

# Response

  Header: Cmd=0x0401, Param=1, Xlat=0
- Result code

# Description
Creates a new local account with the given server configuration.


## FRDA:DeleteLocalAccount

# Request

  Header: Cmd=0x0402, Param=1, Xlat=0
- u8, local account ID of account to delete

# Response

  Header: Cmd=0x0402, Param=1, Xlat=0
- Result code

# Description
Deletes the account with the specified local account ID.


## FRDA:IncrementMoveCount

# Request

  Header: Cmd=0x0401, Param=0, Xlat=0

# Response

  Header: Cmd=0x0410, Param=1, Xlat=0
- Result code

# Description
Increments the move count in the current local account.


## FRDA:LoadLocalAccount

# Request

  Header: Cmd=0x0403, Param=1, Xlat=0
- u8, local account ID of account to load

# Response

  Header: Cmd=0x0403, Param=1, Xlat=0
- Result code

# Description
Loads the account with the specified local account ID.

This command will only run if no local account is loaded. If an account is currently loaded and this command is used, error 0xC960C4F6 is returned.


## FRDA:RemoveFriend

# Request

  Header: Cmd=0x0409, Param=4, Xlat=0
- [4 words] FriendKey

# Response

  Header: Cmd=0x0409, Param=1, Xlat=0
- Result code

# Description
Removes a friend from the friends list. If the system is connected to the internet, the friend will also be removed server-side.


## FRDA:SaveLocalAccountData

# Request

  Header: Cmd=0x0405, Param=0, Xlat=0

# Response

  Header: Cmd=0x0405, Param=1, Xlat=0
- Result code

# Description
Saves all data related to the currently loaded account to the Friends Savegame.


## FRDA:SetLocalAccountId

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x04030040] |
| 1 | Local account ID |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This switches the current local account being used on friends to the given one.


## FRDA:SetNcPrincipalId

# Request

  Header: Cmd=0x040E, Param=1, Xlat=0
- u32, NcPrincipalId

# Response

  Header: Cmd=0x040E, Param=1, Xlat=0
- Result code

# Description
Sets the NcPrincipalId in the Friends Savegame.


## FRDA:UnloadLocalAccount

# Request

  Header: Cmd=0x0404, Param=0, Xlat=0

# Response

  Header: Cmd=0x0404, Param=1, Xlat=0
- Result code

# Description
Unloads the account with the specified local account ID.


## FRDA:UpdateComment

# Request

  Header: Cmd=0x040F, Param=9, Xlat=0
- [9 words] 16-Character UTF-16 Comment (Personal Message) (16 characters + null termination)

# Response

  Header: Cmd=0x040F, Param=1, Xlat=0
- Result code

# Description
Updates the personal status comment (message).


## FRDA:UpdateFavoriteGame

# Request

  Header: Cmd=0x040D, Param=4, Xlat=0
- [4 words] GameKey of the own favorite title

# Response

  Header: Cmd=0x040D, Param=1, Xlat=0
- Result code

# Description
Updates the favorite title shown in the own friend card of the friends list.


## FRDA:UpdateFriendScreenName

# Request

  Header: Cmd=0x0408, Param=11, Xlat=0
- [4 words] FriendKey
- [6 words] 10-Character UTF-16 Screen Name (10 characters + null termination)
- u8, Character set of this friend's console

# Response

  Header: Cmd=0x0408, Param=1, Xlat=0
- Result code

# Description
Updates the screen name for the friend specified by the given friend key.


## FRDA:UpdateMii

# Request

  Header: Cmd=0x040C, Param=32, Xlat=0
- [24 words] Friend Mii Data
- [6 words] 10-Character UTF-16 Screen Name (10 characters + null termination)
- bool, profanity flag
- u8, Mii Character Set

# Response

  Header: Cmd=0x040C, Param=1, Xlat=0
- Result code

# Description
Updates the Mii data of the personal Mii shown in the own friend card of the friends list.


## FRDA:UpdatePlayingGame

# Request

  Header: Cmd=0x040A, Param=4, Xlat=0
- [4 words] GameKey of the game being played

# Response

  Header: Cmd=0x040A, Param=1, Xlat=0
- Result code

# Description
Updates the game shown in the "Currently playing:" section of the friends list.


## FRDA:UpdatePreference

# Request

  Header: Cmd=0x040B, Param=3, Xlat=0
- bool IsPublicMode, whether or not the online status is shown
- bool IsShowGameMode, whether or not the currently played game is shown
- bool IsShowPlayedMode, whether or not the play history is shown

# Response

  Header: Cmd=0x040B, Param=1, Xlat=0
- Result code

# Description
Updates the friend notification settings.
