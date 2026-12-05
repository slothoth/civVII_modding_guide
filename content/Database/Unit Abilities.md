Unit abilities are a bit of a pain to set up, so here is a quick explainer. Abilities encompass all kinds of passives as well as actives, so the Hul'che being able to shoot through Vegetated tiles is an ability, as is the Stone Trap active of the Jaguar unit.

Abilities can be divided into permanent, and transient ones. For example, the Marine has the Amphibious ability at all times, so can embark and disembark without penalty, whereas a unit in the commander radius of a Commander with the Amphibious promotion will only have that ability while inside the commander radius, losing it and gaining it as it moves in and out.

First lets look at a permanent ability, Medjay getting bonus strength when in friendly territory, and more when stationed in a city:

```xml
<?xml version="1.0" encoding="utf-8"?>  
<Database>  
    <Types>
		<Row Type="ABILITY_MEDJAY" Kind="KIND_ABILITY"/>
	</Types>
	<UnitAbilities>
		<Row UnitAbilityType="ABILITY_MEDJAY" Name="LOC_ABILITY_MEDJAY_NAME" Description="LOC_ABILITY_MEDJAY_DESCRIPTION"/>
	</UnitAbilities>
	<UnitAbilityModifiers>
		<Row UnitAbilityType="ABILITY_MEDJAY" ModifierId="MEDJAY_MOD_COMBAT_FRIENDLY_TERRITORY"/>  
		<Row UnitAbilityType="ABILITY_MEDJAY" ModifierId="MEDJAY_MOD_COMBAT_URBAN_PLOT"/>
	</UnitAbilityModifiers>

	<Tags>  
	    <Row Tag="UNIT_CLASS_MEDJAY" Category="UNIT_CLASS"/>
	</Tags>
	<TypeTags>
		<Row Type="UNIT_MEDJAY" Tag="UNIT_CLASS_MEDJAY"/>
		<Row Type="UNIT_MEDJAY_2" Tag="UNIT_CLASS_MEDJAY"/>
		<Row Type="UNIT_MEDJAY_3" Tag="UNIT_CLASS_MEDJAY"/>
	</TypeTags>
	<UnitClass_Abilities>
		<Row UnitAbilityType="ABILITY_MEDJAY" UnitClassType="UNIT_CLASS_MEDJAY"/>
	</UnitClass_Abilities>
</Database>
```

> [!spoiler]- SQL Version
> ```sql
> INSERT INTO Types(Type, Kind) VALUES
> ('ABILITY_MEDJAY', 'KIND_ABILITY');
>
> INSERT INTO UnitClass_Abilities(UnitAbilityType, UnitClassType) VALUES
> ('ABILITY_MEDJAY', 'UNIT_CLASS_MEDJAY');
>
> INSERT INTO UnitAbilities(UnitAbilityType, Name, Description) VALUES
> ('ABILITY_MEDJAY', 'LOC_ABILITY_MEDJAY_NAME', 'LOC_ABILITY_MEDJAY_DESCRIPTION');
>
> INSERT INTO UnitAbilityModifiers(UnitAbilityType, ModifierId) VALUES
> ('ABILITY_MEDJAY', 'MEDJAY_MOD_COMBAT_FRIENDLY_TERRITORY'),
> ('ABILITY_MEDJAY', 'MEDJAY_MOD_COMBAT_URBAN_PLOT');
>
> INSERT INTO Tags(Tag, Category) VALUES
> ('UNIT_CLASS_MEDJAY', 'UNIT_CLASS');
>
> INSERT INTO TypeTags(Type, Tag) VALUES
> ('UNIT_MEDJAY', 'UNIT_CLASS_MEDJAY'),
> ('UNIT_MEDJAY_2', 'UNIT_CLASS_MEDJAY'),
> ('UNIT_MEDJAY_3', 'UNIT_CLASS_MEDJAY');
> ```

First, an Ability is defined in *UnitAbilities*. That row might seem to do nothing, but its defaults of *Inactive* as 0, and *Permanent* as 1 mean this ability is inherent. We then attach a Modifier to that Ability in *UnitAbilityModifiers*. Then we associate the Ability and the Unit through the TypeTags system. We define a tag of category **UNIT_CLASS**, then we associate the Unit with that Tag using `TypeTags`, and associate the Ability with the Tag using `UnitClass_Abilities`.

Now lets look at a dynamically allocated ability, Amina's +5 Combat Strength for land units on Desert and Plains. This one is a nice example as it goes through two abilities:

1. Amina's Trait has a modifier that gives **every** unit she owns the first ability, `ABILITY_AMINA_CHECK_FOR_BIOME`.
2. That ability carries a modifier that checks the unit's tile, and if it's a land unit on Desert or Plains, switches on the second ability, `ABILITY_AMINA_BIOME_COMBAT_STRENGTH`.
3. The second ability carries the +5 Combat Strength.

