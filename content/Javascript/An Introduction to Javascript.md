Javascript is the programming language used to manipulate the User Interface of the game. There are a lot of functions available in Javascript that a programmer can use to achieve their goals, if they want to change a given UI element, or add a new one. Unlike Civ VI, where gameplay scripting was Lua, a lot of Javascript functions in Civ VII can affect the game state. It is also used to make procedurally generated maps, and to set up the map at an age transition.

If you already have experience with programming languages, a good guide to Javascript specific quirks and syntax is here:
> https://learnxinyminutes.com/javascript/

# UI Context
For most use cases, all you will care about is the UI context. Context basically means what functions and objects are available.

# Implementation
When you add a Javascript file, normally through UIScripts:
```xml
<ActionGroup id="my-cool-ui" scope="game" criteria="always">
    <Properties>
       <LoadOrder>10</LoadOrder>
    </Properties>
    <Actions>
       <UIScripts>
          <Item>my-cool-script.js</Item>
       </UIScripts>
    </Actions>
</ActionGroup>
```
it will read your file and execute it on loading into a game. Often, you want your Javascript to run after that, or even re-run. This is where functions come in, and Engine events. A function runs some code you defined, often using input values when its called. And engine events are basically signals that the game engine sends that you can plug your function to listen to. So anytime it sends a specific signal, like PlayerTurnActivated, your function could be wired to listen to it, and run when it sees that. Here's an example using DiplomacyDeclareWar:
```js
function myCoolFunction(data) {
    console.error('oh no! war!', JSON.stringify(data));
}
engine.on("DiplomacyDeclareWar", myCoolFunction);
```

And a slightly more useful one, that reports the local player's gold at the start of each of their turns:
```js
function onTurnStart(data) {
    if (data.player !== GameContext.localPlayerID) return;  // fires for every player, so filter
    const player = Players.get(GameContext.localPlayerID);
    console.error(`Turn ${Game.turn}: ${player.Treasury.goldBalance} gold`);
}
engine.on("PlayerTurnActivated", onTurnStart);
```

The easiest way to find which events exist, and what they're for, is to search the base game's Javascript for `engine.on(` and see what Firaxis listens to. Some of the most used are `PlayerTurnActivated`, `LocalPlayerTurnEnd`, `CitySelectionChanged`, `UnitSelectionChanged` and `ConstructibleAddedToMap`.

%% TODO add index of all found events from event sniffer %%
# Imports
You can import functions and variables from other files, both from the base game and from your own mod. An import looks like this:
```js
import DiplomacyManager from '../diplomacy/diplomacy-manager.js';
```
An important note when looking at base game files, is they will use relative imports. That code snippet is from `base-standard/ui/diplomacy-actions/panel-other-diplomacy.js`, and the import is from `base-standard/ui/diplomacy/diplomacy-manager.js`. What the `../` means in the import is, go up a folder. So go up from the diplomacy-actions folder to the ui folder, and then it can navigate to that file. From a mod, you are somewhere else entirely, so you use the full path, starting with the module name:
```js
import DiplomacyManager from '/base-standard/ui/diplomacy/diplomacy-manager.js';
```
To import from your own mod, the path starts with your mod's id from the .modinfo:
```js
// in a mod with <Mod id="my-cool-mod" ...>
import { myHelper } from '/my-cool-mod/ui/helpers.js';
```

AN IMPORTANT NOTE: if you write a bad import that would fail, your file will not run! Even if you put your imports below a test logging message like `console.error('file started')`, that will not show, because Javascript gathers and loads all the imports before running any of the file.

# Workflow
Programming should be an iterative process, particularly when you are just starting out. It's a huge pain after writing a ton of code, and seeing that it doesn't work and having to go line-by-line seeing what the problem is. For writing a new piece of code, I would encourage using a console, either the [[Firetuner]] or the [[DevTools Setup|Devtools]] one, to write each line, confirm you are getting what you expect back, and then proceed to the next line.

This can become impractical when designing large pieces of code, or ones that rely on information from Events. So your best bet is to use logging statements to confirm your assumptions about your code:
```js
console.error('Hello World', Players.get(0).name);
```
A line like this will show up in your UI.log. Use `console.error` rather than `console.log`: by default, `console.log` output doesn't make it into UI.log at all.

Civ VII can also hot-reload UI scripts, once you set `UIFileWatcher 1` in your [[AppOptions.txt#UI hot reload|AppOptions.txt]]. Then when you save a file loaded through `UIScripts`, the game picks up the change, so you can edit mid-game, alt-tab back in, and see the result. Files loaded with `ImportFiles` don't hot-reload, see [[User Interface Mod]].


## Contexts
Javascript in Civ VII doesn't all run in one place. There are several separate contexts, each with its own set of globals, and they **cannot** see each other's variables:
- **UI context**: the regular in-game UI, where your `UIScripts` run. It has the DOM (`document`, `window`), `localStorage`, the `engine` event system, and the game objects like `Players`, `Game`, `GameplayMap`, `Units` and `Cities`. Anything you `console.error` goes to UI.log. This is where you will spend most of your time.
- **Shell context**: the main menu and game setup screens, for `scope="shell"` ActionGroups. Similar to the UI context, but there's no game loaded, so there are no players or map.
- **Age transition context**: runs on the loading screen between ages, for `AgeTransitionScripts`. It has the game objects plus map builders like `TerrainBuilder` and `ResourceBuilder`, but **no** `window`, `localStorage` or DOM. Output goes to Scripting.log, and you need `console.error`, not `console.log`, to see it there.
- **Map generation context**: runs map scripts when a game is created, with the same map builder tools.

Because these contexts can't share variables, passing data from one to another needs a bridge. The one that works is game configuration values, which are saved with the game:
```js
// In the UI context, e.g. when the age ends
Configuration.editGame().setValue("MyModKey", JSON.stringify(payload));

// In the age transition context, reading it back
const payload = JSON.parse(Configuration.getGameValue("MyModKey"));
```
Note the read side uses `Configuration.getGameValue()` directly, as `Configuration.editGame()` and `Configuration.getGame()` don't exist in the age transition context.

%% TODO: section on code completion with globals.d.ts / discovered_types.ts, with a screenshot (old Sublime/Lua screenshot removed) %%
