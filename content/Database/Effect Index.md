---
title: Effect Index
description: Every Civ VII modifier Effect and the arguments it takes.
enableToc: false
---
A reference index of all the effects and their arguments. This is what goes in *ModifierArguments*, or as `<Argument>` tags in GameEffects XML. See [[Modifiers]] for how they fit together, and the [[Requirement Index]] for requirements.


How to read each table:
- **Works on**: the kinds of object this has been seen working on, inferred from collections, e.g. City, Player, Unit, Plot.
- **Type**, **Required**, **Default** and the description in **Notes** come from Firaxis' own *GameEffectArguments* table. Blank means they were never made, and some of these are seemingly copy paste errors on Firaxis' side.
- **In every use**: every base game use sets this argument, so you probably need it too.
- **Example values**: values for a given Modifier Argument Firaxis uses, so you can see the expected format.
- **Never used together with**: Firaxis never sets these arguments on the same modifier, usually because they are alternatives (like a flat `Amount` vs a `Percent`). Again take with a grain of salt, and feel free to experiment to see what happens if both are used.
- **Seen with collections** lists the collections the game has used with these effects, though others may work.

The data is mined from the base game database and its uses, not from documentation, so treat it as a strong hint rather than a guarantee.

### EFFECT_ADD_BELIEF
**Works on:** Narrative<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |

### EFFECT_ADD_COMMANDER_WITH_UNITS
**Works on:** City<br>**Seen with collections:** `COLLECTION_PLAYER_CAPITAL_CITY`<br>**Use only one of:** `UnitTags` / `UnitTypes`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `CommanderType` | database | No |  | ✓ | `UNIT_ARMY_COMMANDER` | Commander unit type<br>Kind: `KIND_UNIT` |
| `UnitTags` | text | No |  |  | `UNIT_CLASS_INFANTRY, UNIT_CLASS_RANGED, UNIT_CLASS_SIEGE, UNIT_CLASS_CAVALRY` | Comma separate list of Unit tags to add to the commander. The strongest unlocked or the weakest locked will be added.<br>Never used together with `UnitTypes` |
| `UnitTypes` | database | No |  |  | `UNIT_PRIVATEER,UNIT_PRIVATEER,UNIT_PRIVATEER,UNIT_PRIVATEER` | Comma separate list of Unit types to add to the commander.<br>Kind: `KIND_UNIT`<br>Never used together with `UnitTags` |

### EFFECT_ADD_EVENT_FREQUENCY_OVERRIDE
**Works on:** Narrative<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Frequency` |  |  |  | ✓ | `120` |  |
| `RandomEventTypes` |  |  |  | ✓ | `RANDOM_EVENT_PLAGUE_MINOR` |  |
| `RealismSettingTypes` |  |  |  | ✓ | `REALISM_SETTING_LIGHT` |  |

### EFFECT_ADD_FREE_COASTAL_RAID_TURNS
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |

### EFFECT_ADD_PANTHEON
**Works on:** Narrative, Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |

### EFFECT_ADD_PLAYER_UNITS_PILLAGE_BUILDING_PLUNDER
**Works on:** Narrative<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` | ✓ | `-25` |  |
| `PlunderType` | database | Yes |  | ✓ | `PLUNDER_DIPLOMACY` | Kind: `KIND_PLUNDER` |

### EFFECT_ADD_PLAYER_UNITS_PILLAGE_IMPROVEMENT_PLUNDER
**Works on:** Narrative<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` | ✓ | `-25` |  |
| `PlunderType` | database | Yes |  | ✓ | `PLUNDER_DIPLOMACY` | Kind: `KIND_PLUNDER` |

### EFFECT_ADD_RELIGIOUS_BELIEF_YIELD
**Works on:** Narrative<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` | Seen scaled with `ScaleByGameAge` (100) |
| `BeliefYieldType` |  | No |  | ✓ | `BELIEF_YIELD_PER_CITY` | The string value of the belief yield type. This gets hasehd and then converted to the enum type. |
| `BiomeType` |  | No |  |  | `BIOME_TROPICAL` | The biome type to apply the BELIEF_YIELD_PER_BIOME yield amount |
| `TerrainType` |  | No |  |  | `TERRAIN_NAVIGABLE_RIVER` | The terrain type to apply the BELIEF_YIELD_PER_TERRAIN yield amount |
| `YieldType` |  | No |  | ✓ | `YIELD_SCIENCE` | The yield type to apply with the belief |

### EFFECT_ADJUST_BUILDING_PRODUCTION_EFFICIENCY_PER_RESOURCE_TYPE
**Works on:** City<br>**Seen with collections:** `COLLECTION_ALL_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `BuildingType` |  | Yes |  | ✓ | `BUILDING_FACTORY` | The single building type that we want affected by this effect. |
| `Percent` |  |  |  | ✓ | `10` |  |
| `ResourceType` |  | Yes |  | ✓ | `RESOURCE_PITCH` | The resource type that will act as a multiplier for this effect for each slotted instance of that resource. |

### EFFECT_ADJUST_CITY_AUTO_TREASURE_FLEET
**Works on:** Plot<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `VP` | int | No |  | ✓ | `3` |  |

### EFFECT_ADJUST_CITY_COMMANDER_UNHAPPINESS_REDUCTION
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Percent` |  | No |  | ✓ | `10` | The percent to increase |
| `Tooltip` |  |  |  | ✓ | `LOC_TREE_ATTRIBUTE_MILITARISTIC` |  |

### EFFECT_ADJUST_CITY_IGNORE_UNHAPPINESS_EFFECT
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `UnhappinessEffect` |  | Yes |  | ✓ | `CityTransferUnrest` | Which unhappiness effect it ties to |

### EFFECT_ADJUST_CITY_REPAIR_PURCHASE_EFFICIENCY
**Works on:** City<br>**Seen with collections:** `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Percent` |  |  |  | ✓ | `25` |  |

### EFFECT_ADJUST_CITY_TREASURE_FLEET_MOD
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Percent` | int | No |  | ✓ | `25` |  |
| `Tooltip` |  |  |  | ✓ | `LOC_TREE_ATTRIBUTE_ECONOMIC` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_GOLD` |  |

### EFFECT_ADJUST_HEAL_CHARGES
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |

### EFFECT_ADJUST_PLAYER_ADDITIONAL_ARTIFACTS_IN_TERRITORY
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |

### EFFECT_ADJUST_PLAYER_ALLIANCE_CAPITAL_ROUTES
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `AllianceCapitalRoutes` |  |  |  | ✓ | `1` |  |
| `CapitalRoutesAwardGold` |  |  |  | ✓ | `1` |  |

### EFFECT_ADJUST_PLAYER_ALLIANCE_TRADE
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `OtherPercent` |  |  |  | ✓ | `100` |  |
| `SelfPercent` |  |  |  | ✓ | `100` |  |
| `Tooltip` |  |  |  | ✓ | `LOC_TRADITION_STRATEGIC_ALLIES_NAME` |  |
| `YieldTypeOther` |  |  |  | ✓ | `YIELD_FOOD,YIELD_PRODUCTION` |  |
| `YieldTypeSelf` |  |  |  | ✓ | `YIELD_FOOD,YIELD_PRODUCTION` |  |

### EFFECT_ADJUST_PLAYER_FREE_POLPULATION_CAPITAL_ON_CITY_STATE
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |
| `CityStateType` |  |  |  | ✓ | `SCIENTIFIC` |  |

### EFFECT_ADJUST_PLAYER_OR_CITY_BUILDING_PURCHASE_EFFICIENCY
**Works on:** City, Narrative, Player<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `BuildingTag` |  | No |  |  | `WATER` | The building tag to provide the purchase efficency for |
| `BuildingType` |  | No |  |  | `BUILDING_BATH` | The building type to provide the purchase efficency for |
| `ConstructibleClass` |  | No |  |  | `BUILDING` | The constructible class to provide the purchase efficency for |
| `Percent` |  | No |  | ✓ | `50` | The percent purchase efficency to provide |
| `Tooltip` |  |  |  |  | `LOC_TRAIT_LEADER_AUGUSTUS_ABILITY_NAME` |  |

### EFFECT_ADJUST_PLAYER_OR_CITY_UNIT_PURCHASE_EFFICIENCY
**Works on:** City, Narrative, Player<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Percent` |  | No |  | ✓ | `50` | The percent purchase efficency to provide |
| `Tooltip` |  |  |  |  | `LOC_TRADITION_DRAFT_NAME` |  |
| `UnitClass` |  |  |  |  | `UNIT_CLASS_NAVAL` |  |
| `UnitTag` |  | No |  |  | `UNIT_CLASS_NAVAL` | The unit type to provide the purchase efficency for |

### EFFECT_ADJUST_PLAYER_RELIC_CONVERTING_CAPITAL
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` | ✓ | `2` |  |

### EFFECT_ADJUST_PLAYER_RELIC_CONVERTING_CITY_STATE
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` | ✓ | `2` |  |

### EFFECT_ADJUST_PLAYER_RELIC_CONVERTING_CITY_WITH_NATURAL_WONDER
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` | ✓ | `2` |  |

### EFFECT_ADJUST_PLAYER_RELIC_CONVERTING_CITY_WITH_X_SPECIALISTS
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` | ✓ | `2` |  |

### EFFECT_ADJUST_PLAYER_RELIC_CONVERTING_HOLY_CITY
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` | ✓ | `2` |  |

### EFFECT_ADJUST_PLAYER_RELIC_CONVERTING_OWNED_CITY_FIRST_TIME
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` | ✓ | `1` |  |

### EFFECT_ADJUST_PLAYER_RELIC_CONVERTING_RELIGIOUS_BUILDING
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` | ✓ | `1` |  |

### EFFECT_ADJUST_PLAYER_RELIC_CONVERTING_RURAL_POP
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` | ✓ | `1` |  |
| `Population` | int | No | `0` | ✓ | `10` |  |

### EFFECT_ADJUST_PLAYER_RELIC_CONVERTING_TREASURE_FLEETS
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` | ✓ | `2` |  |

### EFFECT_ADJUST_PLAYER_RELIC_CONVERTING_URBAN_POP
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` | ✓ | `1` |  |
| `Population` | int | No | `0` | ✓ | `10` |  |

### EFFECT_ADJUST_PLAYER_RELIC_CONVERTING_WONDER
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` | ✓ | `2` |  |

### EFFECT_ADJUST_PLAYER_RELIC_FOR_BUILDING_WONDER
**Works on:** Plot<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` | ✓ | `1` |  |

### EFFECT_ADJUST_PLAYER_RELIC_FOR_CIVIC_TREE_MASTERY
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` | ✓ | `1` |  |

### EFFECT_ADJUST_PLAYER_RELIC_NEW_WORLD
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` | ✓ | `1` |  |

### EFFECT_ADJUST_PLAYER_TRADE_DURING_WAR
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `TradeDuringWar` |  |  |  | ✓ | `1` |  |

### EFFECT_ADJUST_PLAYER_TRADE_UNITS_SAFE_DEEP_WATER
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Safe` | bool | No | `False` | ✓ | `1` |  |

### EFFECT_ADJUST_PLAYER_UNITS_PILLAGE_BUILDING_MODIFIER
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Percent` | int | No | `0` | ✓ | `20` |  |

### EFFECT_ADJUST_PLAYER_UNITS_PILLAGE_IMPROVEMENT_MODIFIER
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Percent` | int | No | `0` | ✓ | `20` |  |

### EFFECT_ADJUST_PLAYER_VALID_UNIT_BUILD
**Works on:** Narrative<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `UnitType` |  |  |  | ✓ | `UNIT_FOEDERATI` |  |

### EFFECT_ADJUST_PLAYER_WMD_COUNT
**Works on:** Plot<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |
| `Type` |  |  |  | ✓ | `WMD_NUCLEAR_DEVICE` |  |

### EFFECT_ADJUST_PLAYER_YIELD_FOR_RESOURCE
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `100` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_GOLD` |  |

### EFFECT_ADJUST_PLAYER_YIELD_PER_SLOTTED_RESOURCE
**Works on:** Player<br>**Seen with collections:** `COLLECTION_ALL_PLAYERS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `3` |  |
| `PercentMultiplier` |  |  |  | ✓ | `1` |  |
| `ResourceType` |  |  |  | ✓ | `RESOURCE_COCOA` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_HAPPINESS` |  |

### EFFECT_ADJUST_TOWN_CAN_PURCHASE_TAGGED_CONSTRUCTIBLES
**Works on:** City<br>**Seen with collections:** `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ConstructibleTag` |  | No |  | ✓ | `CULTURE` | The name a TAG that the constructible must have to be allowed to be purchased by a town. |
| `Tooltip` |  |  |  |  | `LOC_TRAIT_LEADER_AUGUSTUS_ABILITY_NAME` |  |

### EFFECT_ADJUST_UNIT_ACTIVE_DIPLOMACY_GROUP_COMBAT_STRENGTH
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` | ✓ | `1` |  |
| `DiplomacyActionGroups` |  |  |  | ✓ | `DIPLOMACY_ACTION_GROUP_SANCTION` |  |

### EFFECT_ADJUST_UNIT_ADVANCED_PILLAGING
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Range` | int | No | `0` |  | `2` | Allow you to pillage and coastal raid at a farther distance. Set it to 2 if you want to pillage/coastal raid 2 tiles away. |
| `UseAdvancedPillaging` | bool | No | `False` |  | `1` | Makes both Coastal Raiding and Pillaging 1 movement. Be careful if multiple game effects apply to something and are removeable; removing either of them will turn UseAdvancedPillage off. |
| `UseFreePillaging` | bool | No | `False` |  | `1` | Makes both Coastal Raiding and Pillaging 0 movement |

### EFFECT_ADJUST_UNIT_ATTACK_CREATES_PLOT_EFFECT
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `PlotEffect` | int | No | `NO_RESOURCECLASS` | ✓ | `PLOTEFFECT_IS_BURNING` |  |

### EFFECT_ADJUST_UNIT_ATTACK_RANGE
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |

### EFFECT_ADJUST_UNIT_BASE_COMBAT_STRENGTH
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `3` |  |
| `Type` |  |  |  | ✓ | `ALL` |  |

### EFFECT_ADJUST_UNIT_BUILDING_PILLAGE_YIELD_MODIFIER
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `50` |  |
| `PlunderTypes` |  |  |  | ✓ | `PLUNDER_PRODUCTION_CITY` |  |

### EFFECT_ADJUST_UNIT_CIV_UNIQUE_TRADITION_COMBAT_MODIFIER
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |

### EFFECT_ADJUST_UNIT_COASTAL_RAID_YIELD_MODIFIER
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Percent` |  |  |  | ✓ | `50` |  |
| `PlunderTypes` |  |  |  | ✓ | `PLUNDER_CULTURE` |  |

### EFFECT_ADJUST_UNIT_COMBAT_CAPTURE
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `AlwaysCaptured` |  | No |  |  | `1` | Is this unit always captured when defeated? |
| `CanCapture` |  | No |  |  | `1` | Does this unit have a chance to capture defeated enemies? |
| `CapturesUnitWithTag` |  | No |  |  | `UNIT_CLASS_CREATE_TOWN` | The tag of the enemy unit type that this unit always captures |

### EFFECT_ADJUST_UNIT_COMBAT_STRENGTH_MULTIPLE_ADJACENT_ENEMIES_MODIFIER
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` | ✓ | `2` | Amount of combat strength given |

### EFFECT_ADJUST_UNIT_COMBAT_STRENGTH_PREVIOUS_ENGAGEMENT_KILL_BONUS
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  | No |  | ✓ | `3` | Combat strength bonus adjustment for only the next attack after killing a unit |

### EFFECT_ADJUST_UNIT_CONVERT_INDEPENDENT_CHARGES
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |

### EFFECT_ADJUST_UNIT_EMBARKED_MOVEMENT
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_ALL_UNITS`, `COLLECTION_OWNER`, `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |
| `Tooltip` |  |  |  |  | `LOC_TRAIT_NORMAN_ABILITY_NAME` |  |

### EFFECT_ADJUST_UNIT_EMBARKED_STRENGTH_MODIFIER
**Works on:** Combat<br>**Seen with collections:** `COLLECTION_UNIT_COMBAT`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `10` |  |

### EFFECT_ADJUST_UNIT_ENTER_FOREIGN_LANDS
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Enter` |  |  |  | ✓ | `1` |  |

### EFFECT_ADJUST_UNIT_FOCUSED_ATTACK_DAMAGE
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_PLAYER_UNITS`<br>**Use only one of:** `CombatType` / `IsAllTypes`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `AirAttack` |  |  |  |  | `1` |  |
| `Amount` | int | No | `0` | ✓ | `2` |  |
| `CombatType` | int | No | `NO_COMBAT` |  | `COMBAT_MELEE` | Never used together with `IsAllTypes` |
| `IsAllTypes` |  |  |  |  | `1` | Never used together with `CombatType` |

### EFFECT_ADJUST_UNIT_HIDDEN_VISIBILITY
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Hidden` |  |  |  | ✓ | `1` |  |

### EFFECT_ADJUST_UNIT_IGNORE_ZOC
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Ignore` |  |  |  | ✓ | `1` |  |

### EFFECT_ADJUST_UNIT_IMPROVEMENT_PILLAGE_YIELD_MODIFIER
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `50` |  |
| `PlunderTypes` |  |  |  | ✓ | `PLUNDER_FOOD_TOWN` |  |

### EFFECT_ADJUST_UNIT_INITIATION_YIELD
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `25` | Seen scaled with `ScaleByGameSpeed` |
| `YieldType` |  |  |  | ✓ | `YIELD_CULTURE` |  |

### EFFECT_ADJUST_UNIT_NEIGHBOR_COMBAT_MODIFIER
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` | ✓ | `2` | Amount of combat strength given |

### EFFECT_ADJUST_UNIT_NUM_ATTACKS
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |

### EFFECT_ADJUST_UNIT_PERCENT_PILLAGE_BUILDING_MODIFIER
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Percent` | int | No | `0` | ✓ | `50` |  |

### EFFECT_ADJUST_UNIT_PERCENT_PILLAGE_IMPROVEMENT_MODIFIER
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Percent` | int | No | `0` | ✓ | `50` |  |

### EFFECT_ADJUST_UNIT_PLUNDER_YIELDS
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `100` |  |

### EFFECT_ADJUST_UNIT_POST_COMBAT_HEAL
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `AttackAmount` |  |  |  | ✓ | `10` |  |
| `RequiresKill` |  |  |  |  | `0` |  |

### EFFECT_ADJUST_UNIT_POST_COMBAT_YIELD
**Works on:** Combat<br>**Seen with collections:** `COLLECTION_PLAYER_COMBAT`, `COLLECTION_UNIT_COMBAT`<br>**Use only one of:** `PercentDefeatedUnitCost` / `PercentDefeatedStrength`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `OnlyWhenDefeatedSupportUnit` |  |  |  |  | `1` |  |
| `PercentDefeatedStrength` |  |  |  |  | `25` | Never used together with `PercentDefeatedUnitCost` |
| `PercentDefeatedUnitCost` |  |  |  |  | `100` | Never used together with `PercentDefeatedStrength` |
| `YieldType` |  |  |  | ✓ | `YIELD_CULTURE` |  |

### EFFECT_ADJUST_UNIT_RELATIONSHIP_COMBAT_STRENGTH
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` | ✓ | `1` |  |
| `RelationshipTypes` |  |  |  | ✓ | `PLAYER_RELATIONSHIP_HOSTILE, PLAYER_RELATIONSHIP_UNFRIENDLY` |  |

### EFFECT_ADJUST_UNIT_RESOURCE_DAMAGE
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` | ✓ | `1` |  |
| `ResourceClassType` | int | No | `NO_RESOURCECLASS` | ✓ | `RESOURCECLASS_CITY` |  |

### EFFECT_ADJUST_UNIT_SEE_HIDDEN
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `SeeHidden` |  |  |  | ✓ | `1` |  |

### EFFECT_ADJUST_UNIT_SEE_THROUGH_FEATURES
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `CanSee` |  |  |  | ✓ | `1` |  |

