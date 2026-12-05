Javascript is widely used in web browsers. To that end, you can inspect a web browser to see which parts are powered by what, and the raw HTML it's using. We can do a similar thing with Civilization, as its UI runs on Coherent GameFace, which comes with a Chrome Devtools style debugger. It gives you an element picker to see what any part of the screen is, a live view of the HTML and CSS, a nicer Javascript console, more detailed errors, and lots of niceties. Here's how to set it up:

1. Open your AppOptions.txt file, see [[AppOptions.txt]] for where it lives.
2. Find this line, under `[Debug]`:
```
;UI Remote Debugger, 0 = Disabled, 1 = Enabled
;UIDebugger 1
```
3. Remove the semicolon at the start of `UIDebugger 1`, so it's switched on:
```
UIDebugger 1
```
4. Launch the game.
5. In Google Chrome, go to `http://localhost:9444`. Firaxis say it's buggy in other browsers, so stick to Chrome. You should see a list of pages, pick the one for the game's UI, and you get the Devtools.

## What it's good for
- **Element picker**: click the arrow icon at the top left of the Devtools, then click anything in the game. It shows you that element's HTML tag, classes and styles. The tag name, like `city-banner`, is what you Find in Files for to locate the code behind it, see [[Advanced UI Patterns#Finding what to patch]].
- **Live CSS editing**: change styles in the panel on the right and see the result in game immediately. Great for working out what your mod's CSS should be before writing it.
- **Console**: run Javascript in the UI context, with autocomplete for objects. Useful for testing lines one at a time before putting them in your mod.
