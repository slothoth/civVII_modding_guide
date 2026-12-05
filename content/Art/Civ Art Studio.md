Civ Art Studio is a local web app for making Civ VII art packages. It lets you do various common things needed for a civ like:
- remapping existing assets to new Buildings, Improvements, Units and Wonders
- remapping textures to existing 3d assets, like new civ icon banners
- new 3d meshes, textures, materials, audio, terrain adjustments
- alter existing units/buildings/features/biomes etc, so you could make an existing unit look different, or create a new unit/building culture like Mongolian

 It runs on your own computer and opens in your browser.

# Installing
Download the `.exe` from the [Civ Art Tools thread on CivFanatics](https://forums.civfanatics.com/threads/civ-art-tools.704681/). It starts the app and opens a tab `http://127.0.0.1:8765` in your web browser.
It needs Civilization VII installed, as it reads the game's own packages to borrow art from and to look up asset names.
Mac is unsupported for now.

# Your first project
1. Open the **Projects** section. It tries to find your Civ VII install automatically. If it can't, point it at the game folder, the one that contains `Base` and `DLC`.
2. Create a project. Projects live in `Documents/CivVIIArt/<ProjectName>/` by default.
3. Work through the sections you need, then **Build & deploy**.

A project folder looks like this:
```
Documents/CivVIIArt/MyCivMod/
    civart.json                 everything you set up in the app
    project/                    the raw files you import
        textures/  meshes/  audio/  materials/
    built/
        DLC/MyCivMod/           >>> copy into <game install>/DLC/
        Mods/MyCivMod/          >>> copy into your Mods folder
```

# What each section does
| Section                | Usage                                                                                                                                                           |
|------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Projects               | Game path, project controls, external dependencies                                                                                                              |
| Buildings              | Bind a `ConstructibleType` to art, or reskin an existing building                                                                                               |
| Improvements / Wonders | Allows adding attachment sets copied from an existing asset                                                                                                     |
| Natural Landmarks      | Features, Natural Wonders, Resources, Terrain                                                                                                                   |
| Region Patterns        | Allows editing added region patterns, and variants based on criteria                                                                                            |
| Units                  | Reskin a unit by pointing its members at another unit's and adjusting all their attributes                                                                      |
| Unit Members           | Defining CHARs, which are rigged + animated models and their assignment to new members.                                                                         |
| Leaders                | Handles the legwork of setting up a leader in the diplomacy screen, assigning animations to the state names used by the game, and also linking audio if needed. |
| Bins                   | Lets you define new bins or modify existing ones. Bins control random variance in art and also criteria for different cultures                                  |
| Audio                  | Import Wwise `.wem` sound files                                                                                                                                 |
| 3D assets              | Import glTF models from Blender. Can also assign models to existing skeletons in the game                                                                       |
| UI textures            | Import BC7 DDS textures for use in UI like sprites.                                                                                                             |
| Materials              | Allows creating PBR Materials for 3d assets, importing Texture slots                                                                                            |
| Tint Colors            | A bit experimental, but determines tints that can be applied to assets. exampels include leader colors, and brown variants for clothes                          |
| Reuse a Asset          | Copy an existing asset and give it your own material                                                                                                            |
| Civ VI Import          | Covers the legwork for importing assets from civ VI development assets                                                                                          |
| Registration           | Lets you register certain things like unique quarters, urban scatter, plot effects or routes                                                                    |
| Asset browser          | Lets you search assets to see what other assets it uses.                                                                                                        |
| Build & deploy         | Builds the packages, validates them, and writes the `.modinfo`                                                                                                  |

# Building and deploying
**Build & deploy** produces the two folders in `built/`, named after where they go:
- `built/DLC/<ProjectName>/` goes into the **game install's** `DLC` folder.
- `built/Mods/<ProjectName>/` goes into your user **Mods** folder, the same one as your other mods.

# Troubleshooting
- **Art doesn't show up at all**: check the two built folders went to the right places, then look in ArtDef.log in the game's Logs folder.
- **Something renders as nothing, or plays silence**: re-open the project and check its section for warnings. The checks are there because each of these cases fails silently in game.

Here are some examples of making art:
- [Art Banners](https://forums.civfanatics.com/resources/example-3d-banner.32935/)
- [Unique Quarter](https://forums.civfanatics.com/resources/example-unique-quarter.33078/)
- [UI Textures](https://forums.civfanatics.com/resources/example-binary-ui-textures.33079/)
%% TODO: add screenshots %%