### EFFECT_ADJUST_UNIT_SEE_THROUGH_TERRAIN
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `CanSee` |  |  |  | ✓ | `1` |  |

### EFFECT_ADJUST_UNIT_SIGHT
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |

### EFFECT_ADJUST_UNIT_SPLASH_DAMAGE
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Percent` |  |  |  | ✓ | `25` |  |

### EFFECT_ADJUST_UNIT_SPREAD_CHARGES
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |

### EFFECT_ADJUST_UNIT_STRENGTH_MODIFIER
**Works on:** Combat<br>**Seen with collections:** `COLLECTION_PLAYER_COMBAT`, `COLLECTION_UNIT_COMBAT`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `AbilityType` |  |  |  |  | `3` |  |
| `Amount` |  |  |  |  | `2` |  |
| `StackPercent` |  |  |  |  | `100` |  |
| `Tooltip` |  |  |  |  | `LOC_ABILITY_VYUHAM_NAME` |  |
| `Type` |  |  |  |  | `RANGED` |  |

### EFFECT_ADJUST_UNIT_SUZERAIN_OF_COMBAT_MODIFIER
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |
| `CityStateType` |  |  |  |  | `MILITARISTIC` |  |

### EFFECT_ADJUST_UNIT_TRADE_ROUTE_COMBAT_MODIFIER
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |

### EFFECT_ADJUST_UNIT_UNDER_SETTLEMENT_CAP_COMBAT_MODIFIER
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `0.5` |  |

### EFFECT_ADJUST_UNIT_URBAN_POPULATION_COMBAT_MODIFIER
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |

### EFFECT_ADJUST_UNIT_VALID_TERRAIN
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `TerrainType` | database | Yes |  | ✓ | `TERRAIN_OCEAN` | Kind: `KIND_TERRAIN` |
| `Valid` | bool | No | `False` | ✓ | `0` | Whether or not the terrain type is valid to move into. |

### EFFECT_ADJUST_UNIT_WAR_SUPPORT_COMBAT_STRENGTH
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` | ✓ | `1` |  |

### EFFECT_ADJUST_UNIT_WATER_DAMAGE_PROTECTION
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `WaterDamage` | int | No |  | ✓ | `33` | The integer percent value of resistance to damage from water<br>Seen scaled with `NextLowestHandicapValue` (2, HANDICAP_WATER_DAMAGE) |

### EFFECT_ADJUST_WAR_SUPPORT_BONUS
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |
| `IsAggressor` |  | No |  | ✓ | `0` | If true, only grants the bonus if the owning player is the one declaring war, if false, only grants the bonus if the owning player is being declared on. |
| `RequireReligion` |  | No |  |  | `1` | If true, only grants the bonus if both the owning player and target player have founded a Religion. |

### EFFECT_ADJUST_WAR_WEARINESS_YIELD_PENALTY
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Percent` |  |  |  | ✓ | `-50` |  |

### EFFECT_ADJUST_YIELD_FOR_ALLIES
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Percent` |  |  |  | ✓ | `10` |  |
| `YieldType` |  | No |  | ✓ | `YIELD_SCIENCE,YIELD_HAPPINESS` | Which yield type will get modified. |

### EFFECT_ADVANCED_START_ADD_ARMY
**Works on:** City<br>**Seen with collections:** `COLLECTION_PLAYER_CAPITAL_CITY`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ArmyID` |  |  |  | ✓ | `2` |  |

### EFFECT_ADVANCED_START_MEET_PLAYERS
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `HomelandsOnly` |  | No |  | ✓ | `1` | If set, only players in the homelands will be set to have met each other |

### EFFECT_AGE_TRANSITION_PLAYER_RESPAWN_COAST
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `RespawnID` |  | No |  | ✓ | `1` | The ID of the respawn modifiers to instantiate from the AgeTransitionRespawnItems table |
| `RespawnType` |  |  |  | ✓ | `RESPAWN_TYPE_COASTAL` |  |

### EFFECT_ARMY_ADJUST_AIR_INTERCEPTION_RANGE
**Works on:** Plot, Unit<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |

### EFFECT_ARMY_ADJUST_COMMANDER_ATTACK_DAMAGE
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `30` |  |

### EFFECT_ARMY_ADJUST_COMMAND_RADIUS
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |

### EFFECT_ARMY_ADJUST_EXPERIENCE_RATE
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Percent` |  |  |  | ✓ | `-20` | Seen scaled with `LinearScaleFromDefaultHandicap` (20, HANDICAP_ARMY_XP) |

### EFFECT_ARMY_ADJUST_MOVEMENT_RATE
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |

### EFFECT_ARMY_ADJUST_NAME
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Name` |  |  |  | ✓ | `LOC_GREAT_PERSON_INDIVIDUAL_JACOBIN_SAINT_JUST_COMMANDER_NAME` |  |

### EFFECT_ARMY_ADJUST_RESPAWN_SPEED
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Percent` |  |  |  | ✓ | `-50` |  |

### EFFECT_ARMY_ADJUST_UNIT_CAPACITY
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `2` |  |

### EFFECT_ARMY_ADJUST_UNIT_REINFORCE_SPEED
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |

### EFFECT_ARMY_GRANT_UNIT
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |
| `DomainType` |  |  |  | ✓ | `DOMAIN_LAND` |  |
| `UnitTag` |  |  |  | ✓ | `UNIT_CLASS_MOUNTED` |  |

### EFFECT_ATTACH_MODIFIERS
**Works on:** City, Player, Plot, Unit<br>**Seen with collections:** `COLLECTION_ALL_CITIES`, `COLLECTION_ALL_PLOT_YIELDS`, `COLLECTION_ALL_UNITS`, `COLLECTION_MAJOR_PLAYERS`, `COLLECTION_OWNER`, `COLLECTION_OWNER_PLAYER`, `COLLECTION_PLAYER_CAPITAL_CITY`, `COLLECTION_PLAYER_CITIES` … (+1 more)

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ModifierId` | text | Yes |  | ✓ | `ATTACH_TRUNG_TRAC_MOD_TRUNG_NHI` |  |

### EFFECT_BASIC_DIPLOMACY_MODS
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ModName` | text | No |  | ✓ | `LOC_DIPLOMACY_EXTRA_SINGLE_INSTANCE_NAME` | Holds the name of the modifier using the gameeffect.  Currently just for Agendas. |
| `Modifier1Type` | text | No |  | ✓ | `DIPLOMACY_BASIC_MODIFIER_VALUE_EXTRA_SINGLE_INSTANCE_ENDEAVOR` | The Basic Modifier enum for the first value |
| `Modifier1Value` | float | No |  | ✓ | `1.0` | The first numeric value paired with the first type |
| `NotifyMessage` | text | No | `LOC_NOTIFICATION_DIPLOMATIC_AGENDA_DEFAULT_MESSAGE` | ✓ | `LOC_NOTIFICATION_DIPLOMATIC_AGENDA_DEFAULT_MESSAGE` | Used as the Notification Message LOC String. |
| `NotifySummary` | text | No | `LOC_NOTIFICATION_DIPLOMATIC_AGENDA_DEFAULT_MESSAGE` | ✓ | `LOC_NOTIFICATION_DIPLOMATIC_AGENDA_DEFAULT_SUMMARY` | Used as the Notification Summary LOC String. |
| `Tooltip` |  |  |  | ✓ | `LOC_DIPLOMACY_EXTRA_SINGLE_INSTANCE_DESC` |  |

### EFFECT_BLOCK_DIPLOMAITC_ACTION_GROUP_FOR_X_TURNS
**Works on:** DiplomacyAE<br>**Seen with collections:** `COLLECTION_OWNER`<br>**Use only one of:** `BlockActions` / `BlockGroupType`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `BlockActions` | database | No |  |  | `DIPLOMACY_ACTION_FORM_ALLIANCE` | List of Diplomacy Action Types that specifically will be blocked.  Use this if only a small number and not most of an action group.<br>Kind: `KIND_DIPLOMACY_ACTION`<br>Never used together with `BlockGroupType` |
| `BlockGroupType` | database | No |  |  | `DIPLOMACY_ACTION_GROUP_ENDEAVOR` | Diplomacy Action Group type that will be blocked.<br>Kind: `KIND_DIPLOMACY_ACTION_GROUP`<br>Never used together with `BlockActions` |
| `NumTurns` | int | No | `10` | ✓ | `10` | The number of turns the player won't be able to do the action group type actions with the other player. |
| `TargetType` | database | No |  | ✓ | `DIPLOMACY_MODIFIER_TARGET_BOTH` | Who is this going to be applied to.  The initial player, the target or both.<br>Kind: `KIND_DIPLOMACY_MODIFIER_TARGET` |

### EFFECT_CHANGE_INDEPENDENT_AT_LOCATION_INVESTMENT
**Works on:** Player<br>**Seen with collections:** `COLLECTION_HOMELANDS_INDEPENDENT_NEAREST_STORY`, `COLLECTION_INDEPENDENT_NEAREST_STORY`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` | ✓ | `2` |  |
| `Reveal` | bool | No | `False` | ✓ | `1` | Defaults to false. Reveals the independent if set to true. |
| `Set` | bool | No | `False` |  | `0` | Defaults to false. When true investment is set to the Amount, when false the investment value is adjusted by Amount. |

### EFFECT_CHANGE_INDEPENDENT_INVESTMENT
**Works on:** DiplomacyAE<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `0` |  |

### EFFECT_CITY_ACTIVATE_CONSTRUCTIBLE_ADJACENCY
**Works on:** City<br>**Seen with collections:** `COLLECTION_ALL_CITIES`, `COLLECTION_PLAYER_CAPITAL_CITY`, `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ConstructibleAdjacency` |  |  |  | ✓ | `AshokaRuralAdjacency` |  |
| `Tooltip` |  |  |  |  | `LOC_TRAIT_LEADER_CHARLEMAGNE_ABILITY_NAME` |  |

### EFFECT_CITY_ACTIVATE_CONSTRUCTIBLE_WAREHOUSE_YIELD
**Works on:** City<br>**Seen with collections:** `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ConstructibleWarehouseYield` |  |  |  | ✓ | `HimalPalaceMountainCulture, HimalCityHallMountainCulture` |  |

### EFFECT_CITY_ADD_FOOD_AFTER_GROWTH_EVENT
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Percent` | int | No |  | ✓ | `15` | The percent of growth to add after the placement event |
| `Worker` | bool | No |  | ✓ | `1` | Whether or not to include worker placement |

### EFFECT_CITY_ADD_RESOURCE_TO_PLOT
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ResourceType` |  |  |  | ✓ | `RESOURCE_LAPIS_LAZULI` |  |

### EFFECT_CITY_ADJUST_ADJACENCY_FLAT_AMOUNT
**Works on:** City<br>**Seen with collections:** `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Adjacency_YieldChange` |  |  |  | ✓ | `RiverGold` |  |
| `Amount` |  |  |  | ✓ | `1` |  |
| `Divisor` |  |  |  | ✓ | `1` |  |
| `Tooltip` |  |  |  |  | `LOC_TREE_ATTRIBUTE_SCIENTIFIC` |  |

### EFFECT_CITY_ADJUST_AVOID_RANDOM_EVENT
**Works on:** City<br>**Seen with collections:** `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `RandomEventClass` |  |  |  | ✓ | `CLASS_BLIZZARD, CLASS_DUSTSTORM, CLASS_TORNADO, CLASS_THUNDERSTORM, CLASS_HURRICANE` |  |

### EFFECT_CITY_ADJUST_BIOME_WONDER_PRODUCTION_PER_RESOURCE
**Works on:** City<br>**Seen with collections:** `COLLECTION_ALL_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `10` |  |
| `BiomeType` |  |  |  | ✓ | `BIOME_DESERT` |  |
| `Empire` |  |  |  | ✓ | `1` |  |
| `ResourceType` |  |  |  | ✓ | `RESOURCE_IVORY` |  |

### EFFECT_CITY_ADJUST_BUILDING_MAINTENANCE_EFFICIENCY
**Works on:** City<br>**Seen with collections:** `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  | No |  | ✓ | `20` | This adds to the base amount of the percent discount applied. For example 10 will increase the discount from 0% to 10%. |
| `Gold` |  |  |  | ✓ | `1` |  |
| `Happiness` |  |  |  | ✓ | `1` |  |
| `Tooltip` |  |  |  |  | `LOC_TRADITION_LIVING_STANDARDS_NAME` |  |

### EFFECT_CITY_ADJUST_BUILDING_PRODUCTION_PRODUCTION_PER_LEGACY_POINT
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ConstructibleType` |  |  |  | ✓ | `WONDER_MANHATTAN_PROJECT` |  |
| `LegacyPathType` |  |  |  | ✓ | `LEGACY_PATH_MODERN_MILITARY` |  |
| `Percent` |  |  |  | ✓ | `10` |  |

### EFFECT_CITY_ADJUST_CONSTRUCTIBLE_PRODUCTION
**Works on:** City<br>**Seen with collections:** `COLLECTION_PLAYER_CAPITAL_CITY`, `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Apply` |  |  |  |  | `Rate` |  |
| `ConstructibleClass` |  |  |  |  | `BUILDING` |  |
| `ConstructibleType` |  |  |  |  | `GREATWORK` |  |
| `Percent` |  |  |  | ✓ | `-20` | Seen scaled with `LinearScaleFromDefaultHandicap` (20, HANDICAP_BUILDINGS) |
| `Tag` |  |  |  |  | `PRODUCTION` |  |
| `Tooltip` |  |  |  |  | `LOC_TRAIT_LEADER_HATSHEPSUT_ABILITY_NAME` |  |

### EFFECT_CITY_ADJUST_CONSTRUCTIBLE_PRODUCTION_PER_RESOURCE
**Works on:** City<br>**Seen with collections:** `COLLECTION_ALL_CITIES`<br>**Use only one of:** `ConstructibleType` / `ConstructibleClass`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  | Yes |  | ✓ | `10` | The percentage to increase production by per resource. Ex 10 would be 10% per resource |
| `ConstructibleClass` |  | No |  |  | `BUILDING` | The constructible tag to apply the bonus to. Mutually exclusive with ConstructibleType/Tag<br>Never used together with `ConstructibleType` |
| `ConstructibleType` |  | No |  |  | `BUILDING_TEMPLE` | The constructible type to apply the bonus to. Mutually exclusive with Tag/ConstructibleClass<br>Never used together with `ConstructibleClass` |
| `Empire` |  | No | `False` |  | `1` | Whether or not to adjust by the total number of this resource in your empire insead of the number slotted in this city. |
| `PercentMultiplier` |  |  |  |  | `1` |  |
| `ResourceType` |  | Yes |  | ✓ | `RESOURCE_GYPSUM` | The resource to count |

### EFFECT_CITY_ADJUST_CONSTRUCTIBLE_PRODUCTION_PER_SLOTTED_RESOURCE
**Works on:** City<br>**Seen with collections:** `COLLECTION_ALL_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  | Yes |  | ✓ | `5` | The percentage to increase production by per resource. Ex 10 would be 10% per resource |
| `ConstructibleClass` |  | No |  | ✓ | `BUILDING` | The constructible tag to apply the bonus to. Mutually exclusive with ConstructibleType/Tag |
| `ResourceType` |  | Yes |  | ✓ | `RESOURCE_COFFEE` | The resource to count |

### EFFECT_CITY_ADJUST_CONSTRUCTIBLE_PRODUCTION_PER_SUZERAIN_OF
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `CityStateType` |  | No |  | ✓ | `CULTURAL` | The type of the City-State to apply the bonus to |
| `ConstructibleClass` |  | No |  | ✓ | `WONDER` | The constructible tag to apply the bonus to. Mutually exclusive with ConstructibleType/Tag |
| `Percent` |  | Yes |  | ✓ | `5` | The percentage to increase production by per num suzerains. Ex 10 would be 10% per City-State you are Suzerain Of |

### EFFECT_CITY_ADJUST_CONSTRUCTIBLE_YIELD
**Works on:** City, Plot<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_OWNER_CITY`, `COLLECTION_OWNER_CITY_NEAREST_STORY`, `COLLECTION_PLAYER_CAPITAL_CITY`, `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `AgeType` |  |  |  |  | `AGE_ANTIQUITY` |  |
| `Amount` |  |  |  | ✓ | `3` | Seen scaled with `ScaleByGameAge` (100) |
| `ConstructibleClass` |  |  |  |  | `WONDER` |  |
| `ConstructibleType` |  |  |  |  | `BUILDING_CITY_HALL` |  |
| `Description` |  |  |  |  | `LOC_WONDER_DUR_SHARRUKIN_DESCRIPTION` |  |
| `Tag` |  |  |  |  | `PRODUCTION` |  |
| `Tooltip` |  |  |  |  | `LOC_TRAIT_LEADER_BENJAMIN_FRANKLIN_ABILITY_NAME` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_PRODUCTION` |  |

### EFFECT_CITY_ADJUST_CONSTRUCTIBLE_YIELD_PER_PLAYER_ALLIANCE
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |
| `ConstructibleType` |  |  |  | ✓ | `IMPROVEMENT_MINOR_EMBASSY` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_DIPLOMACY` |  |

### EFFECT_CITY_ADJUST_CONSTRUCTIBLE_YIELD_PER_RESOURCE
**Works on:** City<br>**Seen with collections:** `COLLECTION_ALL_CITIES`<br>**Use only one of:** `Tag` / `ConstructibleType`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |
| `ConstructibleType` |  |  |  |  | `BUILDING_FACTORY` | Never used together with `Tag` |
| `ResourceType` |  |  |  | ✓ | `RESOURCE_CLAY` |  |
| `Tag` |  |  |  |  | `WAREHOUSE` | Never used together with `ConstructibleType` |
| `YieldType` |  |  |  | ✓ | `YIELD_PRODUCTION` |  |

### EFFECT_CITY_ADJUST_CONSTRUCTIBLE_YIELD_PER_SUZERAINED_CITY_STATE_TYPE
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |
| `CityStateType` |  |  |  | ✓ | `CULTURAL` |  |
| `ConstructibleType` |  |  |  | ✓ | `BUILDING_TEMPLE` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_CULTURE` |  |

### EFFECT_CITY_ADJUST_FAVORED_WONDER_PRODUCTION
**Works on:** City<br>**Seen with collections:** `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Percent` |  |  |  | ✓ | `50` |  |

### EFFECT_CITY_ADJUST_GOLDEN_AGE_OF_CONSTRUCTIBLE_YIELD
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `2` |  |
| `ConstructibleType` |  |  |  | ✓ | `IMPROVEMENT_THING` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_CULTURE` |  |

### EFFECT_CITY_ADJUST_GREAT_WORK_SLOTS
**Works on:** City<br>**Seen with collections:** `COLLECTION_ALL_CITIES`, `COLLECTION_PLAYER_CITIES`<br>**Use only one of:** `Tag` / `ConstructibleType`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  | No |  | ✓ | `1` | The amount of slots to add |
| `ConstructibleType` |  | No |  |  | `BUILDING_CITY_HALL` | One or many specific constructible types<br>Never used together with `Tag` |
| `SlotType` |  | No | `GameCore::NO_GREATWORKSLOT` |  | `GREATWORKSLOT_WRITING` | What SlotType to slot it in, if left blank it will default to the first in the age |
| `Tag` |  | No |  |  | `SCIENCE` | One or many specific constructible tag<br>Never used together with `ConstructibleType` |

### EFFECT_CITY_ADJUST_GROWTH
**Works on:** City, Plot<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Percent` |  |  |  | ✓ | `50` |  |
| `Tooltip` |  |  |  |  | `LOC_TRAIT_LEADER_CONFUCIUS_ABILITY_NAME` |  |

### EFFECT_CITY_ADJUST_GROWTH_PER_RESOURCE
**Works on:** City<br>**Seen with collections:** `COLLECTION_ALL_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `GlobalSlots` |  |  |  | ✓ | `1` |  |
| `Percent` |  |  |  | ✓ | `3` |  |
| `ResourceType` |  |  |  | ✓ | `RESOURCE_TIN` |  |

