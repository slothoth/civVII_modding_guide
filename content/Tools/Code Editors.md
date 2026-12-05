Having a good code editor will speed your modding so you can do more with less time, catch bugs before you make them, prevent syntax errors, and generally make the experience better. There are many options for code editors. Visual Studio Code, Sublime, PyCharm, even something very basic like Notepad++. You can even use code editors inside a Database Viewer like DBeaver. Most code editors are created roughly equal, so if you already use one of those, I'd just say stick with it. Lets go through installing a code editor, and what advantages it brings:

# Installing a Code Editor

For this tutorial we will use [Visual Studio Code](https://code.visualstudio.com/Download), as it is simple yet allows hooking up the test Database, Javascript checking, XML linting and other useful tools with a few simple plugins. It should be simple to install. These setups will probably apply to any other code editor.
# Setting up a Project
Open Visual Studio and use File > Open Folder and navigate to a folder you want to work in and click Open. This is now a Project Workspace you can use, where it can use the contents of anything in this project to help you write in your current file. You can make new files in this window with Ctrl-N or rightclick New File. You can then save that file with Ctrl-S or File>Save As... . By saving with a given file extension like .js or .xml, that file will then automatically get checked for syntax.

# Find in Files

One way the Project Workspace helps us out is finding files. As your project starts getting bigger, you will start finding it harder to find exactly where you wrote something. This is where a Find in Files tool helps. In VS Code (and Sublime), do Ctrl-Shift-F (or Cmd-Shift-F for Mac). This opens a finder window at the bottom, which you can use to find those instances.

This is useful for more than just your own files! I often open the game's install folder as a workspace, and use it to search for text I am interested in. The game's data and UI live under `Base/modules/` (like `base-standard` and the three age modules) and each DLC's `modules` folder. Say I want to know how the Monument is set up, I can search for `BUILDING_MONUMENT` and find every file it's used in, XML, SQL and Javascript alike. If I see some text on screen and want to know which UI file shows it, I search the localization files for the text, get its `LOC_` key, then search the Javascript for that key. This also is very useful for mods I want to understand so I can do something similar.

You can also achieve this effect with Notepad++ Find in Files, or a Command line tool like RipGrep, or software like AgentRansack.
# Javascript setup
VS Code understands Javascript out of the box, so you get syntax highlighting and basic error checking for your UI scripts without installing anything. Mistakes like a missing bracket get a red squiggle, and you can hover over it to see what's wrong.

What it doesn't know about is the game's own objects, like `Players`, `GameplayMap` or `Controls`, since they are created by the game rather than defined in a file. Code completion for those needs type declaration files, which describe what each object has.

%% TODO: write up code completion with globals.d.ts once the declarations are regenerated, with a screenshot %%

We can use the resource globals.d.ts that i generated from some crawling through these objects, and moreover, apply them to our JS environment, so that we can get typing.
The appeal of this is that it can do completions, much like a phones predictive text, and also some type safety warnings, so it will tell you what type is expected to return from a given object function.
# XML setup
You should be able to get some nice basic XML highlighting almost out the box for .xml files. But importantly, quite a lot of files have a different extension than .xml, but are XML, and are not correctly detected as XML. So you need to tell your editor how to interpret that extension. The easiest way in VS Code is to open a file with that given extension, then click the highlighted section on the bottom right, in this case, saying XML as I already have this configured. You can be sure its the right one if you hover it and it says "Select Language Mode".
![[XML_Formatting.png]]
Click it, and you should get a dropdown, and you can select XML:
![[select_lang_vsCode.png]]
Now you should have better XML highlighting and syntax, seeing mistakes at a glance, like the missing Dependencies end Tag here:
![[xml_lint_syntax_error.png]]
# SQL Setup
Running SQL commands within your editor is possible. This can also be done in Database Viewer software like DBeaver, which have in built simple editors you can run against the database. In an editor like VS Code, you need to hook up your database copy to your editor. For this, you will need two plugins, SQLTools and SQLTools-sqlite from the marketplace.
![[sqltools-vscode.png]]
Once installed, you should have an extra cylinder icon on the left bar. Click it, and Add New Connection, and choose SQLite. Then give it a name and its location:
![[vs_code_sqlite_connection.png]]

You can then inspect the database as you would for a database viewer:

![[vscode_sql_inspect.png]]

You can then get some decent completions in script files:
![[vscode_sql_completion.png]]
## The best SQL coding experience (that isn't free)
The best code editor for SQL coding is hands down Datagrip, or any IntelliJ product with their Database Tools and SQL add-on. The reason I don't recommend it primarily is that its a paid product, though University students can likely get it free from a student license. But if you can get it for free, I highly recommend it. Like others, it can hook up the gameplay database, but it has extra features that others do not:
![[intelliJ_linting_good.png]]

That you wouldn't get with VS Code:
![[vscode_missing_sql_linting.png]]
It also provides better completions for columns.


# Fast logging checks
A nice thing with code editors is that they will update open files in real-time. So you can have your Modding.log, Database.log and UI.log open, and see new logs appear in real time. To make this the most efficient, add the game's Logs folder to your project, so they are always one click away. In VS Code, use File > Add Folder to Workspace, and pick the Logs folder next to your Mods folder:
> **Windows**: `%LOCALAPPDATA%/Firaxis Games/Sid Meier's Civilization VII/Logs/`
> **Mac**: `~/Library/Application Support/Civilization VII/Logs/`
> **Linux/Steam Deck**: `~/My Games/Sid Meier's Civilization VII/Logs/`

## Log types
- **Modding.log**: which mods were found and loaded, and errors in your .modinfo.
- **Database.log**: errors from your SQL and XML.
- **UI.log**: output and errors from your UI Javascript, including your `console.error` lines.
- **Scripting.log**: output from age transition and map scripts.

You can do the same with the Mods folder, so your mod and its logs sit side by side in one window.
