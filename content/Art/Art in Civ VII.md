Art is not very easy to do in this game.
# What you can do without tools
Not everything needs an art tool:
- **Reuse existing visuals with [[Visual Remaps]]**: can make one unit look like another, but only applies to the human player.
- **2D images**: [[Icons]], UI images and backgrounds can be imported as ordinary files with `ImportFiles`, and registered as icons with `UpdateIcons`. 

the harder stuff is follows:
There is ways via binary library packages to add art, and i will list all of 
the types of art that NEED that:
- any audio or sound, 
- sprite icons (like those that display in a layer on the map), 
- any 3d model,
- any animation.
- any 3d texture
- any VFX

Some even impact just trying to get anything to display:
- custom buildings show a blank space in the district
- Custom Wonders show the Pyramids variant
- custom improvements are blank

Icons are doable without it.
There are ways in which the game does let you use icons, but there are other UI files where they strip out any prefix and
add the `blp:` prefix, making it look in the binary library packages, where your art wont be, which requires supplementary mods to
fix like my mod A mod I made [Custom Civ Art Fixes](https://steamcommunity.com/sharedfiles/filedetails/?id=3735898897). 


There have been some workarounds for the difficulty of adding new art. [Leader Model Remapper](https://steamcommunity.com/workshop/filedetails/?id=3664246311) allows a modder to reuse existing models as leader animations, like great people,
or provide video webM's (without sound) or even just flat images or image sequences to show leaders in diplomacy screens or selection.

[Custom Civ Art Fixes](https://steamcommunity.com/sharedfiles/filedetails/?id=3735898897) as mentioned earlier, also solves the problems of constructibles not showing with its Improvement remapper.
It allows you to use existing models placed on the map controlled by the UI behind the scenes, as a facsimile of the real thing.
However, it cannot handle randomness or terrain alteration, like how potkops build earthen structures, or clay pits chunk out terrain.

A tool that does let you package binary library files, is the [[Civ Art Studio]] webapp that I also made. It does let you do many of these things:
- assign existing 3d assets to things like custom buildings/improvements/wonders/units
- add new custom SFX
- add new 3d models and animations
- reuse existing animations on the 3d models
- apply a new texture to a 3d model
- add new UI textures for use with sprites

The downside of this system, is that due to an oversight by Firaxis, currently no art files can be loaded in the folders the game looks for, for mods.
So as a result, these mods need to have a special folder inside your game install, under DLC.
Another caveat of this system is that no art can be pulled out for reference. I dont want people flogging all the effort Firaxis put into George Washington to have him appear in a mobile game.

Anything else, like giving a new unit or building its own look for everyone, needs an art package.

# How Civ VII art works
- The game's art ships as `.blp` package files, inside each module and DLC in the game install. They hold the meshes, textures, materials, animations, and the definitions that tie them to gameplay types like `UNIT_WARRIOR` or `BUILDING_GRANARY`.
- Some textures inside them are Oodle-compressed, so even reading them needs the Oodle library, which is like a freely available compression thing
- Mods add art with the `UpdateArt` action in the .modinfo. The `<Item>` names an art project, not a file/modinfo:
```xml
<UpdateArt>
	<Item>MyCivMod</Item>
</UpdateArt>
```
- **As before, art packages themselves have to be in the game install's `DLC` folder.** The game does not look for art packages in your user Mods folder, so civ art studio divides a mod into  the usual mod folder in Mods, and an art folder in the game install's DLC folder. Art errors only show with lines like `No Packages found for project` in ArtDef.log.
- On Mac, the game install's DLC folder is inside the app: `CivilizationVII.app/Contents/Resources/DLC/`.