### EFFECT_CITY_ADJUST_GROWTH_PER_WORKER
**Works on:** City<br>**Seen with collections:** `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Max` |  | No |  | ✓ | `25` | Maximum percent of a discount to be applied to the growth threshold. |
| `Percent` |  | No |  | ✓ | `5` | The percent amount of growth to be added to the growth rate threshold. |

### EFFECT_CITY_ADJUST_OVERBUILD_PRODUCTION_MOD
**Works on:** City<br>**Seen with collections:** `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Percent` | int | No | `0` | ✓ | `20` |  |
| `Tooltip` |  |  |  |  | `LOC_CIVIC_WAYANG_NAME` |  |

### EFFECT_CITY_ADJUST_POPULATION
**Works on:** City<br>**Seen with collections:** `COLLECTION_OWNER_CITY_NEAREST_STORY`, `COLLECTION_PLAYER_CAPITAL_CITY`, `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |

### EFFECT_CITY_ADJUST_PROJECT_PRODUCTION
**Works on:** City<br>**Seen with collections:** `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Percent` |  |  |  | ✓ | `25` |  |

### EFFECT_CITY_ADJUST_PROJECT_PRODUCTION_PER_LEGACY_POINT
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `LegacyPathType` |  |  |  | ✓ | `LEGACY_PATH_MODERN_MILITARY` |  |
| `Percent` |  |  |  | ✓ | `10` |  |
| `ProjectType` |  |  |  | ✓ | `PROJECT_OPERATION_IVY` |  |

### EFFECT_CITY_ADJUST_RANDOM_EVENT_CONSTRUCTIBLE_YIELD
**Works on:** City<br>**Seen with collections:** `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |
| `ConstructibleType` |  |  |  | ✓ | `IMPROVEMENT_WATER_PUPPET_THEATER` |  |
| `Tooltip` |  |  |  | ✓ | `LOC_IMPROVEMENT_WATER_PUPPET_THEATER_NAME` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_CULTURE` |  |

### EFFECT_CITY_ADJUST_RAZE_RATE
**Works on:** City<br>**Seen with collections:** `COLLECTION_UNIT_OCCUPIED_CITY`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |

### EFFECT_CITY_ADJUST_RESOURCE_CAP
**Works on:** City, Plot<br>**Seen with collections:** `COLLECTION_ALL_CITIES`, `COLLECTION_OWNER`, `COLLECTION_PLAYER_CAPITAL_CITY`, `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No |  | ✓ | `1` | Increased Capacity |

### EFFECT_CITY_ADJUST_RESOURCE_CAP_PER_SUZERAIN
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |

### EFFECT_CITY_ADJUST_SPECIFIC_CONSTRUCTIBLE_MAINTENANCE
**Works on:** City<br>**Seen with collections:** `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1, 1` |  |
| `Tag` |  |  |  | ✓ | `WAREHOUSE` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_HAPPINESS, YIELD_GOLD` |  |

### EFFECT_CITY_ADJUST_SUZERAIN_OF_CONSTRUCTIBLE_YIELD
**Works on:** City<br>**Seen with collections:** `COLLECTION_ALL_CITIES`<br>**Use only one of:** `Tooltip` / `PercentMultiplier`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `2` |  |
| `ConstructibleType` |  |  |  | ✓ | `BUILDING_PARTHENON` |  |
| `PercentMultiplier` |  |  |  |  | `0` | Never used together with `Tooltip` |
| `Tooltip` |  |  |  |  | `LOC_QUARTER_ACROPOLIS_NAME` | Never used together with `PercentMultiplier` |
| `YieldType` |  |  |  | ✓ | `YIELD_GOLD` |  |

### EFFECT_CITY_ADJUST_TOTAL_DISTRICT_HEALTH
**Works on:** City<br>**Seen with collections:** `COLLECTION_UNIT_OCCUPIED_CITY`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `10` |  |

### EFFECT_CITY_ADJUST_TOWN_UPGRADE_DISCOUNT
**Works on:** City<br>**Seen with collections:** `COLLECTION_PLAYER_CITIES`<br>**Use only one of:** `RemoveCapturePenalty` / `Percent`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Percent` |  |  |  |  | `50` | Never used together with `RemoveCapturePenalty` |
| `RemoveCapturePenalty` |  |  |  |  | `1` | Never used together with `Percent` |

### EFFECT_CITY_ADJUST_TRADE_ROUTE_RANGE
**Works on:** City<br>**Seen with collections:** `COLLECTION_ALL_CITIES`, `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No |  | ✓ | `5` | Increased Distance |
| `DomainType` | text | No |  |  | `DOMAIN_LAND` | Is this boost to land routes or sea routes |
| `Tooltip` |  |  |  |  | `LOC_CIVIC_RED_SLIP_NAME` |  |

### EFFECT_CITY_ADJUST_TRADE_ROUTE_RANGE_PER_SUZERAIN_OF
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No |  | ✓ | `5` | Increased Distance |
| `CityStateType` |  |  |  | ✓ | `ECONOMIC` |  |
| `DomainType` | text | No |  | ✓ | `DOMAIN_LAND` | Is this boost to land routes or sea routes |

### EFFECT_CITY_ADJUST_TRADE_YIELD
**Works on:** City<br>**Seen with collections:** `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Percent` |  |  |  | ✓ | `25` |  |
| `Tooltip` |  |  |  |  | `LOC_TREE_ATTRIBUTE_ECONOMIC` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_GOLD` |  |

### EFFECT_CITY_ADJUST_UNHAPPINESS_EFFECT
**Works on:** City<br>**Seen with collections:** `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `UnhappinessEffect` |  | Yes |  | ✓ | `PlagueUnrest` | Which unhappiness effect to apply |

### EFFECT_CITY_ADJUST_UNIT_DOMAIN_PRODUCTION
**Works on:** City<br>**Seen with collections:** `COLLECTION_UNIT_OCCUPIED_CITY`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `DomainType` |  |  |  | ✓ | `DOMAIN_LAND` |  |
| `Percent` |  |  |  | ✓ | `15` |  |

### EFFECT_CITY_ADJUST_UNIT_PRODUCTION
**Works on:** City, Plot<br>**Seen with collections:** `COLLECTION_ALL_CITIES`, `COLLECTION_OWNER`, `COLLECTION_PLAYER_CAPITAL_CITY`, `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `AllowUniqueOverride` |  |  |  |  | `1` |  |
| `Amount` | int | No |  |  | `2` |  |
| `Apply` |  |  |  |  | `Rate` |  |
| `Description` |  |  |  |  | `LOC_MOD_ANJUVANNAM_SEA_UNIT_RATE_DESCRIPTION` |  |
| `Domain` | text | No |  |  | `DOMAIN_LAND` | Uses the Domain types, which are not in a database definition.  Can be combined with UnitClass.  Be careful of mutually exclusive class and domains which could result in applying to no units |
| `Percent` | int | No |  | ✓ | `-40` | Seen scaled with `LinearScaleFromDefaultHandicap` (40, HANDICAP_UNITS) |
| `Tooltip` |  |  |  |  | `LOC_TRADITION_GREAT_AND_MOST_FORTUNATE_NAVY_NAME` |  |
| `UnitClass` | text | No |  |  | `UNIT_CLASS_CREATE_TOWN` | Uses UNIT_CLASS vocabulary.  Unit class can specify a number of units, and can be combined with Domain.  Be careful of mutually exclusive class and domains which could result in applying to no units |
| `UnitCoreClass` | text | No |  |  | `CORE_CLASS_MILITARY` | Uses UNIT_CORE_CLASS vocabulary.  Unit core class can specify a number of units, and can be combined with Domain.  Be careful of mutually exclusive class and domains which could result in applying to no units |
| `UnitTag` |  |  |  |  | `UNIT_CLASS_NAVAL` |  |
| `UnitType` | database | No |  |  | `UNIT_ARCHER` | Unit type.  As a specific unit, this will override the UnitClass and Domain<br>Kind: `KIND_UNIT` |
| `YieldType` |  |  |  |  | `YIELD_PRODUCTION` |  |

### EFFECT_CITY_ADJUST_UNIT_PRODUCTION_MOD_PER_SETTLEMENT
**Works on:** City<br>**Seen with collections:** `COLLECTION_PLAYER_CAPITAL_CITY`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Percent` | int | No |  | ✓ | `3` |  |
| `Towns` |  |  |  | ✓ | `1` |  |
| `UnitClass` | text | No |  | ✓ | `CORE_CLASS_MILITARY` | Uses UNIT_CLASS vocabulary.  Unit class can specify a number of units, and can be combined with Domain.  Be careful of mutually exclusive class and domains which could result in applying to no units |

### EFFECT_CITY_ADJUST_UNIT_PRODUCTION_PER_GREAT_WORK
**Works on:** Plot<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Percent` | int | No |  | ✓ | `25` |  |
| `UnitTag` | text | No |  | ✓ | `UNIT_CLASS_COMBAT` | Uses TAG vocabulary.  Tag can specify a number of units. Do not use with UnitType, UnitClass, or Domain |

### EFFECT_CITY_ADJUST_UNIT_PRODUCTION_PER_RESOURCE
**Works on:** City<br>**Seen with collections:** `COLLECTION_ALL_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Percent` | int | No |  | ✓ | `20` |  |
| `ResourceType` | database | No |  | ✓ | `RESOURCE_SALT` | Kind: `KIND_RESOURCE` |
| `UnitTag` | text | No |  |  | `UNIT_CLASS_RELIGIOUS` | Will search for the best unit with UnitTag available to the Player. Can work in conjunction with Domain. |

### EFFECT_CITY_ADJUST_UNIT_PRODUCTION_PER_SLOTTED_RESOURCE
**Works on:** City<br>**Seen with collections:** `COLLECTION_ALL_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Domain` | text | No |  | ✓ | `DOMAIN_SEA` | Uses the Domain types, which are not in a database definition.  Can be combined with UnitClass.  Be careful of mutually exclusive class and domains which could result in applying to no units |
| `Percent` | int | No |  | ✓ | `5` |  |
| `ResourceType` | database | No |  | ✓ | `RESOURCE_CITRUS` | Kind: `KIND_RESOURCE` |

### EFFECT_CITY_ADJUST_WONDER_PRODUCTION
**Works on:** City, Plot<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_PLAYER_CAPITAL_CITY`, `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Percent` |  |  |  | ✓ | `10` |  |

### EFFECT_CITY_ADJUST_WORKER_CAP
**Works on:** City, Plot<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_PLAYER_CAPITAL_CITY`, `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` | ✓ | `1` |  |

### EFFECT_CITY_ADJUST_WORKER_MAINTENANCE_EFFICIENCY
**Works on:** City<br>**Seen with collections:** `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Percent` |  |  |  | ✓ | `10` |  |
| `Tooltip` |  |  |  |  | `LOC_TRADITION_KAMBU_MERA_NAME` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_FOOD,YIELD_HAPPINESS` |  |

### EFFECT_CITY_ADJUST_WORKER_YIELD
**Works on:** City<br>**Seen with collections:** `COLLECTION_ALL_CITIES`, `COLLECTION_PLAYER_CAPITAL_CITY`, `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `2` |  |
| `Description` |  |  |  |  | `LOC_MOD_NOTRE_DAME_GOLDEN_AGE_SPECIALIST_DESCRIPTION` |  |
| `Tooltip` |  |  |  |  | `LOC_TRAIT_LEADER_CONFUCIUS_ABILITY_NAME` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_SCIENCE` |  |

### EFFECT_CITY_ADJUST_YIELD
**Works on:** City<br>**Seen with collections:** `COLLECTION_ALL_CITIES`, `COLLECTION_PLAYER_CAPITAL_CITY`, `COLLECTION_PLAYER_CITIES`, `COLLECTION_UNIT_OCCUPIED_CITY`<br>**Use only one of:** `Percent` / `Amount`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  |  | `2` | Seen scaled with `ScaleByGameAge` (100)<br>Never used together with `Percent` |
| `Apply` |  |  |  |  | `Rate` |  |
| `Percent` |  |  |  |  | `-20` | Seen scaled with `LinearScaleFromDefaultHandicap` (20, HANDICAP_CULTURE)<br>Never used together with `Amount` |
| `PercentMultiplier` |  |  |  |  | `0` |  |
| `Tooltip` |  |  |  |  | `LOC_DIPLOMACY_PROJECT_LOCAL_FESTIVALS_NAME` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_CULTURE` |  |

### EFFECT_CITY_ADJUST_YIELDS_PER_SETTLEMENT_OVER_CAP
**Works on:** City<br>**Seen with collections:** `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  | Yes |  | ✓ | `5` | The amount to reduce the yields |
| `MaxReduction` |  | No | `1000` | ✓ | `35` | The maximum reduction in yields |
| `ScaleByAge` |  |  |  | ✓ | `0` |  |
| `YieldTypes` |  | Yes |  | ✓ | `YIELD_HAPPINESS` | A list of the yields to affect by this reduction |

### EFFECT_CITY_ADJUST_YIELD_CONVERSION
**Works on:** City<br>**Seen with collections:** `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `FromYieldType` |  |  |  | ✓ | `YIELD_CULTURE` |  |
| `Percent` |  |  |  | ✓ | `25` |  |
| `ToYieldType` |  |  |  | ✓ | `YIELD_SCIENCE` |  |
| `Tooltip` |  |  |  |  | `LOC_TRAIT_LEADER_CATHERINE_ABILITY_NAME` |  |

### EFFECT_CITY_ADJUST_YIELD_PER_ACTIVE_TRADITION
**Works on:** City, Plot<br>**Seen with collections:** `COLLECTION_ALL_CITIES`, `COLLECTION_OWNER`, `COLLECTION_PLAYER_CAPITAL_CITY`, `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `2` | Seen scaled with `ScaleByGameAge` (100) |
| `CivUnique` |  |  |  | ✓ | `1` |  |
| `Invert` |  |  |  |  | `0` |  |
| `PercentMultiplier` |  |  |  |  | `0` |  |
| `Tooltip` |  |  |  |  | `LOC_MEMENTO_LAFAYETTE_TRICOLOUR_COCKADE_NAME` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_CULTURE` |  |

### EFFECT_CITY_ADJUST_YIELD_PER_ATTRIBUTE
**Works on:** City<br>**Seen with collections:** `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | Yes |  | ✓ | `1` |  |
| `AttributeType` | database | Yes |  | ✓ | `ATTRIBUTE_EXPANSIONIST` | Kind: `KIND_ATTRIBUTE` |
| `YieldType` | database | Yes |  | ✓ | `YIELD_FOOD` | Kind: `KIND_YIELD` |

### EFFECT_CITY_ADJUST_YIELD_PER_AVAILABLE_RESOURCE_TYPE
**Works on:** City<br>**Seen with collections:** `COLLECTION_ALL_CAPITAL_CITIES`, `COLLECTION_ALL_CITIES`<br>**Use only one of:** `Percent` / `PercentMultiplier`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |
| `Percent` |  |  |  |  | `1` | Never used together with `PercentMultiplier` |
| `PercentMultiplier` |  |  |  |  | `0` | Never used together with `Percent` |
| `ResourceType` |  |  |  | ✓ | `RESOURCE_GOLD` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_GOLD` |  |

### EFFECT_CITY_ADJUST_YIELD_PER_CITY_STATE_TRADE_ROUTE
**Works on:** City<br>**Seen with collections:** `COLLECTION_ALL_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | Yes |  | ✓ | `2` |  |
| `YieldType` | database | Yes |  | ✓ | `YIELD_CULTURE` | Kind: `KIND_YIELD` |

### EFFECT_CITY_ADJUST_YIELD_PER_COMMANDER_LEVEL
**Works on:** City<br>**Seen with collections:** `COLLECTION_PLAYER_CAPITAL_CITY`, `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  | No |  | ✓ | `-1` | The amount to add to the yield |
| `YieldType` |  | No |  | ✓ | `YIELD_HAPPINESS` | The type of yield to modify. |

### EFFECT_CITY_ADJUST_YIELD_PER_CONNECTED_CITY
**Works on:** City<br>**Seen with collections:** `COLLECTION_ALL_CITIES`, `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_DIPLOMACY` |  |

### EFFECT_CITY_ADJUST_YIELD_PER_GREAT_WORK
**Works on:** City<br>**Seen with collections:** `COLLECTION_ALL_CITIES`, `COLLECTION_PLAYER_CITIES`<br>**Use only one of:** `Amount` / `MaxPercent`<br>**Use only one of:** `Percent` / `Amount`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` |  | `2` | Seen scaled with `ScaleByGameAge` (100)<br>Never used together with `Percent`, `MaxPercent` |
| `MaxPercent` |  |  |  |  | `20` | Never used together with `Amount` |
| `Percent` | int | No | `0` |  | `2` | Never used together with `Amount` |
| `Tooltip` |  |  |  |  | `LOC_TRAIT_LEADER_CATHERINE_ABILITY_NAME` |  |
| `YieldType` | database | No |  | ✓ | `YIELD_CULTURE` | Kind: `KIND_YIELD` |

### EFFECT_CITY_ADJUST_YIELD_PER_NUM_CITIES
**Works on:** City<br>**Seen with collections:** `COLLECTION_ALL_CITIES`, `COLLECTION_PLAYER_CAPITAL_CITY`<br>**Use only one of:** `Towns` / `DistantLands`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `2` |  |
| `Cities` |  |  |  |  | `0` |  |
| `DistantLands` |  |  |  |  | `1` | Never used together with `Towns` |
| `Tooltip` |  |  |  |  | `LOC_TRAIT_LEADER_AUGUSTUS_ABILITY_NAME` |  |
| `Towns` |  |  |  |  | `1` | Never used together with `DistantLands` |
| `YieldType` |  |  |  | ✓ | `YIELD_PRODUCTION` |  |

### EFFECT_CITY_ADJUST_YIELD_PER_NUM_TRADE_ROUTES
**Works on:** City<br>**Seen with collections:** `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `3` |  |
| `Tooltip` |  |  |  |  | `LOC_CIVIC_RED_SLIP_NAME` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_GOLD` |  |

### EFFECT_CITY_ADJUST_YIELD_PER_POPULATION
**Works on:** City<br>**Seen with collections:** `COLLECTION_PLAYER_CAPITAL_CITY`, `COLLECTION_PLAYER_CITIES`<br>**Use only one of:** `Rural` / `All`<br>**Use only one of:** `Urban` / `All`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `All` | bool | No | `Literals::False` |  | `1` | Never used together with `Urban`, `Rural` |
| `Amount` |  |  |  | ✓ | `1` |  |
| `Divisor` |  |  |  | ✓ | `2` |  |
| `Rural` | bool | No | `Literals::False` |  | `0` | Never used together with `All` |
| `Tooltip` |  |  |  | ✓ | `LOC_TRADITION_QUIPU_NAME` |  |
| `Urban` | bool | No | `Literals::False` |  | `1` | Never used together with `All` |
| `YieldType` | database | Yes |  | ✓ | `YIELD_GOLD` | Kind: `KIND_YIELD` |

### EFFECT_CITY_ADJUST_YIELD_PER_RESOURCE
**Works on:** City, Plot<br>**Seen with collections:** `COLLECTION_ALL_CAPITAL_CITIES`, `COLLECTION_ALL_CITIES`, `COLLECTION_OWNER`, `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` | Seen scaled with `ScaleByGameAge` (100) |
| `PercentMultiplier` |  |  |  | ✓ | `0` |  |
| `ResourceType` |  |  |  |  | `RESOURCE_COTTON` |  |
| `Tooltip` |  |  |  |  | `LOC_TRADITION_SALES_AND_TRADE_NAME` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_GOLD` |  |

### EFFECT_CITY_ADJUST_YIELD_PER_RESOURCE_CLASS
**Works on:** City<br>**Seen with collections:** `COLLECTION_ALL_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |
| `ResourceClassType` |  |  |  | ✓ | `RESOURCECLASS_TREASURE` |  |
| `Tooltip` |  |  |  |  | `LOC_QUARTER_HAVEN_NAME` |  |
| `Unassigned` |  |  |  |  | `1` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_GOLD` |  |

