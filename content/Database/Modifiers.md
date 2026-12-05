In earlier sections we covered how you can change the yields on a building, the Monument. But what if you wanted the Monument to only grant extra yields if you were a certain civ, or under other conditions, not just all the time, in other words, dynamically. In that case, you don't want to edit the yields directly, you want to use a Modifier. Modifiers are a system that are implemented in the Database using SQL, but are used more like coding blocks by the game engine.
# Modifiers
You can think of a modifier as a little program that the game uses to grant additional effects. Modifiers always consist of:
- an owner that the modifier attaches to, like a specific leader
- A group of all the things the modifier should affect, known as a Collection (this could be the player's cities, or their units, or each tile). This can also be referred to as the Subject of the Modifier.
- An Effect that the modifier causes, like granting Science yield to a city.
The modifier will then iterate over each item in the collection, granting the Effect to the item. There are other toggles and switches you can adjust for more complicated behaviour, which we will get to later.

## Simple Example

Lets do an example using that science yield. We are going to make it so the leader Augustus gets +2 Science in each of his cities.

To do this, we need entries in 5 tables. I'll just briefly list what we need, and then I'll explain how I learnt what to put and where.
*DynamicModifiers* is where you define the collection, and effect of a ModifierType. A ModifierType is just a combination of an Effect and Collection. We then need to use that ModifierType to make an instance of a Modifier in the *Modifiers* table. We also need to define the ModifierType in the Types table:

```sql
INSERT INTO DynamicModifiers(ModifierType, CollectionType, EffectType) VALUES
('MOD_AUGUSTUS_YIELD_CITIES_TYPE', 'COLLECTION_PLAYER_CITIES', 'EFFECT_CITY_ADJUST_YIELD');

INSERT INTO Types(Type, Kind) VALUES
('MOD_AUGUSTUS_YIELD_CITIES_TYPE', 'KIND_MODIFIER');

INSERT INTO Modifiers(ModifierId, ModifierType) VALUES
('TEST_MODIFIER_AUGUSTUS_YIELD_CITIES', 'MOD_AUGUSTUS_YIELD_CITIES_TYPE');
```

Now we need to specify some values we can customise for this effect. Since this effect can grant any yield, and any amount, we need to specify those values:

```sql
INSERT INTO ModifierArguments(ModifierId, Name, Value) VALUES
('TEST_MODIFIER_AUGUSTUS_YIELD_CITIES', 'YieldType', 'YIELD_SCIENCE'),
('TEST_MODIFIER_AUGUSTUS_YIELD_CITIES', 'Amount', '2');
```

Lastly, we need to attach the modifier to somewhere, in this case, a Trait, which is something that is given to any player who is playing Augustus:
```sql
INSERT INTO TraitModifiers(TraitType, ModifierId) VALUES
('TRAIT_LEADER_AUGUSTUS_ABILITY', 'TEST_MODIFIER_AUGUSTUS_YIELD_CITIES');
```

Civ VII also has its own XML format for modifiers, called GameEffects, which does the first three steps in one go. It writes the *DynamicModifiers*, *Types*, *Modifiers* and *ModifierArguments* rows for you, naming the ModifierType after the id with `_TYPE` on the end. 
```xml
<?xml version="1.0" encoding="utf-8"?>
<GameEffects xmlns="GameEffects">
	<Modifier id="TEST_MODIFIER_AUGUSTUS_YIELD_CITIES" collection="COLLECTION_PLAYER_CITIES" effect="EFFECT_CITY_ADJUST_YIELD">
		<Argument name="YieldType">YIELD_SCIENCE</Argument>
		<Argument name="Amount">2</Argument>
	</Modifier>
</GameEffects>
```
You still attach it with the TraitModifiers row. See [[XML->SQL]] for exactly what the GameEffects format turns into.

How did I know what values to use? First off, I searched the database copy for any *DynamicModifiers* entry with an EffectType containing CITY and YIELD. Just by reading the names of the effects, I was able to see that '**EFFECT_CITY_ADJUST_YIELD**' would be the one I wanted. To double check, I then looked for a Modifier that used it with no requirements, and found '**MEXICO_MURALISMO_I_HAPPINESS**', attached to the Tradition Muralismo I, with the arguments YieldType = YIELD_HAPPINESS and Amount = 2. Exactly the shape I needed.

I know that the Tradition attachment point is the same type of owner as the Trait attachment point, the Player, from my handy index ([[Modifier Attachment Points]]), so this is suitable. Now you will notice the table ModifierArguments specifies certain name:value pairs for the modifier. These are often very different depending on which Effect is used, so its important I use the right ones. I happen to have a handy index of all the used arguments for every EffectType, so I can look up [[Effect Index#EFFECT_CITY_ADJUST_YIELD|EFFECT_CITY_ADJUST_YIELD]] and see that this Effect needs two entries, one specifying the type of yield, in this case YIELD_SCIENCE, and the amount of yield to give, in this case 2. Note that some EffectTypes have default values, so you can skip adding some Arguments.

Lastly, how did I know which Trait Augustus had? Traits are attached to leaders in the *LeaderTraits* table, so we can find rows with **LEADER_AUGUSTUS**. He has a few, including attribute and victory traits that every leader gets, but **TRAIT_LEADER_AUGUSTUS_ABILITY** is the one for his unique ability. Leaders keep their Traits across all three ages, so this modifier will work in every age, unlike something attached to a Civilization, which changes each age.

One thing you can do is reuse existing ModifierTypes defined by Firaxis, if they have the collection and effectType you want. There are some pitfalls with that however. A ModifierType defined in a DLC means your mod would need that DLC, and one defined in an age module only exists in that age's database. Personally I just make my own DynamicModifiers entry.

## Requirement Example
Sometimes you want more complicated behaviour. Lets say we want it so Augustus only gets that +2 Science if the city has a Granary and the city is on Plains. This is where Requirements come in. We can specify a Requirement that checks if the city has a Granary, and another that checks if the city is on Plains.
First we make an entry on the Requirements table.

```sql
INSERT INTO Requirements(RequirementId, RequirementType) VALUES
('REQUIREMENT_CITY_HAS_GRANARY', 'REQUIREMENT_CITY_HAS_BUILDING');

INSERT INTO RequirementArguments(RequirementId, Name, Value) VALUES
('REQUIREMENT_CITY_HAS_GRANARY', 'BuildingType', 'BUILDING_GRANARY');

INSERT INTO Requirements(RequirementId, RequirementType) VALUES
('REQUIREMENT_CITY_ON_PLAINS', 'REQUIREMENT_PLOT_BIOME_TYPE_MATCHES');

INSERT INTO RequirementArguments(RequirementId, Name, Value) VALUES
('REQUIREMENT_CITY_ON_PLAINS', 'BiomeType', 'BIOME_PLAINS');
```

Note that in Civ VII, Plains is a Biome, not a Terrain. Terrain is just the shape of the land, like `TERRAIN_FLAT` or `TERRAIN_HILL`, and the Biome is the climate on top, like `BIOME_PLAINS` or `BIOME_TUNDRA`.

You can see this follows a similar style to the *Modifiers* and *ModifierArguments* table. There are some differences however. RequirementTypes don't need a definition in a table like DynamicModifiers, they are predefined, like EffectTypes.

Ok, now we need to take these requirements, and package them onto the Modifier we made earlier.

```sql
INSERT INTO RequirementSets(RequirementSetId, RequirementSetType) VALUES
('CITY_HAS_GRANARY_AND_PLAINS_REQS', 'REQUIREMENTSET_TEST_ALL');

INSERT INTO RequirementSetRequirements(RequirementSetId, RequirementId) VALUES
('CITY_HAS_GRANARY_AND_PLAINS_REQS', 'REQUIREMENT_CITY_HAS_GRANARY'),
('CITY_HAS_GRANARY_AND_PLAINS_REQS', 'REQUIREMENT_CITY_ON_PLAINS');

INSERT INTO Modifiers(ModifierId, ModifierType, SubjectRequirementSetId) VALUES
('TEST_MODIFIER_AUGUSTUS_YIELD_CITIES', 'MOD_AUGUSTUS_YIELD_CITIES_TYPE', 'CITY_HAS_GRANARY_AND_PLAINS_REQS');
```

And the same thing in GameEffects, where the requirements sit inside the modifier:
```xml
<Modifier id="TEST_MODIFIER_AUGUSTUS_YIELD_CITIES" collection="COLLECTION_PLAYER_CITIES" effect="EFFECT_CITY_ADJUST_YIELD">
	<SubjectRequirements>
		<Requirement type="REQUIREMENT_CITY_HAS_BUILDING">
			<Argument name="BuildingType">BUILDING_GRANARY</Argument>
		</Requirement>
		<Requirement type="REQUIREMENT_PLOT_BIOME_TYPE_MATCHES">
			<Argument name="BiomeType">BIOME_PLAINS</Argument>
		</Requirement>
	</SubjectRequirements>
	<Argument name="YieldType">YIELD_SCIENCE</Argument>
	<Argument name="Amount">2</Argument>
</Modifier>
```

You can see we are adding these Requirements to a object called **CITY_HAS_GRANARY_AND_PLAINS_REQS**, and then putting that object on the column *SubjectRequirementSetId*. This is whats called a RequirementSet, a set just means a list of items where all of them are unique. The set also has a type, RequirementSetType. This can be either **REQUIREMENTSET_TEST_ALL** or **REQUIREMENTSET_TEST_ANY**. You can think of these as AND/OR. A modifier with a RequirementSet with TEST_ALL needs every requirement in the set to be satisfied in order to work, whereas one with TEST_ANY would work if any of the requirements were satisfied. For example, if we changed our example to **REQUIREMENTSET_TEST_ANY**, then any city with either a Granary or on Plains would get +2 Science. In GameEffects, a requirements block is TEST_ALL unless you give it `type="REQUIREMENTSET_TEST_ANY"`.

You may also notice that we are referencing a Subject in *SubjectRequirementSetId*. As we were saying in the Modifier section, a subject is all the things that a given modifier is acting on, which we specify using our collection, which was **COLLECTION_PLAYER_CITIES**. We need to make sure that we are using requirements that make sense for the items in the subject collection. For example, lets say a naive modder wanted to make it so instead the city got +2 Science if a certain unit was stationed in the city. They might think they could swap out the original requirement for one using **REQUIREMENT_UNIT_TYPE_MATCHES**, but this would not work. The city collection would not have the context to know about information on a unit in the city. As a result, the requirement would never be satisfied.

A caveat to this is that some types of objects do have context about certain other objects. A keen observer might note in our example that one RequirementType uses **REQUIREMENT_CITY_HAS_BUILDING**, which makes sense for that collection, but the other doesn't mention a City at all, **REQUIREMENT_PLOT_BIOME_TYPE_MATCHES**. The City object has information about the Plot of the City Centre, and so that requirement can still be used. This is mostly commonly used for checking things like the Plot of a Building, or information about the Player that the Unit or City belongs to. The [[Requirement Index]] lists which kinds of object each Requirement has been seen working on, for example [[Requirement Index#REQUIREMENT_PLOT_BIOME_TYPE_MATCHES|REQUIREMENT_PLOT_BIOME_TYPE_MATCHES]] works on Cities, Units, Plots and in Combat.

Another way you could check the Player object for this Modifier would be using a RequirementSet pointed at a different column, *OwnerRequirementSetId*. Lets make the modifier only work once the player has researched Bronze Working:

```sql
INSERT INTO Requirements(RequirementId, RequirementType) VALUES
('REQUIRES_PLAYER_HAS_BRONZE_WORKING', 'REQUIREMENT_PLAYER_HAS_COMPLETED_PROGRESSION_TREE_NODE');

INSERT INTO RequirementArguments(RequirementId, Name, Value) VALUES
('REQUIRES_PLAYER_HAS_BRONZE_WORKING', 'ProgressionTreeNodeType', 'NODE_TECH_AQ_BRONZE_WORKING');

INSERT INTO RequirementSets(RequirementSetId, RequirementSetType) VALUES
('PLAYER_HAS_BRONZE_WORKING_REQS', 'REQUIREMENTSET_TEST_ALL');

INSERT INTO RequirementSetRequirements(RequirementSetId, RequirementId) VALUES
('PLAYER_HAS_BRONZE_WORKING_REQS', 'REQUIRES_PLAYER_HAS_BRONZE_WORKING');

INSERT INTO Modifiers(ModifierId, ModifierType, OwnerRequirementSetId) VALUES
('TEST_MODIFIER_AUGUSTUS_YIELD_CITIES', 'MOD_AUGUSTUS_YIELD_CITIES_TYPE', 'PLAYER_HAS_BRONZE_WORKING_REQS');
```

Rather than checking the Subject of the modifier, i.e. each of the player's cities, instead this would check the Owner, which in this case would be the Player object. You will notice for the most part people just use *SubjectRequirementSetId* as most of the time, you will have the context on the Subject objects. There are also rare requirementTypes where checking the Owner requirement can crash the game. Note that if you have both a *SubjectRequirementSetId* and *OwnerRequirementSetId*, both would need to be satisfied.


## Optional Toggles
A cursory look at the Modifiers table reveals a lot more columns than the ones I mentioned:

- *Permanent* means just that, that the modifier, once turned on, is always on, even if the requirement later on is not satisfied. If its not mentioned, its by default off, as 0.

- *RunOnce* is used for effects that you only want to apply once. Our example of granting Science to cities with Granaries, thats an effect we want to be persistent, across all future turns. But something like the age transition card that grants you a Settler, **CARD_GRANT_SETTLER**, we would only want that to happen once, so it has *RunOnce* set to 1.

- *SubjectStackLimit*. This limits how many instances of this exact modifier can affect the same subject. It's used on Commander promotions like **MOD_PROMOTION_ARMY_HARASSMENT**, where several Commanders all applying it to the same unit would be too strong, so *SubjectStackLimit* is set to 1.

In GameEffects XML these are attributes on the Modifier tag, written with dashes: `permanent="true"`, `run-once="true"`, `subject-stack-limit="1"`.

There are also columns that act in a similar way for the *Requirements* table:
- *Inverse*: This inverts the requirement satisfaction. Rather than turn on if the requirement is satisfied, instead it turns on only when the requirement is not satisfied.

The [[Glossary]] will specify those not mentioned here as they are infrequently used.

## ModifierAttachment Nesting

In some instances, you might need to go beyond just an Owner and a Subject. Lets say we want Augustus to grant +2 Science to each city for each Army Commander the player has. We need a modifier that goes over the player's units, picks out the Army Commanders, and attaches a second modifier to each of them, which then gives Science to the cities:
```sql
-- The outer modifier: owner is the player, subject is each Army Commander
INSERT INTO DynamicModifiers(ModifierType, CollectionType, EffectType) VALUES
('SLTH_PLAYER_UNITS_ATTACH_MODIFIERS_TYPE', 'COLLECTION_PLAYER_UNITS', 'EFFECT_ATTACH_MODIFIERS');

INSERT INTO Types(Type, Kind) VALUES
('SLTH_PLAYER_UNITS_ATTACH_MODIFIERS_TYPE', 'KIND_MODIFIER');

INSERT INTO Modifiers(ModifierId, ModifierType, SubjectRequirementSetId) VALUES
('ATTACH_SCIENCE_CITIES_MODIFIER', 'SLTH_PLAYER_UNITS_ATTACH_MODIFIERS_TYPE', 'SUBREQSET_UNIT_IS_ARMY_COMMANDER');

INSERT INTO ModifierArguments(ModifierId, Name, Value) VALUES
('ATTACH_SCIENCE_CITIES_MODIFIER', 'ModifierId', 'SCIENCE_CITIES_MODIFIER');

-- The inner modifier: reuses our city yield ModifierType from earlier
INSERT INTO Modifiers(ModifierId, ModifierType) VALUES
('SCIENCE_CITIES_MODIFIER', 'MOD_AUGUSTUS_YIELD_CITIES_TYPE');

INSERT INTO ModifierArguments(ModifierId, Name, Value) VALUES
('SCIENCE_CITIES_MODIFIER', 'YieldType', 'YIELD_SCIENCE'),
('SCIENCE_CITIES_MODIFIER', 'Amount', '2');

-- Picking out Army Commanders
INSERT INTO Requirements(RequirementId, RequirementType) VALUES
('SLTH_UNIT_IS_ARMY_COMMANDER', 'REQUIREMENT_UNIT_TYPE_MATCHES');

INSERT INTO RequirementArguments(RequirementId, Name, Value) VALUES
('SLTH_UNIT_IS_ARMY_COMMANDER', 'UnitType', 'UNIT_ARMY_COMMANDER');

INSERT INTO RequirementSets(RequirementSetId, RequirementSetType) VALUES
('SUBREQSET_UNIT_IS_ARMY_COMMANDER', 'REQUIREMENTSET_TEST_ALL');

INSERT INTO RequirementSetRequirements(RequirementSetId, RequirementId) VALUES
('SUBREQSET_UNIT_IS_ARMY_COMMANDER', 'SLTH_UNIT_IS_ARMY_COMMANDER');

INSERT INTO TraitModifiers(TraitType, ModifierId) VALUES
('TRAIT_LEADER_AUGUSTUS_ABILITY', 'ATTACH_SCIENCE_CITIES_MODIFIER');
```

Note the inner modifier still needs its own row in *Modifiers*, it just isn't attached anywhere itself, `EFFECT_ATTACH_MODIFIERS` does that.

Interestingly, we can see the chain of Owner and Subject more clearly here. **ATTACH_SCIENCE_CITIES_MODIFIER**:
- Owner: Player object
- Subject: Unit objects (the Army Commanders)
**SCIENCE_CITIES_MODIFIER** (when attached via **ATTACH_SCIENCE_CITIES_MODIFIER**):
- Owner: each Army Commander
- Subject: City objects

So with two Army Commanders, each city gets two copies of the inner modifier, +4 Science.

## ModifierStrings
Some Modifiers have effects that a player can see in tooltip strings. A classic one would be combat strength modifiers, which each have a string describing what the modifier is doing. So a player can see, oh I'm getting +5 from this ability for example:
```sql
INSERT INTO ModifierStrings(ModifierId, Context, Text) VALUES
('ABILITY_MOD_STRATAGEMS_COMBAT', 'Preview', 'LOC_STRATAGEMS_COMBAT_PREVIEW');
```
We can see that you just pass in a ModifierId, the text that it uses, and a Context that its used in. Preview is for the combat preview, and the other Contexts Civ VII uses are Description, Name, Summary, Tooltip and WorldText. In GameEffects XML this is a `<String context="Preview">` tag inside the Modifier.
## Nested Requirements

What if we wanted to complicate things further? Lets say we wanted +2 Science if the city had a Granary, or if it had a Library and was on Plains. A simple RequirementSet with either ANY or ALL can't do this, as it needs a combination of OR and AND. We can solve this by wrapping the AND part up as a single requirement, and then putting that requirement and the Granary requirement together in a TEST_ANY.
```sql
-- The AND part: has a Library and is on Plains
INSERT INTO Requirements(RequirementId, RequirementType) VALUES
('REQUIREMENT_CITY_HAS_LIBRARY', 'REQUIREMENT_CITY_HAS_BUILDING');

INSERT INTO RequirementArguments(RequirementId, Name, Value) VALUES
('REQUIREMENT_CITY_HAS_LIBRARY', 'BuildingType', 'BUILDING_LIBRARY');

INSERT INTO RequirementSets(RequirementSetId, RequirementSetType) VALUES
('CITY_HAS_LIBRARY_AND_PLAINS_REQS', 'REQUIREMENTSET_TEST_ALL');

INSERT INTO RequirementSetRequirements(RequirementSetId, RequirementId) VALUES
('CITY_HAS_LIBRARY_AND_PLAINS_REQS', 'REQUIREMENT_CITY_HAS_LIBRARY'),
('CITY_HAS_LIBRARY_AND_PLAINS_REQS', 'REQUIREMENT_CITY_ON_PLAINS');

-- Wrap that set up as a single requirement
INSERT INTO Requirements(RequirementId, RequirementType) VALUES
('LIBRARY_AND_PLAINS_SATISFIED', 'REQUIREMENT_REQUIREMENTSET_IS_MET');

INSERT INTO RequirementArguments(RequirementId, Name, Value) VALUES
('LIBRARY_AND_PLAINS_SATISFIED', 'RequirementSetId', 'CITY_HAS_LIBRARY_AND_PLAINS_REQS');

-- The OR part: Granary, or the wrapped Library-and-Plains
INSERT INTO RequirementSets(RequirementSetId, RequirementSetType) VALUES
('CITY_HAS_GRANARY_OR_LIBRARY_AND_PLAINS_REQS', 'REQUIREMENTSET_TEST_ANY');

INSERT INTO RequirementSetRequirements(RequirementSetId, RequirementId) VALUES
('CITY_HAS_GRANARY_OR_LIBRARY_AND_PLAINS_REQS', 'REQUIREMENT_CITY_HAS_GRANARY'),
('CITY_HAS_GRANARY_OR_LIBRARY_AND_PLAINS_REQS', 'LIBRARY_AND_PLAINS_SATISFIED');

INSERT INTO Modifiers(ModifierId, ModifierType, SubjectRequirementSetId) VALUES
('TEST_MODIFIER_AUGUSTUS_YIELD_CITIES', 'MOD_AUGUSTUS_YIELD_CITIES_TYPE', 'CITY_HAS_GRANARY_OR_LIBRARY_AND_PLAINS_REQS');
```

This **REQUIREMENT_REQUIREMENTSET_IS_MET** lets us combine these RequirementSets and control them like a single Requirement. Firaxis uses it a lot, there are over a thousand of them in the base game.

## Alternate Collection Checking
In some very exotic cases, you don't want to check the object of the Owner, or the object of the Subject. In these odd instances, you are wanting to check a different collection associated with them. Lets make it so instead, Augustus only gets +2 Science on cities if he has at least 2 Army Commanders. To do this, we need to query items in **COLLECTION_PLAYER_UNITS** to see if the player has that many, so we use **REQUIREMENT_COLLECTION_COUNT_ATLEAST**.
This accepts an argument for a Collection to query, a RequirementSetId, and a Count. Essentially what its doing is checking every member of that collection, seeing if that item satisfies the given RequirementSetId, and if so, counting it. If the total count of items that satisfy it is 2 or more, the requirement is satisfied. It's checked on the Player, so it goes in the *OwnerRequirementSetId*.

```sql
INSERT INTO Requirements(RequirementId, RequirementType) VALUES
('SLTH_CHECK_PLAYER_HAS_AT_LEAST_2_COMMANDERS_REQ', 'REQUIREMENT_COLLECTION_COUNT_ATLEAST');

INSERT INTO RequirementArguments(RequirementId, Name, Value) VALUES
('SLTH_CHECK_PLAYER_HAS_AT_LEAST_2_COMMANDERS_REQ', 'CollectionType', 'COLLECTION_PLAYER_UNITS'),
('SLTH_CHECK_PLAYER_HAS_AT_LEAST_2_COMMANDERS_REQ', 'Count', '2'),
('SLTH_CHECK_PLAYER_HAS_AT_LEAST_2_COMMANDERS_REQ', 'RequirementSetId', 'SUBREQSET_UNIT_IS_ARMY_COMMANDER');

-- SUBREQSET_UNIT_IS_ARMY_COMMANDER defined in ModifierAttachment Nesting

INSERT INTO RequirementSets(RequirementSetId, RequirementSetType) VALUES
('PLAYER_HAS_2_COMMANDERS_REQS', 'REQUIREMENTSET_TEST_ALL');

INSERT INTO RequirementSetRequirements(RequirementSetId, RequirementId) VALUES
('PLAYER_HAS_2_COMMANDERS_REQS', 'SLTH_CHECK_PLAYER_HAS_AT_LEAST_2_COMMANDERS_REQ');

INSERT INTO Modifiers(ModifierId, ModifierType, OwnerRequirementSetId) VALUES
('TEST_MODIFIER_AUGUSTUS_YIELD_CITIES', 'MOD_AUGUSTUS_YIELD_CITIES_TYPE', 'PLAYER_HAS_2_COMMANDERS_REQS');
```


# Workflows and Debugging
When making a modifier, my advice is to build it out iteratively. So often, I see modders build themselves a complicated set of things, then test it, only for it to fail, and them not to understand why. My advice is: make your modifier initially without any requirements, and make sure it works, then slap on the requirements. If it fails to work then, you know the requirement is the problem, and can work on that. Similarly, keep your testing version simple. Rather than make it be a modifier on some late game wonder, at first just put it on the Monument with **ConstructibleModifiers**. That way, you can boot up the game, buy a Monument, and see if it works. Or even on a policy like TraditionModifiers, so you can return to existing saves, as it can go on and off and not stale.
