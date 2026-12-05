Visual Remaps lets one Type look like another existing Type. It currently only works for Units, and only the human players.
There are building remaps, but it only works on the palace.
It shows up for the player as checkboxes in the game's options.
# Table Columns
- **ID**: a unique name
- **DisplayName**: the text for its checkbox in the options menu.
- **Kind**: what sort of thing is being remapped: `UNIT`, `BUILDING`, or `ART_BIN` have been seen, only UNIT really works.
- **From**: the thing whose visuals you are replacing.
- **To**: the visuals of the unit to use instead.

# Limitations
- **The player has to turn them on in the main menu.** Each remap appears as a checkbox under Options → Game → Extras, and it can't be changed while in a game.

# Adding your own
Uses the UpdateVisualRemaps action.
```xml
<ActionGroups>
	<ActionGroup id="my-remaps-game" scope="game" criteria="always">
		<Actions>
			<UpdateVisualRemaps>
				<Item>data/visual-remaps.xml</Item>
			</UpdateVisualRemaps>
            <UpdateText>
				<Item>text/remap-names.xml</Item>
			</UpdateText>
		</Actions>
	</ActionGroup>
	<ActionGroup id="my-remaps-shell" scope="shell" criteria="always">
		<Actions>
			<UpdateVisualRemaps>
				<Item>data/visual-remaps.xml</Item>
			</UpdateVisualRemaps>
			<UpdateText>
				<Item>text/remap-names.xml</Item>
			</UpdateText>
		</Actions>
	</ActionGroup>
</ActionGroups>
```

And the remap file itself, here swapping your Warriors to look like a different existing unit:
```xml
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Database>
  <VisualRemaps>
    <Row>
      <ID>REMAP_MY_WARRIOR</ID>
      <DisplayName>LOC_REMAP_MY_WARRIOR</DisplayName>
      <Kind>UNIT</Kind>
      <From>UNIT_WARRIOR</From>
      <To>UNIT_SLINGER</To>
    </Row>
  </VisualRemaps>
</Database>
```
`To` can be any regular unit, n With this remap on, your Warriors look exactly like Slingers in game (other players' Warriors still look like Warriors).
