This builds on [[User Interface Mod]], and goes into the two patterns you will use most when a decorator isn't enough: monkey patching, and MutationObservers.

# Monkey Patching
Monkey patching means replacing a function at runtime, without touching the file it was defined in. In Civ VII this almost always means patching a function on a class's **prototype**.

## Why the prototype?
In Javascript, functions defined in a class live on the class's prototype, which is shared by every instance of that class. When the game calls `banner.setCityInfo(data)`, Javascript looks for `setCityInfo` on the banner, doesn't find it, then looks on `CityBannerComponent.prototype` and uses that. So if you replace the function on the prototype, every instance uses your version, including ones created before your patch ran, and ones created after.

## The basic pattern
```js
import { SomePanel } from '/base-standard/ui/some/panel.js';

const originalMethod = SomePanel.prototype.someMethod;

SomePanel.prototype.someMethod = function (...args) {
    const result = originalMethod.apply(this, args);  // run Firaxis' version
    // ...your extra logic here...
    return result;
};
```
The key rules:
- **Keep a reference to the original**, and call it. This means you only add behaviour rather than rewriting it, and you are far less likely to break any new content Firaxis adds.
- **Use `function`, not an arrow function.** Arrow functions don't get their own `this`, so `this` wouldn't be the panel.
- **Call the original with `.call(this, ...)` or `.apply(this, args)`**, so it runs with the right `this`. Calling `originalMethod(args)` directly will break the moment the original touches `this`.
- **Pass through arguments and the return value.** Using `...args` and returning `result` means you don't break callers.

## Before, after, or instead
Where you call the original decides what you can do:
```js
// After: let Firaxis build things, then adjust them
SomePanel.prototype.render = function (...args) {
    const result = originalRender.apply(this, args);
    this.Root.querySelector('.some-title')?.classList.add('my-mod-highlight');
    return result;
};

// Before: change the inputs, or stop it running
SomePanel.prototype.onItemSelected = function (item, ...rest) {
    if (item?.type === 'SOMETHING_I_HANDLE') {
        handleItMyself(item);
        return;                  // skip Firaxis' version entirely
    }
    return originalOnItemSelected.call(this, item, ...rest);
};
```
Skipping the original should be rare.

## Finding what to patch
1. Use the [[DevTools Setup|Devtools]] element picker to find the element on screen, and its tag name, like `city-banner`.
2. Find in Files for `Controls.define("city-banner"` in the base game's Javascript. The class passed to it is the class you want.
3. Check the file **exports** that class, near the bottom, like `export { CityBannerComponent };`. If it isn't exported, you can't import it, and need a different approach, like a decorator or MutationObserver.
4. Read the class, and find the method that runs at the moment you care about.

## Patching shared objects
Not everything is a class. Many managers and models are exported as a single object, and you patch them the same way, just without `.prototype`:
```js
import DiplomacyManager from '/base-standard/ui/diplomacy/diplomacy-manager.js';

const originalFn = DiplomacyManager.someFunction;
DiplomacyManager.someFunction = function (...args) {
    const result = originalFn.apply(this, args);
    // ...
    return result;
};
```
Only things that are exported can be patched this way. Variables declared inside a file but not exported are out of reach.

## Playing nicely with other mods
Because each patch keeps and calls whatever was there before, two mods patching the same function both work: the second wraps the first, which wraps Firaxis'. That chain breaks if any mod **doesn't** call the original, so always call it unless you really mean to replace the behaviour.

If your script could run more than once, guard against wrapping your own patch twice:
```js
if (!SomePanel.prototype.someMethod.__myModPatched) {
    const original = SomePanel.prototype.someMethod;
    SomePanel.prototype.someMethod = function (...args) {
        const result = original.apply(this, args);
        // ...
        return result;
    };
    SomePanel.prototype.someMethod.__myModPatched = true;
}
```

# MutationObserver
Sometimes there's no class you can import, the element is built somewhere you can't reach, or the screen is in `ui-next`. In those cases you can watch the page itself, and react when the elements you care about appear. That's what a MutationObserver does: it's a standard browser feature that calls your function whenever elements are added, removed or changed.

## The basic pattern
```js
function inject(el) {
    if (el.__myModInjected) return;   // don't add our stuff twice
    el.__myModInjected = true;

    const label = document.createElement('div');
    label.classList.add('my-mod-label');
    label.textContent = 'Hello from my mod';
    el.appendChild(label);
}

new MutationObserver((mutations) => {
    for (const m of mutations) {
        for (const node of m.addedNodes) {
            if (node.nodeType !== Node.ELEMENT_NODE) continue;
            if (node.matches?.('.target-class')) inject(node);
            node.querySelectorAll?.('.target-class').forEach(inject);
        }
    }
}).observe(document.documentElement, { subtree: true, childList: true });
```
What's going on:
- `observe(document.documentElement, { subtree: true, childList: true })` watches the whole page for elements being added or removed, anywhere.
- Each time, we get a list of **mutations**, and each has the **addedNodes**.
- An added node might be the element we want, or it might be a container with our element somewhere inside, so we check both the node itself and its descendants with `querySelectorAll`.
- The `__myModInjected` flag stops us adding our label twice, since the same element can show up in more than one mutation.

## Keep it cheap
Watching the whole page means your callback runs a **lot**, every time anything on screen changes. So:
- Do as little as possible in the callback itself. Checking a class name is fine. Building UI or reading game data for every mutation is not.
- If you need to do something heavier, batch it by, scheduing a one scan for the next frame:
```js
let scanScheduled = false;
function scheduleScan() {
    if (scanScheduled) return;
    scanScheduled = true;
    requestAnimationFrame(() => {
        scanScheduled = false;
        document.querySelectorAll('.target-class').forEach(inject);
    });
}

new MutationObserver((mutations) => {
    if (mutations.some(m => m.addedNodes.length > 0)) scheduleScan();
}).observe(document.documentElement, { subtree: true, childList: true });
```
- If you know which container your element appears in, observe that instead of the whole page, once it exists.
- If you only need to act once, call `observer.disconnect()` when you're done.

## Gotchas
- **The game may rebuild elements.** Many screens throw away their elements and recreate them when they refresh, which removes anything you added. That's fine with the patterns above, since the new elements show up as added nodes and get injected again. But it means you can't store state on the elements and expect it to last.
- **Your changes can be overwritten.** If Firaxis' code sets an element's text or classes after you've changed them, theirs wins. If you see your change flash and disappear, that's usually why, and a prototype patch on the code doing the update is the better fix.
- **Prefer a patch when you can.** A MutationObserver reacts after the fact, so it's always one step behind the game's own code. If there's a class you can patch, that's more reliable.

# Patching global objects:
A real last resort, and ideally not what you do. In this case, it would be taking some existing function that you can call on, like WorldUI, and patching that
so that everytime its used, it instead uses your thing. Used in stuff like Leader-Model-Remapper, because god is the diplomacy screen squiggly.