### EFFECT_CITY_ADJUST_YIELD_PER_SURPLUS_HAPPINESS
**Works on:** City, Plot<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_PLAYER_CAPITAL_CITY`, `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |
| `Divisor` |  |  |  | ✓ | `5` |  |
| `Tooltip` |  |  |  |  | `LOC_TRAIT_LEADER_ASHOKA_ABILITY_NAME` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_FOOD` |  |

### EFFECT_CITY_ADJUST_YIELD_PER_SUZERAIN
**Works on:** City<br>**Seen with collections:** `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `2` |  |
| `Tooltip` |  |  |  |  | `LOC_TRAIT_LEADER_TECUMSEH_ABILITY_NAME` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_HAPPINESS` |  |

### EFFECT_CITY_ADJUST_YIELD_PER_SUZERAINED_CITY_STATE_TYPE
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |
| `CityStateType` |  |  |  | ✓ | `EXPANSIONIST` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_FOOD` |  |

### EFFECT_CITY_ADJUST_YIELD_PER_UNDER_SETTLEMENT_CAP
**Works on:** City<br>**Seen with collections:** `COLLECTION_PLAYER_CAPITAL_CITY`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | Yes |  | ✓ | `10` |  |
| `YieldType` | database | Yes |  | ✓ | `YIELD_SCIENCE, YIELD_CULTURE` | Kind: `KIND_YIELD` |

### EFFECT_CITY_ADJUST_YIELD_PER_UNLOCKED_PROGRESSION_TREE_NODE
**Works on:** City<br>**Seen with collections:** `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `2` | Seen scaled with `ScaleByGameAge` (100) |
| `SystemType` |  |  |  | ✓ | `SYSTEM_CULTURE` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_SCIENCE` |  |

### EFFECT_CITY_ADJUST_YIELD_WITH_DECAY
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Percent` |  |  |  | ✓ | `100` |  |
| `Scale` |  | No |  | ✓ | `1` | Whether or not to scale TurnDecayPercent by game speed |
| `TurnDecayPercent` |  | No |  | ✓ | `5` | The percentage of the yield removed each turn |
| `YieldType` |  | No |  | ✓ | `YIELD_FOOD, YIELD_PRODUCTION` | The yield type to grant |

### EFFECT_CITY_DAMAGE_CONSTRUCTIBLES
**Works on:** City<br>**Seen with collections:** `COLLECTION_ANY_CITY_AT_STORY`, `COLLECTION_CITIES_FOLLOWING_OWNER_RELIGION`, `COLLECTION_PLAYER_CAPITAL_CITY`, `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  | No | `1` | ✓ | `3` | Number of constructibles to damage |
| `DamageType` |  | No | `DISASTER` | ✓ | `UNHAPPINESS` | What caused the damage, valid options are UNHAPPINESS, STARVATION, PILLAGE and DISASTER. |

### EFFECT_CITY_GRANT_FREE_BUILDING
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `1` | ✓ | `1` | Range: 1 to … |

### EFFECT_CITY_GRANT_GREAT_WORK
**Works on:** City, Plot<br>**Seen with collections:** `COLLECTION_ALL_CITIES`, `COLLECTION_OWNER`, `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |
| `ObjectType` |  |  |  |  | `GREATWORKOBJECT_WRITING` |  |

### EFFECT_CITY_GRANT_NATURAL_YIELDS
**Works on:** City<br>**Seen with collections:** `COLLECTION_PLAYER_CITIES`<br>**Use only one of:** `MinorRivers` / `TerrainTypes`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `MinorRivers` |  |  |  |  | `1` | Never used together with `TerrainTypes` |
| `TerrainTypes` |  |  |  |  | `TERRAIN_NAVIGABLE_RIVER` | Never used together with `MinorRivers` |
| `Tooltip` |  |  |  | ✓ | `LOC_TRAIT_KHMER_ABILITY_NAME` |  |

### EFFECT_CITY_GRANT_UNIT
**Works on:** City, Plot<br>**Seen with collections:** `COLLECTION_ALL_CITIES`, `COLLECTION_CITIES_FOLLOWING_OWNER_RELIGION`, `COLLECTION_OWNER`, `COLLECTION_OWNER_CITY_NEAREST_STORY`, `COLLECTION_PLAYER_CAPITAL_CITY`, `COLLECTION_PLAYER_CITIES`, `COLLECTION_PLAYER_INFECTED_CITIES`<br>**Use only one of:** `DistrictType` / `Amount`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `AllowUniqueOverride` |  |  |  |  | `1` |  |
| `Amount` |  |  |  |  | `1` | Never used together with `DistrictType` |
| `AttemptToForceSea` |  |  |  |  | `1` |  |
| `DefaultUnitType` |  |  |  |  | `UNIT_KALIA` |  |
| `DistrictType` |  |  |  |  | `DISTRICT_URBAN` | Never used together with `Amount` |
| `DomainType` |  |  |  |  | `DOMAIN_LAND` |  |
| `TreasureAmount` |  |  |  |  | `2` |  |
| `UnitTag` |  |  |  |  | `UNIT_CLASS_MELEE` |  |
| `UnitType` |  |  |  |  | `UNIT_SETTLER` |  |

### EFFECT_CITY_GRANT_WAREHOUSE_YIELD
**Works on:** City<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Tooltip` |  |  |  |  | `LOC_TRADITION_CERRO_RICO_NAME` |  |
| `WarehouseYieldChange` |  |  |  | ✓ | `EconomicAttributeHomelandsResourceGold` |  |

### EFFECT_CITY_GRANT_YIELD
**Works on:** City<br>**Seen with collections:** `COLLECTION_PLAYER_CAPITAL_CITY`, `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `100` | Seen scaled with `ScaleByGameAge` (100) |
| `YieldType` |  |  |  | ✓ | `YIELD_CULTURE` |  |

### EFFECT_CITY_GRANT_YIELD_DISCOVERY
**Works on:** City<br>**Seen with collections:** `COLLECTION_OWNER_CITY_NEAREST_STORY`, `COLLECTION_PLAYER_CAPITAL_CITY`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `MultiplierType` |  |  |  | ✓ | `REWARD_TYPE_MINOR` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_PRODUCTION` |  |

### EFFECT_CITY_GRANT_YIELD_PER_POP_DEFENSE_CONSTRUCTED
**Works on:** City<br>**Seen with collections:** `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `25` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_CULTURE` |  |

### EFFECT_CITY_TRANSFER_OWNER
**Works on:** City<br>**Seen with collections:** `COLLECTION_ANY_CITY_AT_STORY`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `TransferType` |  | Yes | `NO_TRANSFER_TYPE` | ✓ | `BY_REVOLT` | The type of transfer that is being applied. |

### EFFECT_CITY_UNLOCK_PROJECT
**Works on:** City<br>**Seen with collections:** `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ProjectType` |  |  |  | ✓ | `PROJECT_TOWN_GRANARY` |  |

### EFFECT_CONSTRUCTIBLE_ADJUST_GREAT_WORK_SLOTS
**Works on:** Constructibles<br>**Seen with collections:** `COLLECTION_PLAYER_CONSTRUCTIBLES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  | No |  | ✓ | `1` | The number of slots to add (negative to remove). |

### EFFECT_DAE_ADJUST_SETTLEMENT_YIELD
**Works on:** DiplomacyAE<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Percent` |  |  |  | ✓ | `-20` |  |
| `YieldType` | database | No | `NO_YIELD` | ✓ | `YIELD_FOOD` |  |

### EFFECT_DAE_COMPLETE_GRANT_FAVORS_GRIEVANCES
**Works on:** DiplomacyAE<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `EventType` | text | No |  |  | `GRIEVANCE_FROM_REJECTED_ENDEAVOR` | The event to show in the relationship record |
| `GrievancesAmount` | int | No | `0` | ✓ | `1` |  |

### EFFECT_DAE_COMPLETE_IMPROVE_TRADE_RELATIONS
**Works on:** DiplomacyAE<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `1` | ✓ | `1` | Denotes how many additional trade routes the player can establish with the taget player. |

### EFFECT_DAE_COOPERATIVE_ATTACH_MODIFIER
**Works on:** DiplomacyAE<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `InitialPlayerAccept` |  | No |  | ✓ | `PLAYER_DIPLOMACY_LOCAL_FESTIVALS_INITIAL_PLAYER_ACCEPT` | Modifier to give to the initial player if the target selects accept |
| `InitialPlayerSupport` |  | No |  |  | `PLAYER_DIPLOMACY_LOCAL_FESTIVALS_SUPPORT` | Modifier to give to the initial player if the target selects support |
| `TargetPlayerAccept` |  | No |  | ✓ | `PLAYER_DIPLOMACY_LOCAL_FESTIVALS_TARGET_PLAYER_ACCEPT` | Modifier to give to the target player if the target selects accept |
| `TargetPlayerSupport` |  | No |  |  | `PLAYER_DIPLOMACY_LOCAL_FESTIVALS_SUPPORT` | Modifier to give to the target player if the target selects support |

### EFFECT_DAE_DESCRIBE_GRANT_COOPERATIVE_YIELD
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `8` |  |
| `EnvoyMultAmount` |  |  |  | ✓ | `8` |  |
| `TargetAmount` |  |  |  | ✓ | `4` |  |
| `TargetEnvoyMultAmount` |  |  |  | ✓ | `4` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_FOOD` |  |

### EFFECT_DAE_DESCRIBE_GRANT_FAVORS_GRIEVANCES
**Works on:** DiplomacyAE<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `GrievancesAmount` | int | No | `0` | ✓ | `1` |  |

### EFFECT_DAE_DESCRIBE_IMPROVE_TRADE_RELATIONS
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `1` | ✓ | `1` | Denotes how many additional trade routes the player can establish with the taget player. |

### EFFECT_DAE_ESPIONAGE_ADJUST_CITY_CONSTRUCTIBLE_PRODUCTION
**Works on:** DiplomacyAE<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ConstructibleType` |  | No |  | ✓ | `BUILDING_LAUNCH_PAD` | The construtible type to change production for |
| `Percent` |  |  |  | ✓ | `-50` |  |

### EFFECT_DAE_ESPIONAGE_ADJUST_CITY_PROJECT_PRODUCTION
**Works on:** DiplomacyAE<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Percent` |  |  |  | ✓ | `-50` |  |
| `ProjectType` |  | No |  | ✓ | `PROJECT_LAUNCH_SATELLITE` | The project type to change production for |

### EFFECT_DAE_ESPIONAGE_ATTACH_MODIFIER
**Works on:** DiplomacyAE<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `TargetEspionageActionModifierName` |  | No |  | ✓ | `PLAYER_DIPLOMACY_ESPIONAGE_MILITARY_SABOTAGE_MOD` | Modifier to give to the target player |

### EFFECT_DAE_ESPIONAGE_DESTROY_TARGET_INFRASTRUCTURE
**Works on:** DiplomacyAE<br>**Seen with collections:** `COLLECTION_OWNER`<br>**Use only one of:** `Amount` / `BuildingType`<br>**Use only one of:** `MostExpensive` / `BuildingType`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  |  | `4` | Never used together with `BuildingType` |
| `BuildingType` | int | No | `NO_CONSTRUCTIBLE` |  | `BUILDING_ANCIENT_WALLS, BUILDING_MEDIEVAL_WALLS` | Never used together with `MostExpensive`, `Amount` |
| `DestroyAll` | bool | No | `False` |  | `1` | Destroy all resources of the selected class type, rather than only 1 |
| `MostExpensive` |  |  |  |  | `1` | Never used together with `BuildingType` |

### EFFECT_DAE_ESPIONAGE_DESTROY_TARGET_INFRASTRUCTURE_WITH_RESOURCE_TYPE
**Works on:** DiplomacyAE<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `DestroyAll` | bool | No | `False` | ✓ | `1` | Destroy all resources of the selected class type, rather than only 1 |
| `ResourceClassType` | int | No | `NO_RESOURCECLASS` | ✓ | `RESOURCECLASS_TREASURE` |  |

### EFFECT_DAE_ESPIONAGE_SPAWN_TREASURE_FLEET
**Works on:** DiplomacyAE<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  |  | `2` |  |

### EFFECT_DAE_ESPIONAGE_STEAL_TREE_NODE
**Works on:** DiplomacyAE<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `SystemType` | database | No |  | ✓ | `SYSTEM_TECH` | The system type for the node to steal, e.g SYSTEM_CULTURE or SYSTEM_TECH<br>Kind: `KIND_SYSTEM` |

### EFFECT_DAE_FREE_CAPTURED_COMMANDER_CHANGE_INITIATOR_GOLD
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `RemoveGold` |  |  |  |  | `1` |  |

### EFFECT_DAE_GRANT_COOPERATIVE_YIELD_SUPPORT_BASE_PER_TURN
**Works on:** DiplomacyAE<br>**Seen with collections:** `COLLECTION_OWNER`<br>**Use only one of:** `SupportAmount` / `Percent`<br>**Use only one of:** `SupportAmount` / `TargetPercent`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` |  | `0` | Once applied, base amount of yield given to player that started the action, per turn. |
| `AyalyzeNumTurns` | int | No | `8` | ✓ | `10` | The number of turns the project expects to run so the analyzer can come up with a realistic value. |
| `BoostedSupportAmount` | int | No | `0` |  | `14` | Once applied, additional amount added to the base amount of yield given to target player, per turn. |
| `Percent` | int | No | `0` |  | `0` | Once applied, percentage modification of yield given to player that started the action, per turn.<br>Never used together with `SupportAmount` |
| `SupportAmount` | int | No | `0` |  | `4` | Once applied, base amount of yield given to target player, per turn.<br>Never used together with `TargetPercent`, `Percent` |
| `TargetPercent` | int | No | `0` |  | `-10` | Once applied, percentage modification of yield given to target player, per turn.<br>Never used together with `SupportAmount` |
| `Tooltip` |  |  |  | ✓ | `LOC_DIPLOMACY_PROJECT_SABOTAGE_TREASURY_NAME` |  |
| `YieldType` | database | No |  | ✓ | `YIELD_GOLD` | Yield type that will be modified.<br>Kind: `KIND_YIELD` |

### EFFECT_DAE_GRANT_YIELD_PER_RELATIONSHIP
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `AdjustByGameSpeed` |  |  |  | ✓ | `1` |  |
| `Amount` |  |  |  | ✓ | `5` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_CULTURE` |  |

### EFFECT_DAE_TARGET_ATTACH_MODIFIER
**Works on:** DiplomacyAE<br>**Seen with collections:** `COLLECTION_OWNER`<br>**Use only one of:** `SupportEffectIsRemovable` / `TargetPlayerAccept`<br>**Use only one of:** `TargetPlayerSupport` / `TargetPlayerAccept`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `SupportEffectIsRemovable` |  |  |  |  | `0` | Never used together with `TargetPlayerAccept` |
| `TargetPlayerAccept` |  | No |  |  | `PLAYER_DIPLOMACY_OPEN_BORDERS_TARGET_PLAYER_ACCEPT` | Modifier to give to the target player if the target selects accept<br>Never used together with `SupportEffectIsRemovable`, `TargetPlayerSupport` |
| `TargetPlayerSupport` |  | No |  |  | `PLAYER_DIPLOMACY_GRANT_POLICY_SLOT_COMPLETE` | Modifier to give to the target player if the target selects support<br>Never used together with `TargetPlayerAccept` |

### EFFECT_DAE_TRADE_MAP
**Works on:** DiplomacyAE<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `CapitalRadius` |  | No |  | ✓ | `1` | Radius to reveal around the target players capital |
| `CityRadius` |  | No |  |  | `1` | Radius to reveal around the target players cities |
| `TownRadius` |  | No |  |  | `1` | Radius to reveal around the target players towns |

### EFFECT_DIPLOMACY_ADJUST_CITY_YIELD_PER_PLAYER_RELATIONSHIP
**Works on:** City<br>**Seen with collections:** `COLLECTION_PLAYER_CAPITAL_CITY`, `COLLECTION_PLAYER_CITIES`<br>**Use only one of:** `UseAlliances` / `RelationshipType`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Percent` | int | No | `0` | ✓ | `-5` | Percent can be positive to give yields |
| `RelationshipType` |  | No |  |  | `PLAYER_RELATIONSHIP_HOSTILE` | Relationship with another player<br>Never used together with `UseAlliances` |
| `Tooltip` |  |  |  |  | `LOC_TRADITION_NO_ETERNAL_ALLIES_NAME` |  |
| `UseAlliances` | bool | No | `False` |  | `1` | If it is a relationship type or alliance<br>Never used together with `RelationshipType` |
| `YieldType` | database | No |  | ✓ | `YIELD_GOLD` | City level yields<br>Kind: `KIND_YIELD` |

### EFFECT_DIPLOMACY_ADJUST_DIPLOMATIC_ACTION_TOKEN_BONUS
**Works on:** Narrative, Player, Plot<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ActionType` |  | No |  | ✓ | `DIPLOMACY_ACTION_DECLARE_WAR` | The action to apply the bonus support to |
| `Amount` |  |  |  | ✓ | `5` |  |
| `OnlyWhenInitiator` |  | No |  |  | `1` | Only applies when the player is the initiator of the action |
| `OnlyWhenTarget` |  | No |  |  | `1` | Only applies when the player is the target of the action. Takes precedence over OnlyWhenInitiator |

### EFFECT_DIPLOMACY_ADJUST_DIPLOMATIC_ACTION_TYPE_EFFICIENCY
**Works on:** Narrative, Player<br>**Seen with collections:** `COLLECTION_OWNER`<br>**Use only one of:** `ActionGroupType` / `ActionType`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ActionGroupType` |  | No |  |  | `DIPLOMACY_ACTION_GROUP_ESPIONAGE` | The list of diplomatic action groups this applies to.<br>Never used together with `ActionType` |
| `ActionType` |  | No |  |  | `DIPLOMACY_ACTION_GIVE_INFLUENCE_TOKEN` | The list of diplomatic action types this applies to<br>Never used together with `ActionGroupType` |
| `DistantLandsTargets` |  | No |  |  | `1` | Only apply this to distant lands diplomatic targets. Only works with single action types, not groups. |
| `Percent` |  |  |  | ✓ | `100` |  |

### EFFECT_DIPLOMACY_ADJUST_DIPLOMATIC_ACTION_TYPE_EFFICIENCY_PER_GREAT_WORK
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ActionGroupType` |  | No |  | ✓ | `DIPLOMACY_ACTION_GROUP_ENDEAVOR` | A list of Action Groups to modify. |
| `GreatWorkObjectType` |  | No |  | ✓ | `GREATWORKOBJECT_ARTIFACT` | The type of great work to count for. |
| `Percent` |  |  |  | ✓ | `10` |  |

### EFFECT_DIPLOMACY_ADJUST_DIPLOMATIC_ACTION_TYPE_EFFICIENCY_PER_SUZERAINED_CITY_STATE_TYPE
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ActionGroupType` |  | No |  | ✓ | `DIPLOMACY_ACTION_GROUP_SANCTION, DIPLOMACY_ACTION_GROUP_ENDEAVOR` | A list of Action Groups to modify. |
| `CityStateType` |  |  |  | ✓ | `DIPLOMATIC` |  |
| `Percent` |  |  |  | ✓ | `20` |  |

### EFFECT_DIPLOMACY_ADJUST_DIPLOMATIC_RESPONSE_EFFICIENCY
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`<br>**Use only one of:** `ApplyToAlliesOnly` / `ApplyToTarget`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ApplyToAlliesOnly` |  |  |  |  | `1` | Never used together with `ApplyToTarget` |
| `ApplyToTarget` |  |  |  |  | `1` | Never used together with `ApplyToAlliesOnly` |
| `Percent` |  |  |  | ✓ | `50` |  |
| `ResponseType` |  |  |  | ✓ | `DIPLOMACY_RESPONSE_REJECT` |  |

### EFFECT_DIPLOMACY_ADJUST_RELATIONSHIP_GAIN_FROM_EVENT
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `EventType` |  |  |  | ✓ | `GRIEVANCE_FROM_SANCTION` |  |
| `Percent` |  |  |  | ✓ | `-25` |  |
| `Tooltip` |  |  |  |  | `LOC_TREE_ATTRIBUTE_POLITICAL` |  |