Both abilities are defined with `Inactive="true"`, meaning they start off and only apply while a modifier is switching them on:
```xml
<Types>
	<Row Type="ABILITY_AMINA_CHECK_FOR_BIOME" Kind="KIND_ABILITY"/>
	<Row Type="ABILITY_AMINA_BIOME_COMBAT_STRENGTH" Kind="KIND_ABILITY"/>
</Types>
<UnitAbilities>
	<Row UnitAbilityType="ABILITY_AMINA_CHECK_FOR_BIOME" Inactive="true" Name="LOC_TRAIT_LEADER_AMINA_ABILITY_NAME" Description="LOC_ABILITY_AMINA_DESERT_MELEE_DESCRIPTION"/>
	<Row UnitAbilityType="ABILITY_AMINA_BIOME_COMBAT_STRENGTH" Inactive="true" Name="LOC_TRAIT_LEADER_AMINA_ABILITY_NAME" Description="LOC_ABILITY_AMINA_DESERT_MELEE_DESCRIPTION"/>
</UnitAbilities>
<UnitAbilityModifiers>
	<Row UnitAbilityType="ABILITY_AMINA_CHECK_FOR_BIOME" ModifierId="AMINA_MOD_CHECK_FOR_BIOME"/>
	<Row UnitAbilityType="ABILITY_AMINA_BIOME_COMBAT_STRENGTH" ModifierId="AMINA_MOD_ADJUST_UNIT_COMBAT_STRENGTH_MODIFIER"/>
</UnitAbilityModifiers>
<TraitModifiers>
	<Row TraitType="TRAIT_LEADER_AMINA_ABILITY" ModifierId="AMINA_LEAD_MOD_CHECK_FOR_BIOME"/>
</TraitModifiers>
```

And the three modifiers:
```xml
<?xml version="1.0" encoding="utf-8"?>
<GameEffects xmlns="GameEffects">
	<!-- 1. On the Trait: give all of Amina's units the checking ability -->
	<Modifier id="AMINA_LEAD_MOD_CHECK_FOR_BIOME" collection="COLLECTION_PLAYER_UNITS" effect="EFFECT_UNIT_ADJUST_ABILITY">
		<Argument name="AbilityType">ABILITY_AMINA_CHECK_FOR_BIOME</Argument>
	</Modifier>

	<!-- 2. On the checking ability: switch on the strength ability for land units on Desert or Plains -->
	<Modifier id="AMINA_MOD_CHECK_FOR_BIOME" collection="COLLECTION_OWNER" effect="EFFECT_UNIT_ADJUST_ABILITY">
		<SubjectRequirements>
			<Requirement type="REQUIREMENT_PLOT_BIOME_TYPE_MATCHES">
				<Argument name="BiomeType">BIOME_DESERT, BIOME_PLAINS</Argument>
			</Requirement>
			<Requirement type="REQUIREMENT_UNIT_DOMAIN_MATCHES">
				<Argument name="UnitDomain">DOMAIN_LAND</Argument>
			</Requirement>
		</SubjectRequirements>
		<Argument name="AbilityType">ABILITY_AMINA_BIOME_COMBAT_STRENGTH</Argument>
	</Modifier>

	<!-- 3. On the strength ability: the actual combat bonus -->
	<Modifier id="AMINA_MOD_ADJUST_UNIT_COMBAT_STRENGTH_MODIFIER" collection="COLLECTION_UNIT_COMBAT" effect="EFFECT_ADJUST_UNIT_STRENGTH_MODIFIER">
		<Argument name="Amount">5</Argument>
		<String context="Preview">LOC_ABILITY_AMINA_COMBAT_PREVIEW</String>
	</Modifier>
</GameEffects>
```
Notice the second modifier uses `COLLECTION_OWNER`. Because it is attached to an ability, its owner is the unit that has the ability, so it is checking that unit's own tile. As the unit moves on and off Desert and Plains, the requirements flip, and the strength ability switches on and off with them. Also notice the `BiomeType` argument takes a comma separated list, which saves writing two requirements in a TEST_ANY.

There are also ChargedAbilities, but they are sort of weird, and the actions that they allow are hardcoded. For example, the Jaguar stone trap:
```xml
<Types>
	<Row Type="ABILITY_STONE_TRAP" Kind="KIND_ABILITY"/>
</Types>

<UnitAbilityModifiers>
	<Row UnitAbilityType="ABILITY_STONE_TRAP" ModifierId="JAGUAR_SLAYER_MOD_GRANT_ABILITY_CHARGE"/>
</UnitAbilityModifiers>

<UnitAbilities>
	<Row UnitAbilityType="ABILITY_STONE_TRAP" Name="LOC_ABILITY_STONE_TRAP_NAME" Description="LOC_ABILITY_STONE_TRAP_DESCRIPTION"/>
</UnitAbilities>

<ChargedUnitAbilities>  
    <Row UnitAbilityType="CHARGED_ABILITY_STONE_TRAP" RechargeTurns="5"/>  
</ChargedUnitAbilities>

```
 Theres nothing that actually connects the name `CHARGED_ABILITY_STONE_TRAP` to `ABILITY_STONE_TRAP` or to `UNITCOMMAND_STONE_TRAP`, its justs the name. So the only way you could have a unit with the stone trap active is to have them share ABILITY_STONE_TRAP. This means that you couldnt have one in the same age as the Jaguar warrior that had a stone trap with a shorter recharge time, since its shared.

```xml
<?xml version="1.0" encoding="utf-8"?>  
<GameEffects xmlns="GameEffects">
	<Modifier id="JAGUAR_SLAYER_MOD_GRANT_ABILITY_CHARGE" collection="COLLECTION_OWNER" effect="EFFECT_GRANT_UNIT_ABILITY_CHARGE" permanent="true">  
	    <Argument name="ChargedAbilityType">CHARGED_ABILITY_STONE_TRAP</Argument>  
	    <Argument name="Amount">1</Argument>  
	</Modifier>
</GameEffects>
```