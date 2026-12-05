A User Interface mod will add, or change, an existing UI element. Civ VII's UI is built like a web page. It runs on Coherent GameFace, which is essentially a cut-down web browser inside the game, so the UI is made of HTML elements, styled with CSS, and driven by Javascript. If you've done any web development, a lot of this will be familiar. If not, it's worth knowing the three pieces:
- **Javascript (.js)**: the logic. This is where almost all UI modding happens.
- **HTML**: the elements on screen, like divs, buttons and text. 
- **CSS (.css)**: the styling, like sizes, colours and layout, which you can reuse across elements.

Coherent GameFace also comes with a Chrome Devtools style debugger, which lets you click on any part of the screen to see which element it is, inspect its styles, and run Javascript live. It can speed up UI modding a lot, and also helps with error stack traces the logs cannot handle: [[DevTools Setup]].

## Where the UI lives
The base game's UI files are in the game install, under each module, like `Base/modules/base-standard/ui/` and `Base/modules/core/ui/`. Find in Files over those folders (see [[Code Editors]]) is how you find the code behind a screen. Search for some text you can see on screen, or its `LOC_` key.

Firaxis' Javascript is divided into two types, `ui` and `ui-next`, which are separate folders. `ui` is far more moddable, and you can use all the patterns below to inject your own code. `ui-next` is far less palatable, as it uses a Solid-JS approach that compiles down to code that isn't very readable, and it's harder to hook into. When a screen you want to change is in `ui-next`, replacing the whole file is often the only option, or weird mutableObservers or global object patching.

## A minimal UI mod
UI scripts are loaded with the `UIScripts` action. This is a complete mod that changes city banners:

```xml
<?xml version="1.0" encoding="utf-8"?>
<Mod id="production-on-city-banner-slothoth" version="1" xmlns="ModInfo">
	<Properties>
		<Name>See all Cities production</Name>
		<Description>Displays Production on City Banners</Description>
		<Authors>Slothoth</Authors>
		<Package>Mod</Package>
		<AffectsSavedGames>0</AffectsSavedGames>
	</Properties>
	<Dependencies>
		<Mod id="base-standard" title="LOC_MODULE_BASE_STANDARD_NAME"/>
	</Dependencies>
	<ActionCriteria>
		<Criteria id="always">
			<AlwaysMet/>
		</Criteria>
	</ActionCriteria>
	<ActionGroups>
		<ActionGroup id="ui-show-prod" scope="game" criteria="always">
			<Actions>
				<UIScripts>
					<Item>ui/change_banner.js</Item>
				</UIScripts>
			</Actions>
		</ActionGroup>
	</ActionGroups>
</Mod>
```

`AffectsSavedGames` set to 0 tells the game this mod is UI only, so players can turn it on or off without breaking their saves.

And ui/change_banner.js:
```js
import { CityBannerComponent } from '/base-standard/ui/city-banners/city-banners.js';

const originalSetCityInfo = CityBannerComponent.prototype.setCityInfo;

CityBannerComponent.prototype.setCityInfo = function (data) {
    originalSetCityInfo.call(this, data);
    this.Root.classList.toggle('city-banner--city', true);
    this.Root.classList.toggle('city-banner--city-other', false);
};
```

This is a **prototype patch**, a simple common pattern in Civ VII UI modding. We import the class behind the city banners, keep a copy of its `setCityInfo` function, and replace it with our own version that calls the original first, then does something extra. Every city banner, including ones created later, now runs our code. The extra bit here swaps the CSS classes so other players' cities are styled like your own, which is the style that shows production.

One thing that's really great about UI modding, is iterative development can be incredibly fast. With `UIFileWatcher 1` set in your [[AppOptions.txt#UI hot reload|AppOptions.txt]], the UI reloads anytime you save a file loaded with `UIScripts`. So you can modify your file mid-game, alt-tab back in, and see your changes live, and repeat.

## Choosing a pattern
There are a few ways to change an existing piece of UI. From least to most invasive:

1. **Decorators**, with `Controls.decorate`: extends a UI component.
2. **Prototype patching** (monkey patching): wrap a function on a class, like the example above. Works for almost anything in `ui` that is a class you can import.
3. **MutationObserver**: watch for elements appearing on screen and modify them. For UI built in ways you can't hook into, like a lot of `ui-next`.
4. **File replacement**: replace a whole base game file with your own copy. The last resort.

Patterns 2 and 3 are covered in detail in [[Advanced UI Patterns]].

## Decorators
Every UI component in Civ VII is registered with `Controls.define`, and Firaxis also lets you register a **decorator** for a component with `Controls.decorate`. A decorator is a small object that gets created alongside every instance of that component, and gets told when the component is attached to, or removed from, the screen. So you get a hook into the component's lifecycle without changing its code.

Here is one that adds a button to the sub-system dock, the row of buttons for Traditions, Resources, Great Works and so on:
```js
import ContextManager from '/core/ui/context-manager/context-manager.js';

class MyDockDecorator {
    constructor(component) {
        this.dock = component;   // the panel-sub-system-dock instance
    }

    beforeAttach() {}

    afterAttach() {
        this.dock.addButton({
            tooltip: 'My Cool Panel',
            modifierClass: 'my-cool-panel',
            callback: () => ContextManager.push('my-cool-panel', { singleton: true, createMouseGuard: true }),
            focusedAudio: 'data-audio-focus-small',
        });
    }

    beforeDetach() {}
    afterDetach() {}
}

Controls.decorate('panel-sub-system-dock', (component) => new MyDockDecorator(component));
```
The first argument is the component's name, the same as its HTML tag. `afterAttach` runs once the dock is on screen, and we use the dock's own `addButton` function, the same one Firaxis uses for its buttons. `ContextManager.push` opens a screen by its component name, here a panel your mod would define.

A gotcha: decorators only apply to components created **after** you register. Firaxis' own comment says so: "This will not construct a decorator for existing component instances". For HUD panels like the dock, registering from a `UIScripts` file has worked fine, but if you're decorating something that's already on screen by the time your script runs, the decorator won't apply to it and you'll need a different approach.

## File replacement
Sometimes nothing else works and you need to replace a whole base game file. You do this with `ImportFiles`, giving your copy the same path as the base game file, relative to its module:
```xml
<ImportFiles>
	<!-- replaces base-standard/ui-next/screens/commerce/commerce-screen.js -->
	<Item>ui-next/screens/commerce/commerce-screen.js</Item>
</ImportFiles>
```
Downsides of an importFiles JS approach:
- You need to check every time the game updates if the file you replaced has changes, and if so, update to accomadate those changes
- Only one mod can replace a given file, so if two mods did so, one would *win* and the other would have no effect

## UIScripts vs ImportFiles
- **UIScripts** run your file when the game UI loads. Use them for anything that needs to *do* something: patches, decorators, event listeners. They hot-reload when you save, if `UIFileWatcher` is on.
- **ImportFiles** make a file available at a path without running it. Use them for files that other files load: CSS, HTML, images, or Javascript modules that your UIScripts import. Also used for file replacement, as above. 

A common setup is one UIScript as the entry point, which imports the rest of your mod's Javascript, plus your CSS in ImportFiles.

%% TODO Example of defining a brand new panel with `Controls.define`, and opening it. %%