### EFFECT_DIPLOMACY_ADJUST_RELATIONSHIP_GAIN_FROM_FIRST_MEET_RESPONSE
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Percent` |  |  |  | ✓ | `100` |  |
| `ResponseType` |  |  |  | ✓ | `PLAYER_REALATIONSHIP_FIRSTMEET_FRIENDLY` |  |
| `Tooltip` |  |  |  | ✓ | `LOC_MEMENTO_GILGAMESH_MAGIC_PLANT_NAME` |  |

### EFFECT_DIPLOMACY_ADJUST_UNIT_MAINTENANCE_PER_PLAYER_RELATIONSHIP
**Works on:** Combat<br>**Seen with collections:** `COLLECTION_UNIT_COMBAT`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No |  | ✓ | `1` | Flat amount of reduction to unit maintenance cost. Cannot go below 0. |
| `UnitTag` | text | No |  | ✓ | `UNIT_CLASS_COMBAT` | Uses TAG vocabulary.  Tag can specify a number of units. Do not use with UnitType, UnitClass, or Domain |
| `UseAlliances` | bool | No |  | ✓ | `1` | Use the number of alliances instead of the number of relationships. |

### EFFECT_DIPLOMACY_ADJUST_YIELD_PER_PLAYER_INVOLVED_ACTION
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ActionGroupType` |  |  |  | ✓ | `DIPLOMACY_ACTION_GROUP_ENDEAVOR` |  |
| `Amount` |  |  |  | ✓ | `1` | Seen scaled with `ScaleByGameAge` (100) |
| `Tooltip` |  |  |  |  | `LOC_TRAIT_LEADER_BENJAMIN_FRANKLIN_ABILITY_NAME` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_SCIENCE` |  |

### EFFECT_DIPLOMACY_ADJUST_YIELD_PER_PLAYER_RELATIONSHIP
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`<br>**Use only one of:** `Percent` / `Amount`<br>**Use only one of:** `UseAlliances` / `RelationshipType`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  | No |  |  | `4` | The amount to modify the specified yield by.<br>Seen scaled with `ScaleByGameAge` (100)<br>Never used together with `Percent` |
| `Percent` |  |  |  |  | `10` | Never used together with `Amount` |
| `RelationshipType` |  | No |  |  | `PLAYER_RELATIONSHIP_FRIENDLY` | Which diplomatic relationship type the yield modification will be based on.<br>Never used together with `UseAlliances` |
| `Tooltip` |  |  |  |  | `LOC_TREE_ATTRIBUTE_CULTURAL` |  |
| `UseAlliances` |  | No |  |  | `1` | Whether or not to count Alliances. (Leave RelationshipType blank)<br>Never used together with `RelationshipType` |
| `YieldType` |  | No |  | ✓ | `YIELD_SCIENCE` | Which yield type will get modified. |

### EFFECT_DIPLOMACY_ADJUST_YIELD_PER_SANCTIONED_PLAYER
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `5` | Seen scaled with `ScaleByGameAge` (100) |
| `YieldType` |  |  |  | ✓ | `YIELD_CULTURE` |  |

### EFFECT_DIPLOMACY_AGENDA_ON_DISPERSE_IP
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `AwardAmtType` | database | No |  | ✓ | `DIPLOMACY_AGENDA_NEG_AMT_LARGE` | Amount a relationship will change for Dispersing an IP as an enum.<br>Kind: `KIND_DIPLOMACY_AGENDA_AMOUNT_TYPE` |
| `NotifyMessage` | text | No | `LOC_NOTIFICATION_DIPLOMATIC_AGENDA_DEFAULT_MESSAGE` | ✓ | `LOC_NOTIFICATION_DIPLOMATIC_AGENDA_DEFAULT_MESSAGE` | Used as the Notification Message LOC String. |
| `NotifySummary` | text | No | `LOC_NOTIFICATION_DIPLOMATIC_AGENDA_DEFAULT_MESSAGE` | ✓ | `LOC_NOTIFICATION_DIPLOMATIC_AGENDA_DEFAULT_SUMMARY` | Used as the Notification Summary LOC String. |

### EFFECT_DIPLOMACY_AGENDA_ON_WAR_START
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `AwardAmtTypeFormal` | database | No |  | ✓ | `DIPLOMACY_AGENDA_AMT_MEDIUM` | Amount a relationship will change for a Formal War as an enum.<br>Kind: `KIND_DIPLOMACY_AGENDA_AMOUNT_TYPE` |
| `AwardAmtTypeSurprise` | database | No |  | ✓ | `DIPLOMACY_AGENDA_NEG_AMT_MEDIUM` | Amount a relationship will change for a Surprise War as an enum.<br>Kind: `KIND_DIPLOMACY_AGENDA_AMOUNT_TYPE` |
| `ModName` | text | No |  | ✓ | `LOC_DIPLOMACY_AGENDA_VERACITY_NAME` | Holds the name of the modifier using the gameeffect.  Currently just for Agendas. |
| `NotifyMessage` | text | No | `LOC_NOTIFICATION_DIPLOMATIC_AGENDA_DEFAULT_MESSAGE` | ✓ | `LOC_NOTIFICATION_DIPLOMATIC_AGENDA_DEFAULT_MESSAGE` | Used as the Notification Message LOC String. |
| `NotifySummary` | text | No | `LOC_NOTIFICATION_DIPLOMATIC_AGENDA_DEFAULT_MESSAGE` | ✓ | `LOC_NOTIFICATION_DIPLOMATIC_AGENDA_DEFAULT_SUMMARY` | Used as the Notification Summary LOC String. |
| `Tooltip` |  |  |  | ✓ | `LOC_DIPLOMACY_AGENDA_VERACITY_DESC` |  |

### EFFECT_DIPLOMACY_AGENDA_TIMED_UPDATE
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`<br>**Use only one of:** `ApplyToPlayers` / `NotifyMessage`<br>**Use only one of:** `ApplyToPlayers` / `NotifySummary`<br>**Use only one of:** `AwardAmt1` / `NotifyMessage`<br>**Use only one of:** `AwardAmt1` / `NotifySummary`<br>**Use only one of:** `ShowNotification` / `NotifyMessage`<br>**Use only one of:** `ShowNotification` / `NotifySummary`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ApplyToPlayers` | bool | No | `False` |  | `1` | Whether or not to apply this agenda to the human player<br>Never used together with `NotifySummary`, `NotifyMessage` |
| `Arg1` | text | No |  |  | `BIOME_PLAINS` | Used if a function needs a string value for a function.  Function call could know if it needs to be converted to something else. |
| `Arg2` | text | No |  |  | `BIOME_DESERT` | Used if a function needs a second string value for a function  Function call could know if it needs to be converted to something else. |
| `Arg3` | text | No |  |  | `SCIENCE` | Used if a function needs a third string value for a function  Function call could know if it needs to be converted to something else. |
| `Arg4` | text | No |  |  | `DIPLOMACY_AGENDA_INSTRUCTION_SETTLEMENT_CENTER_ONLY` | Used if a function needs a forth string value for a function  Function call could know if it needs to be converted to something else. |
| `AwardAmt1` | int | No | `0` |  | `9` | Usually you'll use AwardAmtType1 but the AwardAmt1 is if you need a custom value<br>Never used together with `NotifySummary`, `NotifyMessage` |
| `AwardAmt2` | int | No | `0` |  | `-1` | Usually you'll use AwardAmtType2 but the AwardAmt2 is if you need a custom value |
| `AwardAmtType1` | database | No |  | ✓ | `DIPLOMACY_AGENDA_NEG_AMT_MEDIUM` | Amount a relationship will change as an enum.<br>Kind: `KIND_DIPLOMACY_AGENDA_AMOUNT_TYPE` |
| `AwardAmtType2` | database | No |  |  | `DIPLOMACY_AGENDA_AMT_SMALL` | Amount a relationship will change as an enum.<br>Kind: `KIND_DIPLOMACY_AGENDA_AMOUNT_TYPE` |
| `AwardTo1` | database | No |  | ✓ | `DIPLOMACY_AGENDA_AWARD_HIGHER` | Enum for who this affects such as ...Hightest, ...Lowest, ...All<br>Kind: `KIND_DIPLOMACY_AGENDA_AWARD_TO_TYPE` |
| `AwardTo2` | database | No |  |  | `DIPLOMACY_AGENDA_AWARD_NONE` | Enum for who this affects such as ...Hightest, ...Lowest, ...All<br>Kind: `KIND_DIPLOMACY_AGENDA_AWARD_TO_TYPE` |
| `FirstMeetDelay` | int | No | `20` | ✓ | `20` | The number of turns that must pass after a first meet before this Agenda will start being checked. |
| `ModName` | text | No |  | ✓ | `LOC_DIPLOMACY_AGENDA_DESERT_OF_THE_WARRIOR_QUEEN_NAME` | Holds the name of the modifier using the gameeffect.  Currently just for Agendas. |
| `NotifyMessage` | text | No | `LOC_NOTIFICATION_DIPLOMATIC_AGENDA_DEFAULT_MESSAGE` |  | `LOC_NOTIFICATION_DIPLOMATIC_AGENDA_DEFAULT_MESSAGE` | Used as the Notification Message LOC String.<br>Never used together with `ShowNotification`, `ApplyToPlayers`, `AwardAmt1` |
| `NotifySummary` | text | No | `LOC_NOTIFICATION_DIPLOMATIC_AGENDA_DEFAULT_MESSAGE` |  | `LOC_NOTIFICATION_DIPLOMATIC_AGENDA_DEFAULT_SUMMARY` | Used as the Notification Summary LOC String.<br>Never used together with `ShowNotification`, `ApplyToPlayers`, `AwardAmt1` |
| `ShowNotification` | bool | No | `True` |  | `0` | Whether or not to show a notification for this agenda<br>Never used together with `NotifySummary`, `NotifyMessage` |
| `Tooltip` |  |  |  | ✓ | `LOC_DIPLOMACY_AGENDA_DESERT_OF_THE_WARRIOR_QUEEN_DESC` |  |
| `UpdateFreq` | int | No | `10` | ✓ | `10` | Once the Agenda has passed FirstMeetDelay how many turns between running this. |
| `WeightType` | database | No |  | ✓ | `DIPLOMACY_AGENDA_COMPARE_BIOMES` | Weighting used to determine who should be affected.<br>Kind: `KIND_DIPLOMACY_AGENDA_WEIGHTING_TYPE` |

### EFFECT_DIPLOMACY_GRANT_DIPLOMATIC_ACTION
**Works on:** Player, Plot<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ActionType` |  |  |  | ✓ | `DIPLOMACY_ACTION_CULTURAL_EXCHANGE` |  |

### EFFECT_DIPLOMACY_SET_NO_LIMIT_FOR_ENDEAVOR_TYPES_WITH_ALLIES
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Value` |  |  |  | ✓ | `1` |  |

### EFFECT_DISTRICT_ADJUST_FORTIFIED_COMBAT_STRENGTH
**Works on:** District<br>**Seen with collections:** `COLLECTION_PLAYER_DISTRICTS`, `COLLECTION_UNIT_OCCUPIED_DISTRICT`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `10` |  |
| `Tooltip` |  |  |  |  | `LOC_TRADITION_COMMUNE_NAME` |  |

### EFFECT_DISTRICT_ADJUST_HEAL_PER_TURN
**Works on:** District<br>**Seen with collections:** `COLLECTION_PLAYER_DISTRICTS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `15` |  |

### EFFECT_DISTRICT_ADJUST_TOTAL_HEALTH
**Works on:** District<br>**Seen with collections:** `COLLECTION_PLAYER_CAPITAL_CITY_DISTRICTS`, `COLLECTION_PLAYER_DISTRICTS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `25` |  |

### EFFECT_ELEVATE_INDEPENDENT
**Works on:** DiplomacyAE<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  |  | `6` |  |

### EFFECT_ENABLE_RELIGION_AUTO_SPREAD_CONQUERED
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Enable` |  |  |  | ✓ | `1` |  |

### EFFECT_ENABLE_RELIGION_AUTO_SPREAD_FOREIGN_HEMISPHERE
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Enable` |  |  |  | ✓ | `1` |  |

### EFFECT_ENABLE_RELIGION_AUTO_SPREAD_TRADE_ROUTE
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Enable` |  |  |  | ✓ | `1` |  |

### EFFECT_GRANT_ALL_PLAYERS_FAVORS_GRIEVANCES
**Works on:** Narrative, Plot<br>**Seen with collections:** `COLLECTION_OWNER`<br>**Use only one of:** `FavorsAmount` / `GrievancesAmount`<br>**Use only one of:** `GrievancesAmount` / `FavorsEventType`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `FavorsAmount` | int | No | `0` |  | `20` | FavorAmount can be used in place of Amount<br>Never used together with `GrievancesAmount` |
| `FavorsEventType` | database | No |  |  | `FAVOR_FROM_WONDER` | Favor Event Type related to the Favor Amount.  Defaults to FAVOR_FROM_PROJECT<br>Kind: `KIND_DIPLOMACY_FAVOR_GRIEVANCE_EVENT`<br>Never used together with `GrievancesAmount` |
| `GrievancesAmount` | int | No | `0` |  | `20` | Never used together with `FavorsAmount`, `FavorsEventType` |
| `GrievancesEventType` | database | No |  |  | `GRIEVANCE_FROM_STORYLET` | Grievance Event Type related to the Grievance Amount.  Defaults to GRIEVANCE_FROM_PROJECT<br>Kind: `KIND_DIPLOMACY_FAVOR_GRIEVANCE_EVENT` |

### EFFECT_GRANT_BUILDING_IN_CITY_ADJACENT_TO_TERRAIN
**Works on:** Plot<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `AdjacentTerrainType` |  |  |  | ✓ | `TERRAIN_COAST` |  |
| `BuildingType` |  |  |  | ✓ | `BUILDING_ANCIENT_WALLS` |  |

### EFFECT_GRANT_CITY_YIELD_BIOME
**Works on:** City<br>**Seen with collections:** `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `25` |  |
| `BiomeType` |  |  |  | ✓ | `BIOME_TROPICAL` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_CULTURE` |  |

### EFFECT_GRANT_COMBAT_ADJACENCY
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Enable` |  |  |  | ✓ | `1` |  |

### EFFECT_GRANT_DIPLOMATIC_ENVOYS
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `2` |  |
| `Tooltip` |  |  |  |  | `LOC_TERM_AGE` |  |

### EFFECT_GRANT_EXHIBIT_GREAT_WORK
**Works on:** Narrative<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ArchaeologyAge` | database | No |  | ✓ | `AGE_EXPLORATION` | Set the specific age for the artifact. |
| `DetermineAge` |  |  |  |  | `1` |  |
| `MatchProvenance` | database | No |  | ✓ | `1` | Only artifacts, which match the specified provenance will be considered, even looks at archaeology. |
| `ObjectType` | database | No |  | ✓ | `GREATWORKOBJECT_ARTIFACT` | The great work object type to award (if giving at random by type).<br>Kind: `KIND_GREATWORKOBJECT` |
| `Provenance` | database | No |  | ✓ | `GREATWORKSOURCE_RESEARCH_NATURAL_WONDER` | Used for the archaeology system to determine a style of artifact to generate.<br>Kind: `KIND_GREATWORKSOURCE` |

### EFFECT_GRANT_GREAT_WORK
**Works on:** Narrative, Player, Plot<br>**Seen with collections:** `COLLECTION_OPPONENT_AT_STORY`, `COLLECTION_OWNER`<br>**Use only one of:** `GreatWork` / `ObjectType`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No |  |  | `1` | Number of works to award (if giving them at random by type) |
| `ArchaeologyAge` | database | No |  |  | `AGE_EXPLORATION` | Set the specific age for the artifact. |
| `DetermineAge` | bool | No |  |  | `1` | Used by the archaeology system to determine an appropriate age for the artifact. |
| `GreatWork` |  |  |  |  | `GREATWORK_CODEX_BRASS_PLATES` | Never used together with `ObjectType` |
| `ObjectType` | database | No |  |  | `GREATWORKOBJECT_WRITING` | The great work object type to award (if giving at random by type).<br>Kind: `KIND_GREATWORKOBJECT`<br>Never used together with `GreatWork` |
| `Provenance` | database | No |  |  | `GREATWORKSOURCE_MILITARY` | Used for the archaeology system to determine a style of artifact to generate.<br>Kind: `KIND_GREATWORKSOURCE` |

### EFFECT_GRANT_PRODUCTION_IN_CITY
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `250` | Seen scaled with `ScaleByGameSpeed` |
| `KeepOverflow` |  |  |  | ✓ | `0` |  |

### EFFECT_GRANT_RETURNED_CITIES_BONUS
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `400` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_GOLD` |  |

### EFFECT_GRANT_REVEAL_TYPE
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `RevealType` |  |  |  | ✓ | `REVEAL_TYPE_DISTANT_LANDS_WATER` |  |

### EFFECT_GRANT_SUPPORT_RESPONSE_BONUS
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `200` | Seen scaled with `ScaleByGameSpeed` (100) |
| `YieldToTarget` |  | No |  | ✓ | `1` | If true, grants the yields to the target of the action. If false, grants the yields to the initiator of the action. |
| `YieldType` |  | No |  | ✓ | `YIELD_CULTURE` | A list of the yields to grant |

### EFFECT_GRANT_UNIT_ABILITY_CHARGE
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |
| `ChargedAbilityType` |  |  |  | ✓ | `CHARGED_ABILITY_AREA_DAMAGE` |  |

### EFFECT_GRANT_UNIT_EXPERIENCE
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` | ✓ | `10` | Seen scaled with `ScaleByGameAge` (100) |

### EFFECT_GRANT_UNIT_OF_CLASS_AND_APPLY_ABILITY
**Use only one of:** `UnitTag` / `UnitType`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `2` |  |
| `UnitAbilityType` |  |  |  | ✓ | `ABILITY_APERAL_CAVALRY_COMBAT_STRENGTH` |  |
| `UnitTag` |  |  |  |  | `UNIT_CLASS_CAVALRY` | Never used together with `UnitType` |
| `UnitType` |  |  |  |  | `UNIT_CHARIOT` | Never used together with `UnitTag` |

### EFFECT_GRANT_UNIT_ON_SUCCESSFUL_UNDETECTED_ESPIONAGE_ACTION
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `UnitType` |  |  |  | ✓ | `UNIT_MIGRANT` |  |

### EFFECT_GRANT_UNIT_PROMOTION
**Works on:** Commander, Unit, Units<br>**Seen with collections:** `COLLECTION_ALL_UNITS`, `COLLECTION_CITY_TRAINED_UNITS`, `COLLECTION_OWNER`, `COLLECTION_OWNER_COMMANDER_HIGHEST_LEVEL`, `COLLECTION_OWNER_COMMANDER_NEAREST_STORY`, `COLLECTION_PLAYER_UNITS`<br>**Use only one of:** `Amount` / `UnitPromotionDisciplineType`<br>**Use only one of:** `UnitPromotionType` / `Amount`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` |  | `1` | Amount of promotions points granted.  If UnitPromotionType is set, this is ignored.<br>Never used together with `UnitPromotionType`, `UnitPromotionDisciplineType` |
| `GrantFreeReplacement` | bool | No | `False` |  | `1` | If the commander already had the specified promotion, then this grants exp to gain a level. |
| `UnitPromotionDisciplineType` |  |  |  |  | `DISCIPLINE_ARMY_COMMENDATION_MERIT` | Never used together with `Amount` |
| `UnitPromotionType` | database | No |  |  | `PROMOTION_COMMENDATION_ARMY_MERIT` | Comma delimited list for specific promotions to grant.  If left blank, then unit is granted promotion points.<br>Kind: `KIND_PROMOTION`<br>Never used together with `Amount` |

### EFFECT_GRANT_UNIT_RESPAWN_CHARGE
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `999` |  |
| `Health` |  |  |  | ✓ | `100` |  |
| `TurnTimer` |  |  |  | ✓ | `3` |  |

