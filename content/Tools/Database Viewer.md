A database viewer lets you open the copy of the game's database that gets generated when you load into a game, so you can look up how Firaxis set something up, write SQL commands against it, check those commands work, and debug them.

First, make sure the game is saving those copies, by setting `CopyDatabasesToDisk 1` in your [[AppOptions.txt#Database copies|AppOptions.txt]]. Then start a game. The copies are written to the Debug folder, next to your Mods folder:
> **Windows**: `%LOCALAPPDATA%/Firaxis Games/Sid Meier's Civilization VII/Debug/`
> **Mac**: `~/Library/Application Support/Civilization VII/Debug/`
> **Linux/Steam Deck**: `~/My Games/Sid Meier's Civilization VII/Debug/`

There are several copies, one per database:
- **gameplay-copy.sqlite**: the one you want most of the time. All the gameplay data, like Constructibles, Units, Modifiers and Traditions.
- **frontend-copy.sqlite**: the game setup database, like which leaders, maps and game options are available.
- **localization-copy.sqlite**: all the text, in the LocalizedText table.
- **images-copy.sqlite** and **colors-copy.sqlite**: icon and colour definitions.

A few things to know about these copies:
- They reflect your **last loaded game**, including any mods you had on. That's what makes them useful for debugging, as you can see whether your changes actually went in.
- Civ VII builds a separate database for each age, so the copy only has the data for the age you last played. If you're looking for an Antiquity unit and loaded a Modern game, it won't be there.
- Editing them does nothing to the game, and they are overwritten when you start or load another game.
- The game empties all the data in the Gameplay database tables on going back to the frontend
# DBeaver
My recommendation for a Database viewer would be [DBeaver](https://dbeaver.io/download/). It's free software, and it can run SQL as well as browse the tables. A simpler alternative is [DB Browser for SQLite](https://sqlitebrowser.org/). Let's go through setting up DBeaver:

First install the software, and then open it. We need to connect to our database, so we go File>New then in the new window DBeaver>Database Connection. There will then be lots of options, pick SQLite, if it's not visible, search for it. Then in the next section, next to Path there should be a button "Open". Use that to navigate to `gameplay-copy.sqlite` in the Debug folder.

Then click Finish. You should be connected to a debug copy of the gameplay database! You can now open an SQL editor on it to run scripts, to see how your mod might work, or how it might error. Or inspect the contents.

DBeaver keeps the connection pointing at the file, so after you load a new game, you just need to refresh the connection (F5) to see the new data.

%% TODO Testing SQL against DB in a way that can be easily rollbacked, i.e. TRANSACTIONS %%
