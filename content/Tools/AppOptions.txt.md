AppOptions.txt is a file that you can edit to adjust certain settings in Civ VII, including ones you cannot access from the regular settings menu. It's in the same folder as your Mods folder:
> **Windows**: `%LOCALAPPDATA%/Firaxis Games/Sid Meier's Civilization VII/AppOptions.txt`
> **Mac**: `~/Library/Application Support/Civilization VII/AppOptions.txt`
> **Linux/Steam Deck**: `~/My Games/Sid Meier's Civilization VII/AppOptions.txt`

N.B. the semicolon is how you comment out text in this file. To turn a setting on, remove the semicolon at the start of the line.
```
;CopyDatabasesToDisk 0     <- off, the semicolon means this line is ignored
CopyDatabasesToDisk 1      <- on
```
The game only reads this file when it launches, so restart after changing it.

# Essentials

## Database copies
```
;Make copies of commonly used databases to disk after they have been updated.
CopyDatabasesToDisk 1
```
Makes the game save copies of its databases as `.sqlite` files in the Debug folder, which you can open with a [[Database Viewer]]. Without this, there is no database copy to look at.

## FireTuner
```
;Enable FireTuner. 1 : Enable, 2: Disable, -1 : Default
EnableTuner 1
```
Lets [[Firetuner]], an interactive command line terminal connect to the game.

## Debug Panels
```
;Enable Debug Panels. 1 : Enable, 0 : Disable, -1 : Default
EnableDebugPanels 1
```
Lets you open the in-game debug panels with the backtick (`` ` ``) key.

## UI Debugger
```
;UI Remote Debugger, 0 = Disabled, 1 = Enabled
UIDebugger 1
```
Lets you inspect the game's UI from Chrome, see [[DevTools Setup]].

## UI hot reload
```
;Watch UI-loaded files for changes and automatically reload, 0 = Disabled, 1 = Enabled
UIFileWatcher 1
```
Reloads UI files as soon as you save them, so you can see Javascript and CSS changes without restarting. Very much worth having on.

# Nice to have
## Skip the intro videos
```
;Show all optional introduction sequences. 0 will force off, 1 will force on.
ShowIntroSequences 0
```
Under `[Shell]`. You will be relaunching the game a lot, so this saves a bit of time every launch.

## Plot debug info
```
;Shows debug information about plots in tooltips.
ShowDebugTooltips 1
```
Under `[UI]`. Adds extra information to the plot tooltip when you hover, including the x and y coordinates of the plot. Surprisingly useful when testing scripts in a console, since you can see exactly which plot you are pointing at.

## More detailed logs
```
;Verbosity of modding.log. 0 = Off, 1 = Minimal, 2 = Normal, 3 = Detailed, 4 = Diagnostic
ModdingLogLevel 3

;Game Effects logging level, 0 = Off, 1 = Minimal, 2 = Normal, 3 = Detailed, 4 = Diagnostic
GameEffectsLogLevel 2
```
`ModdingLogLevel` is under `[Debug]`, `GameEffectsLogLevel` under `[GameCore]`.
Can be useful if a Modifier or Requirement is acting very strangely, but its often very difficult to manually understand.