### EFFECT_GRANT_UNIT_YIELD_ADJACENT_NATURAL_WONDERS
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `200` | Seen scaled with `ScaleByGameSpeed` |
| `YieldType` |  |  |  | ✓ | `YIELD_GOLD` |  |

### EFFECT_GRANT_UNIT_YIELD_PER_RESOURCES_IN_CITY
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `50` | Seen scaled with `ScaleByGameSpeed` |
| `YieldType` |  |  |  | ✓ | `YIELD_GOLD` |  |

### EFFECT_GRANT_UNIT_YIELD_PROMOTION
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `10` | Seen scaled with `ScaleByGameSpeed` |
| `YieldType` |  |  |  | ✓ | `YIELD_CULTURE` |  |

### EFFECT_GRANT_UNIT_YIELD_RIVER_LENGTH
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `50` | Seen scaled with `ScaleByGameSpeed` |
| `YieldType` |  |  |  | ✓ | `YIELD_GOLD` |  |

### EFFECT_GRANT_WALLS
**Works on:** City<br>**Seen with collections:** `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  | Yes |  | ✓ | `0` | The number of Walls to be granted<br>Seen scaled with `NextLowestHandicapValue` (1, AQ_HANDICAP_CITY_WALLS) |
| `BuildingType` |  | Yes |  | ✓ | `BUILDING_ANCIENT_WALLS` | The type of wall to be granted |

### EFFECT_GRANT_YIELD_FOR_GREAT_WORK
**Works on:** Plot<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `200` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_GOLD` |  |

### EFFECT_GRANT_YIELD_PER_XP_EARNED
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` | Seen scaled with `ScaleByGameAge` (100) |
| `YieldType` |  |  |  | ✓ | `YIELD_GOLD` |  |

### EFFECT_METAPROGRESSION_COMPLETE_CHALLENGE
**Works on:** City, Player, Unit<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_PLAYER_CITIES`, `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Challenge` | text | No |  | ✓ | `CHALLENGE_TUTORIAL_EXPLORE_TILES` | The metaprogression event to be sent to DNA |

### EFFECT_METAPROGRESSION_SEND_EVENT
**Works on:** Player, Unit<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Event` | text | No |  | ✓ | `CHALLENGE_EVENT_LEADER_AMINA_VICTORY_ACHIEVED` | The metaprogression event to be sent to DNA. |
| `Parameters` | text | No |  |  | `victoryType:VICTORY_CLASS_MILITARY,age:AGE_ANTIQUITY` | A comma-separated list of 'key:value' parameters which will be sent to DNA with the event. |

### EFFECT_MODIFY_CITY_YIELD_FOR_X_TURNS
**Works on:** City<br>**Seen with collections:** `COLLECTION_PLAYER_CAPITAL_CITY`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ReductionPercent` | bool | No | `0` | ✓ | `100` | The city yield will be reduced by the percent<br>Range: 0 to 100 |
| `Turns` | int | No | `1` | ✓ | `3` | Range: 1 to … |
| `YieldType` | database | No |  | ✓ | `YIELD_PRODUCTION` | Kind: `KIND_YIELD` |

### EFFECT_MODIFY_PLAYER_TRADE_YIELD_CONVERSION
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `FromYieldType` | database | No |  | ✓ | `YIELD_GOLD` | Yield converted from, typically Gold<br>Kind: `KIND_YIELD` |
| `Percent` | int | No | `100` | ✓ | `25` | Percentage of FromYield that is awarded as ToYield |
| `ToYieldType` | database | No |  | ✓ | `YIELD_FOOD` | Output yield<br>Kind: `KIND_YIELD` |
| `Tooltip` |  |  |  | ✓ | `LOC_TRADITION_QUALLQA_NAME` |  |

### EFFECT_MODIFY_PLAYER_YIELD_FOR_X_TURNS
**Works on:** Narrative<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ReductionPercent` | bool | No | `0` | ✓ | `100` | The yield will be reduced by the percent<br>Range: 0 to 100 |
| `Turns` | int | No | `1` | ✓ | `2` | Range: 1 to … |
| `YieldType` | database | No |  | ✓ | `YIELD_SCIENCE` | Player level yields only - no production or food<br>Kind: `KIND_YIELD` |

### EFFECT_PLAYER_ADD_GOLDEN_AGE_CHOICE
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `GoldenAgeType` | database | No |  | ✓ | `GOLDEN_AGE_AUTHORITARIANISM_1,GOLDEN_AGE_AUTHORITARIANISM_2,GOLDEN_AGE_BUREAUCRATIC_MONARCHY_1,GOLDEN_AGE_BUREAUCRATIC_MONARCHY_2,GOLDEN_AGE_ELECTIVE_REPUBLIC_1,GOLDEN_AGE_ELECTIVE_REPUBLIC_2` | Kind: `KIND_GOLDEN_AGE` |

### EFFECT_PLAYER_ADD_YIELD_DEBT_NARRATIVE
**Works on:** Narrative<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `MultiplierType` |  |  |  | ✓ | `REWARD_TYPE_MINOR_LATE` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_HAPPINESS` |  |

### EFFECT_PLAYER_ADJUST_AGE_PROGRESS
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `10` |  |
| `HumanOnly` | bool | No |  | ✓ | `1` | If age progress should only be added for human players. |
| `eventType` | text | No |  | ✓ | `AGE_PROGRESSION_FUTURE_CIVIC` | The type of event that is granting the age progress. |

### EFFECT_PLAYER_ADJUST_ARTIFACT_EXTRACTION_SPEED
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Percent` |  | No |  | ✓ | `-50` | The percent of the total to add or subract from the overall value |

### EFFECT_PLAYER_ADJUST_CONSTRUCTIBLE_YIELD
**Works on:** Player, Plot<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `2` |  |
| `ConstructibleClass` |  |  |  |  | `WONDER` |  |
| `ConstructibleType` |  |  |  |  | `BUILDING_PALACE` |  |
| `Tag` |  |  |  |  | `WAREHOUSE` |  |
| `Tooltip` |  |  |  |  | `LOC_TREE_ATTRIBUTE_CULTURAL` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_CULTURE` |  |

### EFFECT_PLAYER_ADJUST_CONSTRUCTIBLE_YIELD_BY_ATTRIBUTE
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |
| `AttributeType` |  |  |  | ✓ | `ATTRIBUTE_CULTURAL` |  |
| `ConstructibleType` |  |  |  | ✓ | `BUILDING_PALACE` |  |
| `Tooltip` |  |  |  | ✓ | `LOC_TRADITION_DEMAGOGY_NAME` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_HAPPINESS` |  |

### EFFECT_PLAYER_ADJUST_GOLDEN_AGE_DURATION
**Works on:** Player, Plot<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Percent` | int | No | `0` | ✓ | `50` |  |
| `Tooltip` | text | No |  |  | `LOC_TRAIT_LEADER_RIZAL_ABILITY_NAME` |  |

### EFFECT_PLAYER_ADJUST_LEGACY_PATH_GREAT_WORK_SCORING
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `GreatWorkObjectType` |  | No |  | ✓ | `GREATWORKOBJECT_WRITING` | The type of great work to count for. |
| `LegacyPathType` | database | No |  | ✓ | `LEGACY_PATH_ANTIQUITY_SCIENCE` | Legacy path<br>Kind: `KIND_LEGACY_PATH` |
| `VP` | bool | No |  | ✓ | `1` | VP scored for this action |

### EFFECT_PLAYER_ADJUST_LEGACY_PATH_HIGH_YIELD_DISTRICT_SCORING
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `LegacyPathType` | database | No |  | ✓ | `LEGACY_PATH_EXPLORATION_SCIENCE` | Legacy path<br>Kind: `KIND_LEGACY_PATH` |
| `VP` | bool | No |  | ✓ | `1` | VP scored for this action |
| `YieldNeeded` | int | No |  | ✓ | `40` | Yield needed in tile to qualify as high yield |

### EFFECT_PLAYER_ADJUST_LEGACY_PATH_RESOURCE_SCORING
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `CitiesOnly` | bool | No |  | ✓ | `0` | Only count resources assigned to cities |
| `LegacyPathType` | database | No |  | ✓ | `LEGACY_PATH_ANTIQUITY_ECONOMIC` | Legacy path<br>Kind: `KIND_LEGACY_PATH` |
| `VP` | bool | No |  | ✓ | `1` | VP scored for this action |

### EFFECT_PLAYER_ADJUST_LEGACY_PATH_SETTLEMENT_COUNT_SCORING
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`<br>**Use only one of:** `NonConquest` / `Conquest`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Conquest` | bool | No |  |  | `1` | VP is for Settlement Conquered<br>Never used together with `NonConquest` |
| `DistantLands` | bool | No |  |  | `1` | Must be in Distant Lands |
| `FollowsReligion` | bool | No |  |  | `1` | Must be following this player's religion |
| `LegacyPathType` | database | No |  | ✓ | `LEGACY_PATH_ANTIQUITY_MILITARY` | Legacy path<br>Kind: `KIND_LEGACY_PATH` |
| `NonConquest` | bool | No |  |  | `1` | VP is for Settlement Not Through Conquest<br>Never used together with `Conquest` |
| `VP` | bool | No |  | ✓ | `1` | VP scored for this action |

### EFFECT_PLAYER_ADJUST_LEGACY_PATH_SETTLEMENT_SCORING
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`<br>**Use only one of:** `Reacquire` / `Conquer`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Conquer` | bool | No |  |  | `1` | VP is for Settlement Conquered<br>Never used together with `Reacquire` |
| `HaveIdeology` | bool | No |  |  | `1` | Have I joined an Ideology? |
| `LegacyPathType` | database | No |  | ✓ | `LEGACY_PATH_MODERN_MILITARY` | Legacy path<br>Kind: `KIND_LEGACY_PATH` |
| `OncePerLocation` | bool | No |  | ✓ | `1` | VP can only be scored once for this map location |
| `OpposingIdeology` | bool | No |  |  | `1` | Must be of another Ideology |
| `Reacquire` | bool | No |  |  | `1` | VP is for Settlement Found, Lost, then Reacquired<br>Never used together with `Conquer` |
| `VP` | bool | No |  | ✓ | `1` | VP scored for this action |

### EFFECT_PLAYER_ADJUST_LEGACY_PATH_WONDER_SCORING
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `LegacyPathType` | database | No |  | ✓ | `LEGACY_PATH_ANTIQUITY_CULTURE` | Legacy path<br>Kind: `KIND_LEGACY_PATH` |
| `Reversible` | bool | No |  | ✓ | `0` | VP lost if recaptured |
| `VP` | bool | No |  | ✓ | `1` | VP scored for this action |

### EFFECT_PLAYER_ADJUST_PROGRESSION_TREE_EFFICIENCY
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Percent` |  |  |  | ✓ | `10` | Seen scaled with `LinearScaleFromDefaultHandicap` (-10, HANDICAP_TECH_COST) |
| `ProgressionTreeNodeType` |  | No |  |  | `NODE_CIVIC_MO_MAIN_MODERNIZATION,NODE_CIVIC_MO_MAIN_NATURAL_HISTORY,NODE_CIVIC_MO_MAIN_SOCIAL_QUESTION,NODE_CIVIC_MO_MAIN_POLITICAL_THEORY,NODE_CIVIC_MO_BRANCH_DEMOCRACY,NODE_CIVIC_MO_BRANCH_FASCISM,NODE_CIVIC_MO_BRANCH_COMMUNISM` | A list of progression node types to apply to. If no node type is given, will apply to all of them in a tree. |
| `SystemType` |  | No |  | ✓ | `SYSTEM_TECH` | System type hash, e.g. SYSTEM_CULTURE |

### EFFECT_PLAYER_ADJUST_PROGRESSION_TREE_MASTERY_EFFICIENCY
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Percent` |  |  |  | ✓ | `10` |  |
| `SystemType` |  |  |  | ✓ | `SYSTEM_TECH` |  |

### EFFECT_PLAYER_ADJUST_PURCHASE_EFFICIENCY_PER_RESOURCE
**Works on:** Player<br>**Seen with collections:** `COLLECTION_ALL_PLAYERS`<br>**Use only one of:** `AffectBuildings` / `AffectUnits`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `AffectBuildings` |  |  |  |  | `1` | Never used together with `AffectUnits` |
| `AffectUnits` |  |  |  |  | `1` | Never used together with `AffectBuildings` |
| `Percent` |  |  |  | ✓ | `20` |  |
| `ResourceType` |  |  |  | ✓ | `RESOURCE_GOLD_DISTANT_LANDS` |  |

### EFFECT_PLAYER_ADJUST_SETTLEMENT_CAP
**Works on:** Player, Plot<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Ageless` |  | No |  |  | `1` | If this is specified, will add to the cap, but will not count to how much is carried over into the next age. This is called ageless as it should be used for abilities, such as leaders and attribute nodes, which will add their values again every age |
| `Amount` |  | No |  | ✓ | `1` | The amount of settlement cap to add. If paired with the minimum flag, will increase settlement cap up to this amount.<br>Seen scaled with `ScaleByGameAge` (100) |
| `Minimum` |  | No |  |  | `1` | Changes the functionality to increase settlement cap up to the amount specified. This will either apply only to age or ageless based on the ageless tag. |
| `Tooltip` |  |  |  |  | `LOC_MEMENTO_AUGUSTUS_CORONA_CIVICA_FUNCTIONAL_DESCRIPTION` |  |

### EFFECT_PLAYER_ADJUST_TRADE_CAPACITY
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` | ✓ | `-1` |  |
| `MajorsOnly` | bool | No | `False` | ✓ | `1` |  |

### EFFECT_PLAYER_ADJUST_UNIT_CAPTURE_ADDITIONAL_BOOTY
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No |  | ✓ | `1` |  |

### EFFECT_PLAYER_ADJUST_UNIT_EXTRA_COPY
**Works on:** Player, Plot<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No |  | ✓ | `1` |  |
| `PurchaseValid` | bool | No | `False` |  | `1` |  |
| `Tag` | text | No |  | ✓ | `UNIT_CLASS_MAKE_TRADE_ROUTE` | Uses TAG vocabulary.  Tag can specify a number of units. Do not use with UnitType, UnitClass, or Domain |

### EFFECT_PLAYER_ADJUST_UNIT_MAINTENANCE_EFFICIENCY
**Works on:** Narrative, Player<br>**Seen with collections:** `COLLECTION_OWNER`<br>**Use only one of:** `Percent` / `Amount`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  |  | `1` | Never used together with `Percent` |
| `Percent` |  |  |  |  | `-100` | Never used together with `Amount` |
| `Tooltip` |  |  |  |  | `LOC_TRAIT_LEADER_EDWARD_TEACH_ABILITY_NAME` |  |
| `UnitClass` |  |  |  |  | `UNIT_CLASS_COMBAT` |  |
| `UnitDomain` |  |  |  |  | `DOMAIN_SEA` |  |
| `UnitTag` |  |  |  |  | `UNIT_CLASS_NAVAL` |  |
| `YieldType` |  |  |  |  | `YIELD_GOLD` |  |

### EFFECT_PLAYER_ADJUST_UNIT_PRODUCTION_PER_GREAT_WORK
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `GreatWorkObjectType` | database | No |  | ✓ | `GREATWORKOBJECT_RELIC` | Kind: `KIND_GREATWORKOBJECT` |
| `Percent` | int | No |  | ✓ | `10` |  |
| `UnitTag` | text | No |  | ✓ | `UNIT_CLASS_RELIGIOUS` | Uses TAG vocabulary.  Tag can specify a number of units. Do not use with UnitType, UnitClass, or Domain |

### EFFECT_PLAYER_ADJUST_UNIT_PRODUCTION_PER_OTHER_UNIT_TYPE
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Domain` | text | No |  | ✓ | `DOMAIN_SEA` | Uses the Domain types, which are not in a database definition.  Can be combined with UnitClass.  Be careful of mutually exclusive class and domains which could result in applying to no units |
| `Percent` | int | No |  | ✓ | `50` |  |
| `UnitTypeMultiplier` | database | No |  | ✓ | `UNIT_FLEET_COMMANDER` | Kind: `KIND_UNIT` |

### EFFECT_PLAYER_ADJUST_UNIT_PRODUCTION_PER_RESOURCE
**Works on:** Player<br>**Seen with collections:** `COLLECTION_ALL_PLAYERS`<br>**Use only one of:** `Domain` / `UnitClass`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Domain` | text | No |  |  | `DOMAIN_SEA` | Uses the Domain types, which are not in a database definition.  Can be combined with UnitClass.  Be careful of mutually exclusive class and domains which could result in applying to no units<br>Never used together with `UnitClass` |
| `Percent` | int | No |  | ✓ | `10` |  |
| `ResourceType` | database | No |  | ✓ | `RESOURCE_HARDWOOD` | Kind: `KIND_RESOURCE` |
| `UnitClass` | text | No |  |  | `UNIT_CLASS_NON_COMBAT` | Uses UNIT_CLASS vocabulary.  Unit class can specify a number of units, and can be combined with Domain.  Be careful of mutually exclusive class and domains which could result in applying to no units<br>Never used together with `Domain` |

### EFFECT_PLAYER_ADJUST_YIELD
**Works on:** Narrative, Player<br>**Seen with collections:** `COLLECTION_OWNER`<br>**Use only one of:** `Percent` / `Amount`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  |  | `2` | Seen scaled with `ScaleByGameAge` (100)<br>Never used together with `Percent` |
| `Percent` |  |  |  |  | `50` | Never used together with `Amount` |
| `PercentMultiplier` |  |  |  |  | `0` |  |
| `Tooltip` |  |  |  |  | `LOC_PLAYER_DIPLOMACY_OPEN_BORDERS_TARGET_PLAYER_ACCEPT` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_GOLD` |  |

### EFFECT_PLAYER_ADJUST_YIELD_CONVERSION
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `FromYieldType` |  |  |  | ✓ | `YIELD_GOLD,YIELD_GOLD` |  |
| `Percent` |  |  |  | ✓ | `4` |  |
| `ToYieldType` |  |  |  | ✓ | `YIELD_SCIENCE,YIELD_CULTURE` |  |

### EFFECT_PLAYER_ADJUST_YIELD_FOR_BECOMING_SUZERAIN
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  | No |  | ✓ | `100` | The amount of the yields specified to give |
| `YieldType` |  | No |  | ✓ | `YIELD_DIPLOMACY` | A list of the yields to give |

### EFFECT_PLAYER_ADJUST_YIELD_FOR_COMPLETING_NARRATIVE_EVENTS
**Works on:** Narrative, Player, Plot<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` | ✓ | `20` | Range: 0 to …<br>Seen scaled with `ScaleByGameAge` (100) |
| `Tooltip` |  |  |  |  | `LOC_TRAIT_LEADER_RIZAL_ABILITY_NAME` |  |
| `YieldType` | database | No |  | ✓ | `YIELD_CULTURE` | Player level yields only - no production or food<br>Kind: `KIND_YIELD` |

### EFFECT_PLAYER_ADJUST_YIELD_FOR_GOLDEN_AGE_START
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` | ✓ | `20` | Range: 0 to …<br>Seen scaled with `ScaleByGameAge` (100) |
| `YieldType` | database | No |  | ✓ | `YIELD_CULTURE` | Player level yields only - no production or food<br>Kind: `KIND_YIELD` |

### EFFECT_PLAYER_ADJUST_YIELD_FROM_DISTATERS
**Works on:** Player<br>**Seen with collections:** `COLLECTION_ALL_PLAYERS`, `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` | Seen scaled with `ScaleByGameAge` (100) |
| `Tooltip` |  |  |  |  | `LOC_FEATURE_VIHREN_NAME` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_CULTURE` |  |

### EFFECT_PLAYER_ADJUST_YIELD_PER_ACTIVE_TRADITION
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` | Seen scaled with `ScaleByGameAge` (100) |
| `CivUnique` |  |  |  |  | `1` |  |
| `Invert` |  |  |  |  | `0` |  |
| `Tooltip` |  |  |  |  | `LOC_TRADITION_FAMILIA_REGIS_NAME` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_HAPPINESS` |  |

