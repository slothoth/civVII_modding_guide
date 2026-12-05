This section will detail how to implement icons for custom art. It will cover both the format of your icon export and also how to hook things up in game.

# Getting Icons into the game
You can get art into the game by the ImportFiles action in your modinfo. Here is an example for a leader:

```xml
<ActionGroup id="game-mansa-musa-icons" scope="game" criteria="always" LoadOrder="500">
      <Actions>
        <UpdateIcons>
          <Item>data/icons/leader-icons.xml</Item>
        </UpdateIcons>
        <ImportFiles>
          <Item>icons/musa_neutral_hex.png</Item>
          <Item>icons/musa_neutral_hex</Item>
          <Item>icons/musa_neutral_hex_128.png</Item>
          <Item>icons/musa_neutral_hex_128</Item>
          <Item>icons/musa_neutral_hex_64.png</Item>
          <Item>icons/musa_neutral_hex_64</Item>
          <Item>icons/musa_happy_hex_128.png</Item>
          <Item>icons/musa_happy_hex_128</Item>
          <Item>icons/musa_unhappy_hex_128.png</Item>
          <Item>icons/musa_unhappy_hex_128</Item>
        </ImportFiles>
      </Actions>
    </ActionGroup>
```
And you then assign those icons by updating the Icon database, using the UpdateIcons action. That file, leader-icons.xml, looks like this:
```xml
<?xml version="1.0" encoding="utf-8"?>
<Database>
	<IconDefinitions>
		<!-- Hex portrait icons -->
		<Row ID="LEADER_MANSA_MUSA" Path="fs://game/mansa-musa/icons/musa_neutral_hex" IconSize="256"/>
		<Row ID="LEADER_MANSA_MUSA" Path="fs://game/mansa-musa/icons/musa_neutral_hex_128" IconSize="128"/>
		<Row ID="LEADER_MANSA_MUSA" Path="fs://game/mansa-musa/icons/musa_neutral_hex_64" IconSize="64"/>
        <!-- emotions -->
        <Row ID="LEADER_MANSA_MUSA" Path="fs://game/mansa-musa/icons/musa_happy_hex_128" IconSize="128" Context="LEADER_HAPPY"/>
        <Row ID="LEADER_MANSA_MUSA" Path="fs://game/mansa-musa/icons/musa_unhappy_hex_128" IconSize="128" Context="LEADER_ANGRY"/>
	</IconDefinitions>
</Database>
```

You may notice some oddities in that. Why is there seemingly two copies of each file? What do the columns mean in that
IconDefinitions? Well for the latter, the IconDefinitions table accepts unique pairs of ID, IconSize and Context. ID is what the icon is named,
and how it gets called upon. Path refers to how to find the icon, in this case, looking for the mod files we imported, and IconSize is rather obvious.

Context is a little odder, but you can think of it as like variants of an icon. In this case, the relationship variants where leaders look angry or happy to see you, based on your relationship with them.

And why is there two copies of each file in ImportFiles? And what is the filetype of the one that has no extension? Its rather odd, but the game seems to clip off the extension names when icons are called upon, sometimes.
As a result, we make a copy of our original icon, thats identical, but renamed without the .png.

# Format
A subset of icons, like civilization icons and unit icons are of variable size, and need some additional work to make them look good at different resolutions.
While you can provide your icons as simple .PNGs, in cases of variable icon size does not lead to nice looking art. When the icon is shrunk down it will have artifacting, and will often look "crispy".

Compare the left PNG version to the right DDS in this image, you can see how much smoother the right is:

![img.png](png_vs_dds.png)

The solution to this is to export your icons in the .DDS format. DDS is optimised for games, and has various compression approaches.
Photoshop or GIMP (at least Version 3) can do DDS exports in the way needed, and GIMP is free, if clunky, so I will detail both.

## Photoshop
From Leugi (I do not own Photoshop to check)
Seems like these dds properties help deal with the "transparency gets pixelated when scaled" issue:
8.8.8.8 RGBA 24bpp unsigned
Generate Mipmaps
Filter Type: Kaiser
Premultiplied Alpha
If you can set up a minimum mipmap size 20px works nicely, also if you can set up a Sharpen Soft filter. Depends on the dds exporter.


## GIMP
For GIMP, its:
- No Compression
- ABGR8 Format
- Generate MipMaps with Filter=Kaiser
Heres an example of it in action.
![img.png](dds_GIMP_export.png)

And you just import those files as you would do for png:

```xml
<?xml version="1.0" encoding="utf-8"?>
<Database>
	<IconDefinitions>
        <Row ID="ICON_CIVILIZATION_PB_GRAN_COLOMBIA" Path="fs://game/pb-gran-colombia/Art/civ_sym_pb_gran_colombia.dds" IconSize="256"/>
		<Row ID="CIVILIZATION_PB_GRAN_COLOMBIA" Path="fs://game/pb-gran-colombia/Art/civ_sym_pb_gran_colombia.dds" IconSize="256"/>
		<Row ID="IMPROVEMENT_PB_QUINTA" Path="fs://game/pb-gran-colombia/Art/improvement_pb_quinta.png" IconSize="256"/>
		<Row ID="UNIT_PB_LLANERO" Path="fs://game/pb-gran-colombia/Art/unitflag_pb_llanero.dds" IconSize="256"/>
	</IconDefinitions>
</Database>
```

# Warning
There are places where the game does a lot of string chopping to get an icon name, like in the Commerce screen,
it will see the resource RESOURCE_IRON, and then go chop off the prefix down to _IRON then add a prefix "rsc" and lowercase it.
Now "rsc_iron" would actually be fine, but they ALSO tend to add another prefix "blp:" which makes the game only look
in the binary library files for it. A mod I made [Custom Civ Art Fixes](https://steamcommunity.com/sharedfiles/filedetails/?id=3735898897) solves this problem in many places, removing that blp prefix.


