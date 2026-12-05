FireTuner is a debugging tool built by Firaxis. It connects to the running game and gives you a Javascript console where you can run commands in the game's different contexts, plus a set of panels that work like an in-game editor: cheating in yields and techs, placing units, inspecting modifiers, and so on. It's the fastest way to test things without playing turns.

# Setup
FireTuner comes with the **Civilization VII Modding SDK**, which you can install from the Tools section of your Steam library. The SDK also has the Steam Workshop Uploader and Firaxis' own modding [[Documentation]].

FireTuner is Windows only. On Mac, you can still send commands to the game from the command line, see [[#FireTuner on Mac]].

You also need to enable it in your [[AppOptions.txt#FireTuner|AppOptions.txt]] with `EnableTuner 1`.

FireTuner will open but will be essentially worthless until you load into a game.

The console is great for building up code a line at a time:
```js
Players.getAliveMajorIds()
Players.get(0).Cities.getCapital().name
```
Run a line, check you get what you expect back, then move on to the next. Annoyingly you cant copy paste, but it does have the standard terminal features like up and down going to previously entered commands.

# Panels
FireTuner can also load `.ltp` files, Firaxis' format for tuner panels, basically their own UI defined in XML files with buttons, lists and fields, and Javascript to drive them. The panels that come with the SDK cover most of the game. You can also make and edit `.ltp` files yourself, which can be  handy if you want to expand existing .ltps, or have common workflows.

I encourage you to explore the different panels to see which are useful to you, but here are some highlights:

## Player
The quickest way to cheat in stuff to setup testing. Buttons for granting yields, attribute points, and unlocking techs and civics. 

## Map
A mini-Worldbuilder that lets you place biomes, features, resources, discoveries and improvements on the map, and reveal the whole map with Explore All. 

## Units
Lists each player's units and their IDs, which is handy when scripting, to find a specific unit and test things on it. You can also give experience, damage units, and see their abilities and promotions.

## Modifiers and Requirements
Through some black magic I don't quite understand, these list every modifier and requirement currently active in the game. You can see each modifier's owner, collection and effect, whether its requirements are met, and how many instances are active. When a modifier from your mod isn't working, this is where to check whether it exists at all, and if so, which requirement is failing. There's also a **Player Modifiers** panel for just one player's modifiers.
I would recommend using the extended version I made that adds stuff like a searchbar, and filters out noise. %% TODO insert that .ltp panel %%
## Autoplay
Lets the AI play turns for everyone, including you, for a set number of turns. Useful for testing something that only happens later in the game, or for watching how the AI uses your content.

# FireTuner on Mac
The FireTuner app itself doesn't run on Mac, but the game still listens for tuner connections when `EnableTuner 1` is set, so you can send commands to it from the command line. People have built tools for this, for example [FiretunerTerminal](https://github.com/ghost-ng/FiretunerTerminal).