### EFFECT_PLAYER_ADJUST_YIELD_PER_ATTRIBUTE_AND_ALLIANCES
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | Yes |  | ✓ | `1` |  |
| `AttributeType` | database | Yes |  | ✓ | `ATTRIBUTE_POLITICAL` | Kind: `KIND_ATTRIBUTE` |
| `Divisor` | int | No | `1` | ✓ | `1` |  |
| `Tooltip` |  |  |  | ✓ | `LOC_TRADITION_SPHERE_OF_INFLUENCE_NAME` |  |
| `YieldType` | database | Yes |  | ✓ | `YIELD_CULTURE` | Kind: `KIND_YIELD` |

### EFFECT_PLAYER_ADJUST_YIELD_PER_COMMANDER_LEVEL
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  | No |  | ✓ | `1` | The amount to add/remove from the yield<br>Seen scaled with `ScaleByGameAge` (100) |
| `YieldType` |  | No |  | ✓ | `YIELD_DIPLOMACY` | The type of yield to modify. |

### EFFECT_PLAYER_ADJUST_YIELD_PER_COMPLETED_MASTERY
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `2` | Seen scaled with `ScaleByGameAge` (100) |
| `SystemType` |  |  |  | ✓ | `SYSTEM_TECH` |  |
| `Tooltip` |  |  |  | ✓ | `LOC_MEMENTO_HIMIKO_QUEEN_YASAKANI_NO_MAGATAMA_NAME` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_SCIENCE` |  |

### EFFECT_PLAYER_ADJUST_YIELD_PER_CONQUERED_CITY
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `-2` | Seen scaled with `ScaleByGameAge` (100) |
| `Tooltip` |  |  |  | ✓ | `LOC_TRAIT_MOD_NEGATIVE_INFLUENCE_CONQUERED_SETTLEMENTS` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_DIPLOMACY` |  |

### EFFECT_PLAYER_ADJUST_YIELD_PER_CONQUERED_SETTLEMENT
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `3` | Seen scaled with `ScaleByGameAge` (100) |
| `Tooltip` |  |  |  | ✓ | `LOC_MEMENTO_XERXES_KING_GOLDEN_SCEPTRE_NAME` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_GOLD` |  |

### EFFECT_PLAYER_ADJUST_YIELD_PER_NUM_CITIES
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `3` |  |
| `Cities` |  |  |  | ✓ | `0` |  |
| `Tooltip` |  |  |  | ✓ | `LOC_TRADITION_ANGARIUM_NAME` |  |
| `Towns` |  |  |  | ✓ | `1` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_GOLD` |  |

### EFFECT_PLAYER_ADJUST_YIELD_PER_NUM_CIVS_TRADING_WITH
**Works on:** Plot<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Percent` |  |  |  | ✓ | `5` |  |
| `Tooltip` |  |  |  | ✓ | `LOC_WONDER_CHENGDE_MOUNTAIN_RESORT_NAME` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_CULTURE` |  |

### EFFECT_PLAYER_ADJUST_YIELD_PER_NUM_TRADE_ROUTES
**Works on:** Narrative, Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `2` | Seen scaled with `ScaleByGameAge` (100) |
| `Imported` |  |  |  |  | `1` |  |
| `Tooltip` |  |  |  |  | `LOC_TREE_ATTRIBUTE_ECONOMIC` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_GOLD` |  |

### EFFECT_PLAYER_ADJUST_YIELD_PER_NUM_TRADE_ROUTES_AND_SUZERAINED_TYPE
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |
| `CityStateType` |  |  |  | ✓ | `ECONOMIC` |  |
| `Tooltip` |  |  |  | ✓ | `LOC_CITY_STATE_BONUS_ANTIQUITY_14_NAME` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_GOLD` |  |

### EFFECT_PLAYER_ADJUST_YIELD_PER_PROPERTY_VALUE
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Multiplier` |  |  |  | ✓ | `2` |  |
| `PropertyName` |  |  |  | ✓ | `PROPERTY_ANTIQUITY_TRADE_ROUTE_TOTAL` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_GOLD` |  |

### EFFECT_PLAYER_ADJUST_YIELD_PER_RAZED_SETTLEMENT
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  | No |  | ✓ | `-2` | The amount to adjust the yield by<br>Seen scaled with `ScaleByGameAge` (100) |
| `Tooltip` |  |  |  | ✓ | `LOC_TRAIT_MOD_NEGATIVE_INFLUENCE_RAZED_SETTLEMENTS` |  |
| `YieldType` |  | No |  | ✓ | `YIELD_DIPLOMACY` | The yield to adjust |

### EFFECT_PLAYER_ADJUST_YIELD_PER_RESOURCE
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`<br>**Use only one of:** `Unassigned` / `Imported`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` | Seen scaled with `ScaleByGameAge` (100) |
| `Imported` | bool | No |  |  | `1` | Resources imported in Trade only<br>Never used together with `Unassigned` |
| `Tooltip` |  |  |  |  | `LOC_MEMENTO_HATSHEPSUT_ROYAL_MACE_NAME` |  |
| `Unassigned` | bool | No |  |  | `1` | Resources that have not been assigned to a settlement<br>Never used together with `Imported` |
| `YieldType` |  |  |  | ✓ | `YIELD_GOLD` |  |

### EFFECT_PLAYER_ADJUST_YIELD_PER_RESOURCE_TYPE
**Works on:** Narrative, Player<br>**Seen with collections:** `COLLECTION_ALL_PLAYERS`, `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `2` |  |
| `PercentMultiplier` |  |  |  | ✓ | `0` |  |
| `ResourceType` |  |  |  | ✓ | `RESOURCE_HORSES` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_GOLD` |  |

### EFFECT_PLAYER_ADJUST_YIELD_PER_SUZERAIN
**Works on:** Narrative, Player, Plot<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `2` | Seen scaled with `ScaleByGameAge` (100) |
| `Tooltip` |  |  |  |  | `LOC_TREE_ATTRIBUTE_POLITICAL` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_CULTURE` |  |

### EFFECT_PLAYER_ADJUST_YIELD_PER_UNIQUE_CIV_CONQUERED_CITY
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `5` |  |
| `Tooltip` |  |  |  |  | `LOC_CIVIC_ACHAEMENID_EMPIRE_NAME` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_GOLD` |  |

### EFFECT_PLAYER_ADJUST_YIELD_PER_UNIQUE_RESOURCE
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  | No |  | ✓ | `1` | The amount of the yield to give<br>Seen scaled with `ScaleByGameAge` (100) |
| `YieldType` |  | No |  | ✓ | `YIELD_CULTURE` | The yield to give |

### EFFECT_PLAYER_ADJUST_YIELD_PER_UNIT_LEVEL
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  | No |  | ✓ | `1` | The amount to add to the yield |
| `YieldType` |  | No |  | ✓ | `YIELD_SCIENCE` | The type of yield to modify. |

### EFFECT_PLAYER_ATTRIBUTE
**Works on:** Narrative, Player, Plot<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |
| `AttributeType` |  |  |  |  | `ATTRIBUTE_WILDCARD` |  |
| `PropertyName` |  |  |  |  | `MOD_COLOSSUS_ECONOMIC_ATTRIBUTE` |  |

### EFFECT_PLAYER_DEDUCT_TREASURY
**Works on:** Narrative<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` | ✓ | `200` |  |
| `Scale` | bool | No | `True` | ✓ | `1` | Scales amount for game speed |

### EFFECT_PLAYER_DEDUCT_TREASURY_DISCOVERY
**Works on:** City, Narrative<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_PLAYER_CAPITAL_CITY`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `MultiplierType` |  |  |  | ✓ | `REWARD_TYPE_MAJOR` |  |

### EFFECT_PLAYER_DEDUCT_TREASURY_NARRATIVE
**Works on:** Narrative<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `MultiplierType` |  |  |  | ✓ | `REWARD_TYPE_MINOR_LATE` |  |

### EFFECT_PLAYER_DESTROY_UNIT_WITH_HIGHEST_LEVEL
**Works on:** Narrative<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `MatchAllTags` |  | No | `False` | ✓ | `1` | Set true if the unit must match all supplied tags. Default behavior is that only one provided tag needs to match. |
| `PrioritizeCommendations` |  | No | `False` | ✓ | `1` | First looks for unit with the most commendations, before breaking ties with number of levels. |
| `Tags` | text | No |  | ✓ | `UNIT_CLASS_COMMAND,UNIT_CLASS_NAVAL` | A comma separated list of tag names further filter the units under consideration. |

### EFFECT_PLAYER_DIPLOMACY_ACTION_BASIC_DIPLOMACY_MODS
**Works on:** DiplomacyAE<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ActionGroup` | text | No |  | ✓ | `DIPLOMACY_ACTION_GROUP_ESPIONAGE` | The Action Group these Basic Modifiers are for |
| `ApplyToTarget` | bool | No |  | ✓ | `1` | Identifies that this effect is being applied to the action's target.  If IsCounterSpy is true this currently will also happen but I'd set this value in case that might ever change. |
| `IsCounterSpy` | bool | No |  | ✓ | `1` | Identifies that this effect is being done by a Counter Spy action |
| `Modifier1Type` | text | No |  | ✓ | `DIPLOMACY_BASIC_MODIFIER_VALUE_REVEAL_PERC` | The Basic Modifier enum for the first value |
| `Modifier1Value` | float | No |  | ✓ | `30` | The first numeric value paired with the first type |
| `Modifier2Type` | text | No |  | ✓ | `DIPLOMACY_BASIC_MODIFIER_VALUE_FAILURE_PERC` | The Basic Modifier enum for the second value |
| `Modifier2Value` | float | No |  | ✓ | `30` | The second numeric value paired with the second type |
| `Modifier3Type` | text | No |  | ✓ | `DIPLOMACY_BASIC_MODIFIER_VALUE_PROGRESS_DENOM` | The Basic Modifier enum for the third value |
| `Modifier3Value` | float | No |  | ✓ | `1` | The third numeric value paired with the thrid type |

### EFFECT_PLAYER_DIPLOMACY_ACTION_DESCRIBE_PROGRESS_ENVOY_MOD
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ActionType` | text | No |  | ✓ | `DIPLOMACY_ACTION_LAND_CLAIM` | The type of action the modifier is for. |
| `ApplyToOtherPlayers` | bool | No |  |  | `1` | If this should be added to the data of other players and not the one who started the action. |
| `FactorEnvoys` |  |  |  | ✓ | `1` |  |
| `Percent` | int | No |  | ✓ | `50` | Added percent to the rate of progress per envoy. |
| `Range` | int | No |  |  | `10` | Currently just the max range to a settlement for the oppose land claim project |

### EFFECT_PLAYER_DIPLOMACY_ACTION_GROUP_MOD
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ActionGroup` | database | No |  | ✓ | `DIPLOMACY_ACTION_GROUP_ESPIONAGE` | Action Group type actions that will be modified.  Currently DIPLOMACY_ACTION_GROUP_PROJECT, _ENDEAVOR, _SANCTION<br>Kind: `KIND_YIELD` |
| `Percent` | int | No |  | ✓ | `25` | Added percent to the amount of favors accrued. |

### EFFECT_PLAYER_DIPLOMACY_ACTION_PROGRESS_ENVOY_MOD
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ActionType` | text | No |  | ✓ | `DIPLOMACY_ACTION_LAND_CLAIM` | The type of action the modifier is for. |
| `ApplyToOtherPlayers` | bool | No |  |  | `1` | If this should be added to the data of other players and not the one who started the action. |
| `FactorEnvoys` |  |  |  | ✓ | `1` |  |
| `Percent` | int | No |  | ✓ | `50` | Added percent to the rate of progress per envoy. |
| `Range` | int | No |  |  | `10` | Currently just the max range to a settlement for the oppose land claim project |

### EFFECT_PLAYER_DIPLOMACY_ADJUST_HAS_BOOSTED_SUPPORT_EFFECTS
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `IsBoosted` |  |  |  | ✓ | `1` |  |
| `Tooltip` |  |  |  | ✓ | `LOC_GREAT_PERSON_INDIVIDUAL_JACOBIN_BARRAS_NAME` |  |

### EFFECT_PLAYER_DIPLOMACY_ADJUST_THIRD_PARTY_SUPPORT_MAX
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `2` |  |

### EFFECT_PLAYER_DIPLOMACY_ALLOW_LEVY_FROM_ALL_CITY_STATES
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `AllowLevy` |  |  |  | ✓ | `1` |  |

### EFFECT_PLAYER_DIPLOMACY_CHANGE_TRADE_ROUTE_CAPACITY
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |

### EFFECT_PLAYER_DIPLOMACY_FAVOR_ACCRUE_MOD
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Percent` | int | No |  | ✓ | `25` | Added percent to the amount of favors accrued. |

### EFFECT_PLAYER_DIPLOMACY_IGNORE_WAR_REQUIREMENTS
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `WarType` |  | No |  | ✓ | `FORMAL_WAR` | The type of war to ignore requirements for declaring |

### EFFECT_PLAYER_DIPLOMACY_INCITE_RAID
**Works on:** DiplomacyAE<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `OperationName` |  |  |  | ✓ | `Independent Raid` |  |

### EFFECT_PLAYER_DISABLE_BUILD_UNIT
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `PermanentlyDisabled` |  |  |  |  | `1` |  |
| `UnitType` |  |  |  | ✓ | `UNIT_SETTLER` |  |

### EFFECT_PLAYER_FORCE_MILITARY_OPERATION
**Works on:** Player<br>**Seen with collections:** `COLLECTION_HOMELANDS_INDEPENDENT_NEAREST_STORY`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `OperationName` |  |  |  | ✓ | `INDEPENDENT RAID` |  |

### EFFECT_PLAYER_GRANT_BONUS_STORIES
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  | No | `1` | ✓ | `1` | Each grouping of stories selects additional amount from base line |

### EFFECT_PLAYER_GRANT_CONSTRUCTIBLE_UNLOCK
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ConstructibleType` |  |  |  | ✓ | `IMPROVEMENT_HILLFORT` |  |

### EFFECT_PLAYER_GRANT_FAVORS_GRIEVANCES
**Works on:** Narrative<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` | ✓ | `15` | Positive is favors, negative is grievances. Relationship with the target will change by +/- the Amount |
| `TargetCivilization` | database | Yes |  | ✓ | `CIVILIZATION_ROME` | Civilization to target<br>Kind: `KIND_CIVILIZATION` |

### EFFECT_PLAYER_GRANT_FREE_PURCHASE_CHARGE
**Works on:** Narrative<br>**Seen with collections:** `COLLECTION_OWNER`<br>**Use only one of:** `UnitType` / `BuildingType`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `1` | ✓ | `1` | Range: 1 to … |
| `BuildingType` |  | No |  |  | `BUILDING_MONUMENT` | Kind: `KIND_CONSTRUCTIBLE`<br>Never used together with `UnitType` |
| `UnitType` |  | No |  |  | `UNIT_MISSIONARY` | Kind: `KIND_UNIT`<br>Never used together with `BuildingType` |

### EFFECT_PLAYER_GRANT_LEGACY_POINTS
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |
| `Type` |  |  |  | ✓ | `CARD_CATEGORY_SCIENTIFIC` |  |

### EFFECT_PLAYER_GRANT_NARRATIVE_TAG
**Works on:** Narrative<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |
| `NarrativeTagType` |  |  |  | ✓ | `NARRATIVE_TAG_LEADER_CHAIN_A` |  |

### EFFECT_PLAYER_GRANT_NAVAL_UNIT_WITH_OCEAN_ACCESS
**Works on:** Narrative, Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `AllowUniqueOverride` |  | No | `True` |  | `0` | Whether or not to give a civ unique unit in place of what was specified in UnitType |
| `Amount` |  | No | `1` |  | `2` |  |
| `UnitTag` |  | No |  |  | `UNIT_CLASS_BARBARY_CORSAIR` | The best sea domain unit with the tag that is available to the Player will be granted. Will be ignored if a UnitType was provided. |
| `UnitType` |  | No |  |  | `UNIT_GALLEY` | The type of unit to grant. |

### EFFECT_PLAYER_GRANT_PROGRESSION
**Works on:** City, Narrative, Player, Plot<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |
| `BoostPercentage` |  |  |  |  | `50` |  |
| `FreeProgressionType` |  |  |  | ✓ | `FREE_PROGRESSION_BOOST_CHEAPEST_UNLOCKED` |  |
| `NodeType` |  |  |  |  | `NODE_CIVIC_EX_MAIN_PIETY` |  |
| `SystemType` |  |  |  | ✓ | `SYSTEM_TECH` |  |

### EFFECT_PLAYER_GRANT_TRADITION_SLOTS
**Works on:** DiplomacyAE, Narrative, Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |
| `Negative` |  |  |  |  | `1` |  |

### EFFECT_PLAYER_GRANT_UNIT_AT_PLOT
**Works on:** District, Narrative<br>**Seen with collections:** `COLLECTION_ALL_DISTRICTS`, `COLLECTION_NARRATIVE_STORY`, `COLLECTION_OWNER`<br>**Use only one of:** `UnitTag` / `UnitType`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `AllowUniqueOverride` | bool | No | `True` |  | `0` |  |
| `Amount` | int | No |  | ✓ | `1` |  |
| `Levels` | int | No |  |  | `5` |  |
| `TreasureAmount` | int | No |  |  | `1` | When spawning treasure convoys, use this to indicate how much treasure they have. 1 is equivalent to 1 treasure resource |
| `UnitTag` | text | No |  |  | `UNIT_CLASS_INFANTRY` | Uses TAG vocabulary.  Tag can specify a number of units. Do not use with UnitType, UnitClass, or DomainType<br>Never used together with `UnitType` |
| `UnitType` | database | No |  |  | `UNIT_HORSEMAN` | Kind: `KIND_UNIT`<br>Never used together with `UnitTag` |

### EFFECT_PLAYER_GRANT_UNIT_ON_CAPTURE_CITY
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `UnitMovementClassType` |  | No | `0` | ✓ | `UNIT_MOVEMENT_CLASS_MOUNTED` |  |

### EFFECT_PLAYER_GRANT_UNLOCK
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Unlock` |  |  |  | ✓ | `UNLOCK_WON_SCIENTIFIC_VICTORY_1` |  |

### EFFECT_PLAYER_GRANT_VICTORY_POINT
**Works on:** Narrative<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No |  | ✓ | `1` |  |
| `LegacyPathType` | database | No |  | ✓ | `LEGACY_PATH_MODERN_MILITARY` | Kind: `KIND_LEGACY_PATH` |

### EFFECT_PLAYER_GRANT_WONDER_PURCHASING
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `PurchaseEfficiency` |  | No |  | ✓ | `-200` | Changes the cost of wonders when purchasing them. Use a negative value to increase the cost. |

### EFFECT_PLAYER_GRANT_YIELD
**Works on:** City, Player<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `30` |  |
| `Scale` |  |  |  |  | `1` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_GOLD` | Seen scaled with `ScaleByGameAge` (100) |

### EFFECT_PLAYER_GRANT_YIELD_ASSIGNED_WORKERS
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `30` | Seen scaled with `ScaleByGameSpeed` |
| `Tooltip` |  |  |  | ✓ | `LOC_TRAIT_ABBASID_ABILITY_NAME` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_GOLD` |  |

### EFFECT_PLAYER_GRANT_YIELD_DISCOVERY
**Works on:** City, Narrative<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_PLAYER_CAPITAL_CITY`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `MultiplierType` |  |  |  | ✓ | `REWARD_TYPE_MINOR` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_HAPPINESS` |  |

### EFFECT_PLAYER_GRANT_YIELD_NARRATIVE
**Works on:** Narrative<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `MultiplierType` | database | Yes |  | ✓ | `REWARD_TYPE_MINOR_EARLY` |  |
| `YieldType` | database | Yes |  | ✓ | `YIELD_HAPPINESS` | Kind: `KIND_YIELD` |

### EFFECT_PLAYER_LOWER_ALL_INDEPENDENT_RELATIONSHIPS
**Works on:** Narrative<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  | No | `1` | ✓ | `2` | Number of tiers the relationships should be lowered by. |

### EFFECT_PLAYER_OPEN_ARCHAEOLOGY
**Use only one of:** `AllowNaturalWonders` / `ArchaeologyAge`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `AllowNaturalWonders` | bool | No |  |  | `1` | Generates artifacts for natural wonders<br>Never used together with `ArchaeologyAge` |
| `ArchaeologyAge` | database | No |  |  | `AGE_EXPLORATION` | Kind: `KIND_AGE`<br>Never used together with `AllowNaturalWonders` |

### EFFECT_PLAYER_PROPERTY
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Key` |  |  |  | ✓ | `NextAgeCivicBoost` |  |
| `Operation` |  |  |  | ✓ | `CHANGE` |  |
| `Value` |  |  |  | ✓ | `1` |  |

### EFFECT_PLAYER_REPLACE_CONSTRUCTIBLE
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Create` |  | No |  | ✓ | `BUILDING_AMPHITHEATER_EX` | The constructible to replace the Destroy constructible with. |
| `Destroy` |  | No |  | ✓ | `BUILDING_AMPHITHEATER` | The constructible to replace. |

### EFFECT_PLAYER_REVEAL_CULTURE_TREE
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ProgressionTreeType` |  |  |  | ✓ | `TREE_CIVICS_AQ_TONGA` |  |

### EFFECT_PLAYER_SET_GOVERNMENT
**Works on:** Narrative, Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `GovernmentType` |  | Yes | `NO_GOVERNMENT` | ✓ | `GOVERNMENT_DESPOTISM` | The government type to change to. Can be a list of Government Types. |

### EFFECT_PLAYER_SPAWN_TRIBE_ARMY
**Works on:** Player<br>**Seen with collections:** `COLLECTION_INDEPENDENT_PLAYERS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `NumCombatUnits` |  | No | `3` | ✓ | `1` | Number of combat units to spawn with the commander.<br>Seen scaled with `LinearScaleFromDefaultHandicap` (1, HANDICAP_CRISIS_INVASION_UNITS) |

### EFFECT_PLAYER_SPAWN_TRIBE_NEAR
**Works on:** Narrative<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `NumCities` |  | No | `True` | ✓ | `1` | The number of cities we will attempt to spawn tribes by. |
| `TribeType` |  | No | `-1` | ✓ | `TRIBE_CRISIS` | The TribeType to use for the tribe. If not specified, uses a default |

### EFFECT_PLAYER_UNLOCK_PANTHEON
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |

### EFFECT_PLAYER_UNLOCK_TRADITION
**Works on:** Narrative<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Lock` |  |  |  |  | `1` |  |
| `Tradition` |  |  |  | ✓ | `TRADITION_INFERIOR_TACTICS` |  |

### EFFECT_PLAYER_WAR_DIPLOMATIC_RELATIONSHIP_CHANGE
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` | ✓ | `-25` | Positive is favors, negative is grievances. Relationship with the target will change by +/- the Amount |
| `OnlyWarChangedTurn` | bool | No | `False` | ✓ | `1` | IF this effect should take place only the turn when war was declared or throughout the war |

### EFFECT_PLOT_ADJUST_WORKER_MAINTENANCE
**Works on:** Plot<br>**Seen with collections:** `COLLECTION_PLAYER_PLOT_YIELDS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  | Yes |  | ✓ | `-2` | The amount to reduce the yields |
| `Tooltip` |  |  |  | ✓ | `LOC_TRAIT_LEADER_PACHACUTI_ABILITY_NAME` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_HAPPINESS` |  |

### EFFECT_PLOT_ADJUST_WORKER_YIELD
**Works on:** Plot<br>**Seen with collections:** `COLLECTION_PLAYER_PLOT_YIELDS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  | Yes |  | ✓ | `1` | The amount to adjust the yields |
| `Tooltip` |  |  |  | ✓ | `LOC_MEMENTO_PACHACUTI_MASCAPAYCHA_NAME` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_GOLD, YIELD_FOOD` |  |

### EFFECT_PLOT_ADJUST_YIELD
**Works on:** Plot<br>**Seen with collections:** `COLLECTION_CITY_PLOT_YIELDS`, `COLLECTION_PLAYER_PLOT_YIELDS`, `COLLECTION_SINGLE_PLOT_YIELDS`<br>**Use only one of:** `Amount` / `Apply`<br>**Use only one of:** `Percent` / `Amount`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  |  | `1` | Seen scaled with `ScaleByGameAge` (100)<br>Never used together with `Apply`, `Percent` |
| `Apply` |  |  |  |  | `Rate` | Never used together with `Amount` |
| `Description` |  |  |  |  | `LOC_TRADITION_QILACHAS_DESCRIPTION` |  |
| `Percent` |  |  |  |  | `50` | Never used together with `Amount` |
| `Tooltip` |  |  |  |  | `LOC_MEMENTO_ISABELLA_QUEENS_JEWELRY_NAME` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_HAPPINESS` | Seen scaled with `ScaleByGameAge` (100) |

### EFFECT_PLOT_ADJUST_YIELD_PER_PLAYER_NATURAL_WONDER
**Works on:** Plot<br>**Seen with collections:** `COLLECTION_PLAYER_PLOT_YIELDS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Percent` |  | No |  | ✓ | `50` | Percent increase to yields per unique improved natural wonder. |
| `Tooltip` |  |  |  | ✓ | `LOC_TRAIT_LEADER_ISABELLA_ABILITY_NAME` |  |
| `YieldType` |  | No |  | ✓ | `YIELD_FOOD, YIELD_PRODUCTION, YIELD_GOLD, YIELD_SCIENCE, YIELD_CULTURE, YIELD_HAPPINESS, YIELD_DIPLOMACY` | The type of yields to increase, can take a list. |

### EFFECT_PLOT_PLACE_RESOURCE
**Works on:** Narrative<br>**Seen with collections:** `COLLECTION_NARRATIVE_STORY`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ResourceType` | database | No |  | ✓ | `RESOURCE_SILVER` | Kind: `KIND_RESOURCE` |

### EFFECT_RESTORE_UNIT_MOVEMENT
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `MovementOnly` |  |  |  |  | `1` |  |
| `RestoreAfterMoving` |  |  |  |  | `1` |  |

### EFFECT_REVEAL_PLOTS
**Works on:** Plot<br>**Seen with collections:** `COLLECTION_ALL_PLOT_YIELDS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `SharesContinentFeature` |  |  |  | ✓ | `FEATURE_MOUNT_EVEREST` |  |

### EFFECT_TELEPORT_UNIT
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_ALL_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `TerrainType` |  |  |  | ✓ | `TERRAIN_OCEAN` |  |

### EFFECT_UNITS_EXTRA_RANDOM_EVENT_DAMAGE
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `2` |  |
| `RandomEventClass` |  |  |  | ✓ | `CLASS_BLIZZARD` |  |

### EFFECT_UNITS_IMMUNE_TO_RANDOM_EVENTS
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `RandomEventClass` |  |  |  | ✓ | `CLASS_FLOOD` |  |

### EFFECT_UNIT_ADJUST_ABILITY
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_ALL_UNITS`, `COLLECTION_OWNER`, `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `AbilityType` |  |  |  | ✓ | `ABILITY_ESPIONAGE_MILITARY_SABOTAGE` |  |
| `Tooltip` |  |  |  |  | `LOC_TRAIT_LEADER_LAFAYETTE_ABILITY_NAME` |  |

### EFFECT_UNIT_ADJUST_COMBAT_STRENGTH_PER_GAME_DIFFICULTY
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `-4` | Seen scaled with `NextLowestHandicapValue` (2, HANDICAP_COMBAT) |
| `Type` |  |  |  | ✓ | `ALL` |  |

### EFFECT_UNIT_ADJUST_COMBAT_STRENGTH_PER_RESOURCE
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_ALL_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |
| `ResourceType` |  |  |  | ✓ | `RESOURCE_HORSES` |  |

### EFFECT_UNIT_ADJUST_COMMAND_AWARD
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `AdjustByGameSpeed` |  | No |  |  | `1` | Scale amount by game speed? |
| `Amount` |  | No |  | ✓ | `50` | The amount of yield to grant -- will be multiplied by number of resources (for a trade route command) if PerResource boolean is true<br>Seen scaled with `ScaleByGameAge` (100) |
| `CommandType` |  | No |  | ✓ | `UNITCOMMAND_MAKE_TRADE_ROUTE` | Can be any command on this list (more can be added by changing the CPP check): UNITCOMMAND_MAKE_TRADE_ROUTE or UNITCOMMAND_CONNECT_WITH_ROAD |
| `DomainType` |  |  |  |  | `DOMAIN_SEA` |  |
| `IncludesNavigableRiver` |  | No |  |  | `1` | Does the trade route created include a Navigable River? |
| `PerRelationship` |  | No | `False` |  | `1` | The amount of yield to grant -- will be multiplied by number the relationship of the players (for a trade route command) if PerRalationship boolean is true |
| `PerResource` |  | No |  |  | `1` | Does the award multiply with a trade route with more than 1 resource |
| `YieldType` |  | No |  | ✓ | `YIELD_CULTURE` | The type of yield to grant. Must be a player-level yield |

### EFFECT_UNIT_ADJUST_DAMAGE
**Works on:** Commander, Unit<br>**Seen with collections:** `COLLECTION_OWNER_COMMANDER_HIGHEST_LEVEL`, `COLLECTION_OWNER_UNIT_NEAREST_STORY`, `COLLECTION_PLAYER_UNITS`<br>**Use only one of:** `Destroy` / `Amount`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` |  | `-10000` | Never used together with `Destroy` |
| `ApplyToArmy` |  |  |  |  | `1` |  |
| `Destroy` | int | No |  |  | `1` | Never used together with `Amount` |

### EFFECT_UNIT_ADJUST_EMBARKATION_TYPE
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_PLAYER_UNITS`<br>**Use only one of:** `TerrainType` / `EmbarkationType`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `EmbarkationType` |  |  |  |  | `UNIT_EMBARKATION_DEEP_WATER` | Never used together with `TerrainType` |
| `TerrainType` |  |  |  |  | `TERRAIN_OCEAN` | Never used together with `EmbarkationType` |

### EFFECT_UNIT_ADJUST_FLANKING_ATTACK_MODIFIER
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_PLAYER_UNITS`<br>**Use only one of:** `Percent` / `Amount`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  |  | `2` | Never used together with `Percent` |
| `Percent` |  |  |  |  | `50` | Never used together with `Amount` |

### EFFECT_UNIT_ADJUST_FLANK_DEFENSE_MODIFIER
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `3` |  |

### EFFECT_UNIT_ADJUST_FORTIFICATION_CONSTRUCTION_TIME
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  | No |  | ✓ | `-1` | The amount to adjust the fortification number of turns by. Positive increases, negative decreases it |

### EFFECT_UNIT_ADJUST_HEAL_PER_RESOURCE
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_ALL_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |
| `ResourceType` |  |  |  | ✓ | `RESOURCE_QUININE` |  |

### EFFECT_UNIT_ADJUST_HEAL_PER_TURN
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_ALL_UNITS`, `COLLECTION_OWNER`, `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `2` |  |
| `TerritoryTypes` |  |  |  |  | `NEUTRAL_TERRITORY, ENEMY_TERRITORY` |  |

### EFFECT_UNIT_ADJUST_IGNORE_MOVEMENT_OBSTACLE
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `FeatureClassTypes` |  |  |  |  | `FEATURE_CLASS_VEGETATED` |  |
| `IgnoreAll` |  |  |  |  | `1` |  |
| `Obstacle` |  |  |  |  | `OBSTACLE_CLIFFS` |  |

### EFFECT_UNIT_ADJUST_MOVEMENT
**Works on:** Combat, Unit<br>**Seen with collections:** `COLLECTION_ALL_UNITS`, `COLLECTION_OWNER`, `COLLECTION_PLAYER_UNITS`, `COLLECTION_UNIT_COMBAT`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |

### EFFECT_UNIT_ADJUST_MOVE_AFTER_ATTACK
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |

### EFFECT_UNIT_ADJUST_OPERATION_AWARD
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  | No |  | ✓ | `20` | The amount of yield to grant -- will be multiplied by distance to Capital<br>Seen scaled with `ScaleByGameSpeed` |
| `DistanceToCapital` |  | No |  | ✓ | `1` | Does the award multiply based on the distance to capital |
| `OperationType` |  | No |  | ✓ | `UNITOPERATION_EXCAVATE` | Can be any command on this list (more can be added by changing the CPP check): UNITOPERATION_EXCAVATE |
| `YieldType` |  | No |  | ✓ | `YIELD_CULTURE` | The type of yield to grant. Must be a player-level yield |

### EFFECT_UNIT_ADJUST_PLAYER_YIELD
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  | No |  | ✓ | `2` | The amount to add to the yield |
| `YieldType` |  | No |  | ✓ | `YIELD_HAPPINESS` | The type of yield to modify. Only accepts player yields |

### EFFECT_UNIT_GRANT_FREE_BUILDING_IGNORE
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ConstructibleType` |  |  |  | ✓ | `BUILDING_MENAGERIE` |  |

### EFFECT_UNIT_GRANT_UNASSIGNED_WORKERS
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |

### EFFECT_UNIT_PROPERTY
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Key` |  |  |  | ✓ | `UpgradeDiscount` |  |
| `Operation` |  |  |  | ✓ | `SET` |  |
| `Value` |  |  |  | ✓ | `25` |  |

### EFFECT_UNIT_SET_CAN_PLUNDER_TRADE_ROUTES_BETWEEN_OTHER_CIVS
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `CanPlunder` |  | No | `False` | ✓ | `1` | Whether or not a unit can plunder trade routes between other civs. |

### EFFECT_UNIT_SET_PRIVATEER
**Works on:** Unit<br>**Seen with collections:** `COLLECTION_OWNER`, `COLLECTION_PLAYER_UNITS`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Privateer` |  |  |  | ✓ | `1` |  |

### TRIGGER_CITY_ADJUST_POPULATION_ON_GOLDEN_AGE
**Works on:** City<br>**Seen with collections:** `COLLECTION_OWNER_CITY`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |

### TRIGGER_CITY_GRANT_YIELD_ON_ADD_PLOT
**Works on:** City<br>**Seen with collections:** `COLLECTION_PLAYER_CITIES`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `25` |  |
| `BiomeType` |  |  |  | ✓ | `BIOME_MARINE` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_CULTURE` |  |

### TRIGGER_CITY_GRANT_YIELD_ON_CONSTRUCTIBLE_CREATED
**Works on:** City<br>**Seen with collections:** `COLLECTION_ALL_CITIES`, `COLLECTION_PLAYER_CITIES`<br>**Use only one of:** `Amount` / `PercentCost`<br>**Use only one of:** `Overbuilt` / `ConstructibleClass`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  |  | `200` | Seen scaled with `ScaleByGameAge` (100)<br>Never used together with `PercentCost` |
| `ConstructibleClass` |  |  |  |  | `BUILDING` | Never used together with `Overbuilt` |
| `Overbuilt` |  |  |  |  | `1` | Never used together with `ConstructibleClass` |
| `PercentCost` |  |  |  |  | `25` | Never used together with `Amount` |
| `YieldType` |  |  |  | ✓ | `YIELD_CULTURE` |  |

### TRIGGER_CITY_GRANT_YIELD_ON_PROGRESSION_TREE_NODE_DEPTH_UNLOCKED
**Works on:** City<br>**Seen with collections:** `COLLECTION_ALL_CITIES`, `COLLECTION_PLAYER_CAPITAL_CITY`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `MasteryNodesOnly` |  |  |  |  | `1` |  |
| `PercentCost` |  |  |  | ✓ | `15` |  |
| `SystemType` |  |  |  | ✓ | `SYSTEM_TECH` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_PRODUCTION` |  |

### TRIGGER_PLAYER_ADJUST_POPULATION_ON_CELEBRATION_STARTED
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  | No | `0` | ✓ | `1` | The amount to adjust the population by. |

### TRIGGER_PLAYER_ADJUST_YIELD_PER_ATTRIBUTE_TREE_UNLOCKED
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1,1,1,1` | Seen scaled with `ScaleByGameAge` (100) |
| `ProgressionTreeType` |  |  |  | ✓ | `TREE_ATTRIBUTE_CULTURAL,TREE_ATTRIBUTE_POLITICAL,TREE_ATTRIBUTE_ECONOMIC,TREE_ATTRIBUTE_EXPANSIONIST,TREE_ATTRIBUTE_MILITARISTIC,TREE_ATTRIBUTE_SCIENTIFIC` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_GOLD,YIELD_SCIENCE,YIELD_CULTURE,YIELD_HAPPINESS` |  |

### TRIGGER_PLAYER_GRANT_UNIT_ON_GOLDEN_AGE
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `AllowUniqueOverride` | bool | No |  | ✓ | `1` | Whether or not to allow unique override |
| `Amount` | int | No |  | ✓ | `2` | Amount of Units to grant to the Player |
| `UnitTag` | text | No |  | ✓ | `UNIT_CLASS_CAVALRY` | Will search for the best unit with UnitTag available to the Player. Can work in conjunction with Domain. |

### TRIGGER_PLAYER_GRANT_UNIT_ON_PROGRESSION_TREE_NODE_DEPTH_UNLOCKED
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `AllowUniqueOverride` |  |  |  | ✓ | `1` |  |
| `Amount` |  |  |  | ✓ | `1` |  |
| `Depth` |  |  |  | ✓ | `2` |  |
| `SystemType` |  |  |  | ✓ | `SYSTEM_TECH` |  |
| `UnitTag` |  |  |  | ✓ | `UNIT_CLASS_INFANTRY` |  |

### TRIGGER_PLAYER_GRANT_YIELD_ON_FIND_WONDER
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `100` | Seen scaled with `ScaleByGameAge` (100) |
| `DistantLandBonus` |  |  |  | ✓ | `100` | Seen scaled with `ScaleByGameAge` (100) |
| `Tooltip` |  |  |  |  | `LOC_TRAIT_LEADER_ISABELLA_ABILITY_NAME` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_GOLD` |  |

### TRIGGER_PLAYER_GRANT_YIELD_ON_MASTERY_COMPLETED
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `50` |  |
| `ProgressionTreeType` |  |  |  | ✓ | `TREE_CIVICS_AQ_MAIN,TREE_TECHS_AQ,TREE_CIVICS_EX_MAIN,TREE_TECHS_EX,TREE_CIVICS_MO_MAIN,TREE_TECHS_MO` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_DIPLOMACY` |  |

### TRIGGER_PLAYER_GRANT_YIELD_ON_PROGRESSION_TREE_NODE_DEPTH_UNLOCKED
**Works on:** Player<br>**Seen with collections:** `COLLECTION_OWNER`<br>**Use only one of:** `Depth` / `PercentCost`<br>**Use only one of:** `PercentYieldPerTurn` / `PercentCost`<br>**Use only one of:** `YieldTypeConverted` / `PercentCost`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Depth` |  |  |  |  | `2` | Never used together with `PercentCost` |
| `PercentCost` |  |  |  |  | `10` | Never used together with `PercentYieldPerTurn`, `Depth`, `YieldTypeConverted` |
| `PercentYieldPerTurn` |  |  |  |  | `50` | Never used together with `PercentCost` |
| `SystemType` |  |  |  | ✓ | `SYSTEM_TECH` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_CULTURE` |  |
| `YieldTypeConverted` |  |  |  |  | `YIELD_SCIENCE` | Never used together with `PercentCost` |

### TRIGGER_PLAYER_GRANT_YIELD_ON_UNIT_CREATED
**Works on:** Player, Plot<br>**Seen with collections:** `COLLECTION_OWNER`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Civilian` |  |  |  |  | `1` |  |
| `Combat` |  |  |  | ✓ | `1` |  |
| `PercentCost` |  |  |  | ✓ | `25` |  |
| `UnitTags` |  |  |  |  | `UNIT_CLASS_AIRCRAFT` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_SCIENCE` |  |
