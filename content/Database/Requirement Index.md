---
title: Requirement Index
description: Every Civ VII Requirement type and the arguments they use.
enableToc: false
---
Every Requirement type used in the game and the arguments it takes. This is what goes in *RequirementArguments*, or as `<Argument>` tags inside a `<Requirement>` in GameEffects XML. See [[Modifiers]] for how they fit together, and the [[Effect Index]] for effects.

How to read each table:
- **Works on**: the kinds of object this has been seen working on, e.g. City, Player, Unit, Plot. Important as if assigned wrong, can either be always true, or always false, so not working.
- **Type**, **Required**, **Default** and the description in **Notes** come from the *GameEffectArguments* table. Blank means Firaxis didn't fill it in.
- **In every use**: every base game use sets this argument.
- **Example values**: values used for Arguments, so you can see the expected format.
- **Never used together with**: Firaxis never sets these arguments on the same modifier, usually because they are alternatives (like a flat `Amount` vs a `Percent`).

The data is mined from the base game database and its uses, not from documentation, so treat it as a strong hint rather than a guarantee. Use your browser's Ctrl-F, or the site search, to find an entry.

### REQUIREMENT_AGE_CRISIS_STAGE_IS_X
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `AgeCrisisType` | database | Yes |  | ✓ | `ANTIQUITY_AGE_TIMER_CRISIS`, `EXPLORATION_AGE_TIMER_CRISIS` | AgeCrisisType from the AgeCrises table. |
| `Amount` | int | No | `0` | ✓ | `0`, `1`, `2`, `3` | Crisis stage count where the requirement is met. Cannot be used with an upper or lower bound. Default operator is >= |

### REQUIREMENT_AGE_PROGRESSION_TOTAL_IS_X
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `AgeProgressionType` | database | Yes |  | ✓ | `AGE_PROGRESSION_ANTIQUITY_AGE_TIMER` | AgeProgressionType from the AgeProgressions table. |
| `Percent` | int | No | `0` | ✓ | `100` | Age progression percentage total where the requirement is met. Cannot be used with an upper or lower bound. Default operator is >= |

### REQUIREMENT_ATTACKER_PLOT_BIOME_MATCHES
**Works on:** Combat

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `BiomeType` |  |  |  | ✓ | `BIOME_PLAINS, BIOME_DESERT` |  |

### REQUIREMENT_BUILDING_IS_ADJACENT_TO_X
**Works on:** City, Player<br>**Use only one of:** `AnyBuilding` / `BuildingType`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `AdjacentBiomeTypes` | database | No |  |  | `BIOME_DESERT` | Comma separated list for biome types.  Default is adjacent to all to satisfy<br>Kind: `KIND_BIOME` |
| `AdjacentBuildingTypes` | database | No |  |  | `BUILDING_BAZAAR`, `BUILDING_GRANARY`, `BUILDING_GRISTMILL`, `BUILDING_GROCER`, `BUILDING_LIBRARY,BUILDING_ACADEMY`, `BUILDING_MARKET` … (+13 more) | Comma separated list for building types.  Default is adjacent to all to satisfy<br>Kind: `KIND_CONSTRUCTIBLE` |
| `AdjacentFeatureTypes` | database | No |  |  | `FEATURE_MACHAPUCHARE`, `FEATURE_ULURU`, `FEATURE_VOLCANO` | Comma separated list for feature types.  Default is adjacent to all to satisfy<br>Kind: `KIND_FEATURE` |
| `AdjacentLake` | bool | No |  |  | `1` | Checks if adjacent to lake |
| `AdjacentQuarterTypes` | database | No |  |  | `QUARTER_ULEMA` | Comma separated list for unique quarter types. Quarter to be adjacent too<br>Kind: `KIND_QUARTER` |
| `AdjacentResourceTypes` | database | No |  |  | `RESOURCE_DYES`, `RESOURCE_TURTLES` | Comma separated list for resource types.  Default is adjacent to all to satisfy<br>Kind: `KIND_RESOURCE` |
| `AdjacentTerrainTypes` | database | No |  |  | `TERRAIN_COAST`, `TERRAIN_MOUNTAIN`, `TERRAIN_NAVIGABLE_RIVER` | Comma separated list for terrain types.  Default is adjacent to all to satisfy<br>Kind: `KIND_TERRAIN` |
| `AnyBuilding` | database | No |  |  | `1` | All buildings will count.  Be careful, if you don't specify BuildingCount then all buildings will need to meet the adjacencies.<br>Kind: `KIND_CONSTRUCTIBLE`<br>Never used together with `BuildingType` |
| `BuildingCount` | int | No |  |  | `1`, `2` | Count of buildings that meet the adjacencies. Default is all buildings specified |
| `BuildingType` | database | No |  |  | `BUILDING_ALTAR`, `BUILDING_AMPHITHEATER`, `BUILDING_BATH`, `BUILDING_BAZAAR`, `BUILDING_CITY_HALL`, `BUILDING_CITY_HALL,BUILDING_PALACE` … (+21 more) | Comma separate list of buildings used to check adjacencies.  Be careful with using buildings which can have multiples in a city, such as improvements, because build order can matter.  In those cases avoid fertility and building adjacencies as they change through the game<br>Kind: `KIND_CONSTRUCTIBLE`<br>Never used together with `AnyBuilding` |
| `DuplicateCount` | int | No |  |  | `3` | For each of the adjacencies, the building needs to be adjacent to this many. Each adjaceny group can only have one entry. Doesn't work with river or lake adjacency. If set, needs to at least be 2. |
| `ListCount` | int | No |  |  | `1` | For each of the comma seperated listed this is the number in the list that needs to be met.  Default will be all. |

### REQUIREMENT_CITY_BUILT_CONSTRUCTIBLE_TYPE
**Works on:** City

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ConstructibleType` |  |  |  | ✓ | `BUILDING_ALTAR` |  |

### REQUIREMENT_CITY_BUILT_TAGGED_CONSTRUCTIBLE
**Works on:** City

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Tags` | text | Yes |  | ✓ | `CULTURE`, `SCIENCE` | A comma separated list of tag names that we are checking against in this requirement. |

### REQUIREMENT_CITY_CONVERTED
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `2` |  |

### REQUIREMENT_CITY_FOLLOWS_RELIGION
**Works on:** City, Plot

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `cityReligion` |  | No | `True` |  | `0` | If false, checks if the subject follows the religion of the owner of the modifier, not the owner of the city. |
| `hasReligion` |  | No | `True` |  | `0`, `1` | if true, only returns true if the city has a religion. Useful for checking the inverse. |

### REQUIREMENT_CITY_FOUNDED_BY_UNIT_TYPE
**Works on:** City

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `UnitType` | text | Yes |  | ✓ | `UNIT_COLONIST`, `UNIT_SOKEMAN`, `UNIT_VIET_KIEU`, `UNIT_ZAMINDAR` |  |

### REQUIREMENT_CITY_FOUNDED_WITH_X_BIOME_TILES
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `1` | ✓ | `20` | Amount of the biome tiles in range. |
| `BiomeType` | database | No |  | ✓ | `BIOME_TROPICAL` | Kind: `KIND_BIOME` |

### REQUIREMENT_CITY_HAPPINESS
**Works on:** City

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `MinSurplusHappiness` |  |  |  |  | `1` |  |
| `Unhappy` |  |  |  |  | `0`, `1` |  |

### REQUIREMENT_CITY_HAS_ANY_BUILDING
**Use only one of:** `ConstructibleType` / `BuildingType`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  |  | `1`, `2` |  |
| `BuildingType` |  |  |  |  | `BUILDING_ALTAR`, `BUILDING_MASTABA,BUILDING_MORTUARY_TEMPLE`, `BUILDING_MONUMENT`, `BUILDING_MUSEUM`, `BUILDING_RAIL_STATION,BUILDING_CANNERY`, `BUILDING_STOCK_EXCHANGE` … (+5 more) | Never used together with `ConstructibleType` |
| `ConstructibleType` |  |  |  |  | `BUILDING_MUSEUM,BUILDING_OPERA_HOUSE` | Never used together with `BuildingType` |

### REQUIREMENT_CITY_HAS_BUILDING
**Works on:** City, Plot<br>**Use only one of:** `Tag` / `BuildingType`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  |  | `1`, `2`, `3`, `7` |  |
| `BuildingType` |  |  |  |  | `BUILDING_ALTAR`, `BUILDING_ARENA`, `BUILDING_BAZAAR`, `BUILDING_CITY_HALL`, `BUILDING_DEPARTMENT_STORE`, `BUILDING_DUNGEON` … (+20 more) | Never used together with `Tag` |
| `ConstructibleType` |  |  |  |  | `BUILDING_FISHING_QUAY` |  |
| `Tag` |  |  |  |  | `DIPLOMACY`, `FORTIFICATION`, `GOLD`, `HAPPINESS`, `SCIENCE`, `WATER` | Never used together with `BuildingType` |

### REQUIREMENT_CITY_HAS_FEATURE
**Works on:** City

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `FeatureType` |  |  |  | ✓ | `FEATURE_BERMUDA_TRIANGLE`, `FEATURE_MAPU_A_VAEA_BLOWHOLES`, `FEATURE_VALLEY_OF_FLOWERS` |  |

### REQUIREMENT_CITY_HAS_PROJECT
**Works on:** City<br>**Use only one of:** `ProjectType` / `HasAnyProject`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `HasAnyProject` |  |  |  |  | `1` | Never used together with `ProjectType` |
| `ProjectType` |  |  |  |  | `PROJECT_TOWN_FACTORY`, `PROJECT_TOWN_FISHING`, `PROJECT_TOWN_FORT`, `PROJECT_TOWN_GRANARY`, `PROJECT_TOWN_PRODUCTION`, `PROJECT_TOWN_TRADE` | Never used together with `HasAnyProject` |

### REQUIREMENT_CITY_HAS_RESOURCE
**Works on:** City<br>**Use only one of:** `ResourceClassType` / `ResourceType`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `All` |  |  |  |  | `0` |  |
| `Produced` |  |  |  | ✓ | `1` |  |
| `ResourceClassType` |  |  |  |  | `RESOURCECLASS_FACTORY` | Never used together with `ResourceType` |
| `ResourceType` |  |  |  |  | `RESOURCE_HORSES`, `RESOURCE_PITCH`, `RESOURCE_TURTLES`, `RESOURCE_WINE` | Never used together with `ResourceClassType` |

### REQUIREMENT_CITY_HAS_RESOURCE_ASSIGNED
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ResourceTypes` | database | Yes |  | ✓ | `RESOURCE_TEA` | Which resource are assigned to the city.  Can be a comma separated list.<br>Kind: `KIND_RESOURCE` |

### REQUIREMENT_CITY_HAS_TERRAIN
**Works on:** City

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `3` |  |
| `TerrainType` |  |  |  | ✓ | `TERRAIN_MOUNTAIN` |  |

### REQUIREMENT_CITY_HAS_TRANSFER_UNREST_STAGE
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `CityTransferUnrestStageType` |  |  |  | ✓ | `CITY_TRANSFER_UNREST_ANARCHY`, `CITY_TRANSFER_UNREST_DISGRUNTLED`, `CITY_TRANSFER_UNREST_UNRULY` |  |

### REQUIREMENT_CITY_HAS_UNIQUE_QUARTER
**Works on:** City

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `UniqueQuarterType` |  |  |  | ✓ | `QUARTER_ACROPOLIS`, `QUARTER_AVENUE`, `QUARTER_BAQ`, `QUARTER_DONJON`, `QUARTER_DRAGON_TEMPLE`, `QUARTER_EKALLU` … (+17 more) |  |

### REQUIREMENT_CITY_HAS_X_OPEN_RESOURCE_SLOTS
**Works on:** City

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  | No |  | ✓ | `1` | The number of slots to check for. |

### REQUIREMENT_CITY_HAS_X_RESOURCES_ASSIGNED
**Works on:** City, Plot

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |

### REQUIREMENT_CITY_IS_ISLAND
**Works on:** City

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Tiles` |  |  |  | ✓ | `15` |  |

### REQUIREMENT_CITY_POPULATION
**Works on:** City

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `MaxRuralPopulation` |  |  |  |  | `3` |  |
| `MaxUrbanPopulation` |  |  |  |  | `3` |  |
| `MinRuralPopulation` |  |  |  |  | `15` |  |
| `MinTotalPopulation` |  |  |  |  | `10`, `30`, `35` |  |
| `MinUrbanPopulation` |  |  |  |  | `8` |  |
| `MinWorkerPopulation` |  |  |  |  | `5` |  |

### REQUIREMENT_COLLECTION_ALL_MET
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `CollectionType` |  |  |  | ✓ | `COLLECTION_ALL_PLAYERS` |  |
| `RequirementSetId` |  |  |  | ✓ | `SUBREQSET_10102F_NARRATIVE_REQUISITE` |  |

### REQUIREMENT_COLLECTION_ANY_MET
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `CollectionType` |  |  |  | ✓ | `COLLECTION_PLAYER_CAPITAL_CITY`, `COLLECTION_PLAYER_CITIES`, `COLLECTION_PLAYER_CONSTRUCTIBLES`, `COLLECTION_PLAYER_UNITS`, `COLLECTION_TEAM_PLAYERS` |  |
| `RequirementSetId` |  |  |  | ✓ | `REQSET_VICTORY_MODERN_CULTURE_WORLDS_FAIR_CONSTRUCTED`, `REQSET_VICTORY_MODERN_ECONOMIC_WORLD_BANKS_ESTABLISHED`, `REQSET_VICTORY_MODERN_MILITARY_OPERATION_IVY_COMPLETE`, `REQSET_VICTORY_MODERN_SCIENCE_LAUNCH_ROCKET_COMPLETE`, `SUBREQSET_10001A_NARRATIVE`, `SUBREQSET_10002A_NARRATIVE` … (+93 more) |  |

### REQUIREMENT_COLLECTION_COUNT_ATLEAST
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `CollectionType` |  |  |  | ✓ | `COLLECTION_PLAYER_CITIES` |  |
| `Count` |  |  |  | ✓ | `2`, `3`, `5` |  |
| `RequirementSetId` |  |  |  | ✓ | `SUBREQSET_10061A_NARRATIVE`, `SUBREQSET_11002A_NARRATIVE`, `SUBREQSET_11031A_NARRATIVE`, `SUBREQSET_11041A_NARRATIVE`, `SUBREQSET_11086A_NARRATIVE` |  |

### REQUIREMENT_COMBAT_TYPE_MATCHES
**Works on:** Combat

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `CombatType` |  |  |  | ✓ | `COMBAT_MELEE`, `COMBAT_RANGED` |  |

### REQUIREMENT_COMMANDER_HAS_MAXED_DISCIPLINE
**Works on:** Unit<br>**Use only one of:** `Amount` / `Discipline`<br>**Use only one of:** `Any` / `Discipline`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  |  | `3` | Never used together with `Discipline` |
| `Any` |  |  |  |  | `1` | Never used together with `Discipline` |
| `Discipline` |  |  |  |  | `DISCIPLINE_ARMY_ASSAULT`, `DISCIPLINE_ARMY_BASTION`, `DISCIPLINE_ARMY_LEADERSHIP`, `DISCIPLINE_ARMY_LOGISTICS`, `DISCIPLINE_ARMY_MANEUVER` | Never used together with `Amount`, `Any` |

### REQUIREMENT_COMMANDER_HAS_X_PROMOTIONS
**Works on:** Unit

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1`, `2`, `3`, `6` |  |
| `CommendationsOnly` |  |  |  |  | `1` |  |
| `OnPromotionInterval` |  |  |  |  | `1` |  |
| `PromotionsOnly` |  |  |  |  | `1` |  |

### REQUIREMENT_COMMANDER_IN_COMMAND_RADIUS
**Works on:** Unit

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `IsHigherLevelCommander` |  | No |  | ✓ | `1` | Check if the commander in a commander's radius is higher level |

### REQUIREMENT_GAME_AGE_TYPE_MATCH
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `AgeType` | text | Yes |  | ✓ | `AGE_ANTIQUITY`, `AGE_EXPLORATION`, `AGE_MODERN` | Specific age type<br>Kind: `KIND_AGE` |

### REQUIREMENT_GAME_TURN_ATLEAST
**Works on:** City, Player, Unit

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `MinGameTurn` |  |  |  | ✓ | `2`, `3`, `5`, `50` |  |

### REQUIREMENT_GAME_TURN_IS_LESS_THAN_X
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `MaxGameTurn` |  |  |  | ✓ | `40` |  |
| `Scale` |  |  |  | ✓ | `1` |  |

### REQUIREMENT_GAME_TURN_IS_X_NARRATIVE
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `AfterTurn` | int | No | `0` |  | `1`, `10`, `2`, `20`, `25`, `3` … (+2 more) | Sets a turn requirement X after the requirement starts |
| `MinimumTurn` | int | No | `0` |  | `1`, `5` | Turn where the requirement is met and will always be met. |
| `Scale` | bool | No | `True` |  | `0`, `1` | Scales the turns with game speed |
| `Turn` | int | No | `0` |  | `10`, `20`, `30`, `31`, `5`, `50` … (+1 more) | Turn where the requirement is met.  After this turn passes requirement will never be met |

### REQUIREMENT_IS_AGE_COUNT
**Works on:** Player, Unit

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `AgeCount` |  | Yes |  | ✓ | `1` | The age count to check for |

### REQUIREMENT_LEGACY_PATH_COMPLETED
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `LegacyPathType` |  |  |  |  | `LEGACY_PATH_ANTIQUITY_CULTURE`, `LEGACY_PATH_ANTIQUITY_ECONOMIC`, `LEGACY_PATH_ANTIQUITY_MILITARY`, `LEGACY_PATH_ANTIQUITY_SCIENCE`, `LEGACY_PATH_EXPLORATION_CULTURE`, `LEGACY_PATH_EXPLORATION_ECONOMIC` … (+6 more) |  |
| `MinLegacyPathsCompleted` |  |  |  |  | `2` |  |

### REQUIREMENT_LEGACY_PATH_ENABLED
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `LegacyPathType` |  | No |  | ✓ | `LEGACY_PATH_MODERN_MILITARY` | The legacy path to check |

### REQUIREMENT_MAP_HAS_FEATURE
**Works on:** Game

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `FeatureType` |  |  |  | ✓ | `FEATURE_BARRIER_REEF`, `FEATURE_BERMUDA_TRIANGLE`, `FEATURE_GREAT_BLUE_HOLE`, `FEATURE_GULLFOSS`, `FEATURE_HOERIKWAGGO`, `FEATURE_IGUAZU_FALLS` … (+4 more) |  |

### REQUIREMENT_METAPROGRESSION_COMPLETED_CHALLENGES
**Works on:** Player<br>**Use only one of:** `Challenges` / `ExemptChallenges`<br>**Use only one of:** `Threshold` / `CompleteAll`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Challenges` | text | No |  |  | `CHALLENGE_AKSUM_LEGACY_PATH_MILESTONE_COMPLETED, 					CHALLENGE_EGYPT_LEGACY_PATH_MILESTONE_COMPLETED, 					CHALLENGE_GREECE_LEGACY_PATH_MILESTONE_COMPLETED, 					CHALLENGE_HAN_LEGACY_PATH_MILESTONE_COMPLETED, 					CHALLENGE_KHMER_LEGACY_PATH_MILESTONE_COMPLETED, 					CHALLENGE_MAURYA_LEGACY_PATH_MILESTONE_COMPLETED, 					CHALLENGE_MAYA_LEGACY_PATH_MILESTONE_COMPLETED, 					CHALLENGE_MISSISSIPPIAN_LEGACY_PATH_MILESTONE_COMPLETED, 					CHALLENGE_PERSIA_LEGACY_PATH_MILESTONE_COMPLETED, 					CHALLENGE_ROME_LEGACY_PATH_MILESTONE_COMPLETED, 					CHALLENGE_ABBASID_LEGACY_PATH_MILESTONE_COMPLETED, 					CHALLENGE_CHOLA_LEGACY_PATH_MILESTONE_COMPLETED, 					CHALLENGE_HAWAII_LEGACY_PATH_MILESTONE_COMPLETED, 					CHALLENGE_INCA_LEGACY_PATH_MILESTONE_COMPLETED, 					CHALLENGE_MAJAPAHIT_LEGACY_PATH_MILESTONE_COMPLETED, 					CHALLENGE_MING_LEGACY_PATH_MILESTONE_COMPLETED, 					CHALLENGE_MONGOLIA_LEGACY_PATH_MILESTONE_COMPLETED, 					CHALLENGE_NORMAN_LEGACY_PATH_MILESTONE_COMPLETED, 					CHALLENGE_SONGHAI_LEGACY_PATH_MILESTONE_COMPLETED, 					CHALLENGE_SPAIN_LEGACY_PATH_MILESTONE_COMPLETED, 					CHALLENGE_AMERICA_LEGACY_PATH_MILESTONE_COMPLETED, 					CHALLENGE_BUGANDA_LEGACY_PATH_MILESTONE_COMPLETED, 					CHALLENGE_FRENCH_EMPIRE_LEGACY_PATH_MILESTONE_COMPLETED, 					CHALLENGE_MEIJI_LEGACY_PATH_MILESTONE_COMPLETED, 					CHALLENGE_MEXICO_LEGACY_PATH_MILESTONE_COMPLETED, 					CHALLENGE_MUGHAL_LEGACY_PATH_MILESTONE_COMPLETED, 					CHALLENGE_PRUSSIA_LEGACY_PATH_MILESTONE_COMPLETED, 					CHALLENGE_QING_LEGACY_PATH_MILESTONE_COMPLETED, 					CHALLENGE_RUSSIA_LEGACY_PATH_MILESTONE_COMPLETED, 					CHALLENGE_SIAM_LEGACY_PATH_MILESTONE_COMPLETED`, `CHALLENGE_AMINA_PLAY_GAMES_1, 					CHALLENGE_ASHOKA_PLAY_GAMES_1, 					CHALLENGE_AUGUSTUS_PLAY_GAMES_1, 					CHALLENGE_BENJAMIN_FRANKLIN_PLAY_GAMES_1, 					CHALLENGE_CATHERINE_PLAY_GAMES_1, 					CHALLENGE_CHARLEMAGNE_PLAY_GAMES_1, 					CHALLENGE_CONFUCIUS_PLAY_GAMES_1, 					CHALLENGE_FRIEDRICH_PLAY_GAMES_1, 					CHALLENGE_HARRIET_TUBMAN_PLAY_GAMES_1, 					CHALLENGE_HATSHEPSUT_PLAY_GAMES_1, 					CHALLENGE_HIMIKO_PLAY_GAMES_1, 					CHALLENGE_IBN_BATTUTA_PLAY_GAMES_1, 					CHALLENGE_ISABELLA_PLAY_GAMES_1, 					CHALLENGE_JOSE_RIZAL_PLAY_GAMES_1, 					CHALLENGE_LAFAYETTE_PLAY_GAMES_1, 					CHALLENGE_MACHIAVELLI_PLAY_GAMES_1, 					CHALLENGE_PACHACUTI_PLAY_GAMES_1, 					CHALLENGE_TRUNG_TRAC_PLAY_GAMES_1, 					CHALLENGE_XERXES_PLAY_GAMES_1` | The Challenge IDs that have to be completed.<br>Never used together with `ExemptChallenges` |
| `ChallengesCategory` |  |  |  |  | `CHALLENGE_CATEGORY_FOUNDATION_CIV_VICTORIES`, `CHALLENGE_CATEGORY_FOUNDATION_TUTORIALS`, `CHALLENGE_CATEGORY_FOUNDATION_WONDERS` |  |
| `ChallengesClass` |  |  |  |  | `CHALLENGE_CLASS_FOUNDATION` |  |
| `CompleteAll` | bool | No |  |  | `1` | Select this if all challenges listed have to be completed (instead of defining a Threshold).<br>Never used together with `Threshold` |
| `ExemptChallenges` |  |  |  |  | `CHALLENGE_FOUNDATION_COMPLETION_ALL_CHALLENGES_COMPLETE`, `CHALLENGE_FOUNDATION_COMPLETION_ALL_CIV_VICTORIES_CHALLENGES`, `CHALLENGE_FOUNDATION_COMPLETION_ALL_WONDER_CHALLENGES`, `CHALLENGE_TUTORIAL_ALL_TUTORIALS_COMPLETE` | Never used together with `Challenges` |
| `Threshold` | uint | No |  |  | `10`, `15`, `20`, `25`, `5` | The number of challenges that have to be completed, can be any subset from the challenge list.<br>Never used together with `CompleteAll` |

### REQUIREMENT_METAPROGRESSION_LEGEND_PATH_LEVEL
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1`, `5` |  |
| `CheckForAdditionalContentPaths` |  |  |  |  | `1` |  |
| `LeaderType` |  |  |  |  | `LEADER_XERXES` |  |
| `LegendPaths` |  |  |  | ✓ | `LEGEND_ADA_LOVELACE`, `LEGEND_PATH_ADA_LOVELACE`, `LEGEND_PATH_AMINA`, `LEGEND_PATH_AMINA, 					LEGEND_PATH_ASHOKA, 					LEGEND_PATH_AUGUSTUS, 					LEGEND_PATH_BENJAMIN_FRANKLIN, 					LEGEND_PATH_CATHERINE, 					LEGEND_PATH_CHARLEMAGNE, 					LEGEND_PATH_CONFUCIUS, 					LEGEND_PATH_FRIEDRICH, 					LEGEND_PATH_HARRIET_TUBMAN, 					LEGEND_PATH_HATSHEPSUT, 					LEGEND_PATH_HIMIKO, 					LEGEND_PATH_IBN_BATTUTA, 					LEGEND_PATH_ISABELLA, 					LEGEND_PATH_JOSE_RIZAL, 					LEGEND_PATH_LAFAYETTE, 					LEGEND_PATH_MACHIAVELLI, 					LEGEND_PATH_PACHACUTI, 					LEGEND_PATH_TRUNG_TRAC, 					LEGEND_PATH_XERXES, 					LEGEND_PATH_ADA_LOVELACE, 					LEGEND_PATH_ASHOKA_ALT, 					LEGEND_PATH_HIMIKO_ALT, 					LEGEND_PATH_BOLIVAR, 					LEGEND_PATH_FRIEDRICH_ALT, 					LEGEND_PATH_XERXES_ALT, 					LEGEND_PATH_NAPOLEON, 					LEGEND_PATH_NAPOLEON_ALT, 					LEGEND_PATH_EDWARD_TEACH, 					LEGEND_PATH_TECUMSEH`, `LEGEND_PATH_ASHOKA`, `LEGEND_PATH_ASHOKA_ALT` … (+29 more) |  |
| `LevelThreshold` |  |  |  | ✓ | `10`, `4`, `8`, `LEADER_ASHOKA` |  |

### REQUIREMENT_NEAR_RELIGIOUS_CITY
**Works on:** Unit

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `FriendlyCity` |  |  |  | ✓ | `1` |  |

### REQUIREMENT_OPPONENT_IS_DISTRICT_WITH_SPECIFIC_CONSTRUCTIBLE
**Works on:** Combat

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ConstructibleType` |  | No |  | ✓ | `BUILDING_MEDIEVAL_WALLS` | The specific constructible to check for |

### REQUIREMENT_OPPONENT_UNIT_DOMAIN_MATCHES
**Works on:** Combat

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `UnitDomain` |  |  |  | ✓ | `DOMAIN_AIR`, `DOMAIN_DISTRICT`, `DOMAIN_LAND`, `DOMAIN_SEA` |  |

### REQUIREMENT_OPPONENT_UNIT_TAG_MATCHES
**Works on:** Combat

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Tag` |  |  |  | ✓ | `UNIT_CLASS_AIR_FIGHTER`, `UNIT_CLASS_CAVALRY,UNIT_CLASS_INFANTRY`, `UNIT_CLASS_MOUNTED`, `UNIT_CLASS_NAVAL`, `UNIT_CLASS_NAVAL_STEALTH`, `UNIT_CLASS_NAVAL_TREASURE` … (+2 more) |  |

### REQUIREMENT_PLAYER_AT_PEACE_X_TURNS_AGO
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `TurnsAgo` |  |  |  | ✓ | `10` |  |

### REQUIREMENT_PLAYER_BEHIND_TECH
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No |  | ✓ | `3` | Amount of techs player is behind. Cannot be less than 1 |

### REQUIREMENT_PLAYER_CIVILIZATION_TYPE_MATCHES
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `CivilizationType` |  | Yes |  | ✓ | `CIVILIZATION_ABBASID`, `CIVILIZATION_AKSUM`, `CIVILIZATION_AMERICA`, `CIVILIZATION_ASSYRIA`, `CIVILIZATION_BUGANDA`, `CIVILIZATION_BULGARIA` … (+37 more) | Comma seperated list of civilizations that player must be one of.<br>Kind: `KIND_CIVILIZATION` |
| `IsPastCivilization` | bool | No | `False` |  | `1` | If true, will look at the players past civilizations to determine if they were one of the listed |

### REQUIREMENT_PLAYER_COMPARES_NUM_NARRATIVE_TAGS_WITH_PLAYERS
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `-1` |  |
| `NarrativeTagType` |  |  |  | ✓ | `NARRATIVE_TAG_MILITARISTIC` |  |

### REQUIREMENT_PLAYER_COMPLETED_ESPIONAGE_ACTION
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Repeatable` | bool | No |  | ✓ | `1` | Whether the requirement is met every time the threshold is met |

### REQUIREMENT_PLAYER_CONQUERED_RELIGIOUS_CITY
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `DifferentThanFounded` | bool | No | `False` | ✓ | `1` | Conquered city must be different than founded religion |
| `DifferentThanMajority` | bool | No | `False` |  | `1` | Conquered city must be different than majority religion |
| `HasReligion` | bool | No | `True` |  | `0`, `1` | Conquered city must have a religion |

### REQUIREMENT_PLAYER_CONQUERED_SETTLEMENT_WITH_BUILDING
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `BuildingType` |  |  |  | ✓ | `BUILDING_ALTAR` |  |

### REQUIREMENT_PLAYER_CONQUERED_WONDER
**Works on:** Player<br>**Use only one of:** `IsAssociatedWonder` / `Wonder`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `IsAssociatedWonder` | bool | No | `False` |  | `1` | Used to specify a civs associated wonder instead of a specific wonder.  This will override Wonder parameter if it was also filled in.<br>Never used together with `Wonder` |
| `Wonder` | database | No |  |  | `WONDER_RED_FORT` | The specified wonder. It does use the constructible database, but will throw out non-wonder constructibles<br>Kind: `KIND_CONSTRUCTIBLE`<br>Never used together with `IsAssociatedWonder` |

### REQUIREMENT_PLAYER_CONQUERED_X_CITIES
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `CitiesConquered` |  |  |  | ✓ | `1`, `3`, `4` |  |
| `OnlyCapital` |  |  |  |  | `0`, `1` |  |

### REQUIREMENT_PLAYER_CONVERTS_OPPONENTS_TO_FOUNDED_RELIGION
**Works on:** Player<br>**Use only one of:** `Amount` / `AllPlayers`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `AllPlayers` | bool | No | `False` |  | `1` | Counts all alive majors.  It is an error to set with OnlyDistantLandsPlayers or OnlyHomelandsPlayers.<br>Never used together with `Amount` |
| `Amount` | int | No | `0` |  | `1` | How many players to count.  Default will count if another player has at least 1 settlement following your religion.  It is an error to set this and AllPlayers.<br>Never used together with `AllPlayers` |
| `MajorityOnly` | bool | No | `False` |  | `1` | Counts only players if their majority religion is your founded religion. |
| `OnlyDistantLandsPlayers` | bool | No | `False` |  | `1` | Counts only players in distant lands.  It is an error to set with AllPlayers or OnlyHomelandsPlayers. |
| `PlayerFounded` | bool | No | `False` | ✓ | `1` | Counts only the player's founded religion. |
| `PlayerMajority` | bool | No | `False` |  | `1` | Counts only the player's majority religion. |

### REQUIREMENT_PLAYER_DARK_AGE
**Works on:** Player<br>**Use only one of:** `Place` / `LegacyPathType`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `LegacyPathType` |  | Yes |  |  | `LEGACY_PATH_ANTIQUITY_CULTURE`, `LEGACY_PATH_ANTIQUITY_ECONOMIC`, `LEGACY_PATH_ANTIQUITY_MILITARY`, `LEGACY_PATH_ANTIQUITY_SCIENCE`, `LEGACY_PATH_EXPLORATION_CULTURE`, `LEGACY_PATH_EXPLORATION_ECONOMIC` … (+2 more) | The legacy path to check for completed milestones<br>Never used together with `Place` |
| `Place` |  |  |  |  | `2` | Never used together with `LegacyPathType` |

### REQUIREMENT_PLAYER_DECLARED_WAR
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `DeclaredByOpponent` |  |  |  |  | `1` |  |
| `DeclaredByOwner` |  |  |  | ✓ | `0`, `1` |  |
| `FirstWarDeclaredOnPlayer` |  |  |  |  | `1` |  |
| `HasAlly` |  |  |  |  | `1` |  |
| `WarType` |  |  |  |  | `FORMAL_WAR` |  |
| `WhileMet` |  |  |  |  | `1` |  |

### REQUIREMENT_PLAYER_DEFAULT_DEFEAT
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `UnitType` | database | No | `UNIT_FOUNDER` | ✓ | `UNIT_FOUNDER,UNIT_SETTLER` | If defined, the player must possess at least 1 'UnitType' or (if IgnoreCities is false) the player must possess at least one city.<br>Kind: `KIND_UNIT` |

### REQUIREMENT_PLAYER_DIPLOMACY_ENGAGED_WITH_X_CIVS
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `WithAll` | bool | No |  | ✓ | `1` | Whether it's required for the player to initiate diplomacy with all other major civs (discards the Amount value if true). |

### REQUIREMENT_PLAYER_DIPLOMACY_INDEPENDENT_UPDATE_TYPE_MATCHES
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `DiplomacyIndependentUpdateType` | text | Yes |  | ✓ | `DIPLOMACY_INDEPENDENT_DISPERSED`, `DIPLOMACY_INDEPENDENT_SUZERAINED` |  |

### REQUIREMENT_PLAYER_DIPLOMACY_IS_INVOLVED_WITH_X_ACTIONS
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ActionGroup` |  |  |  |  | `DIPLOMACY_ACTION_GROUP_ENDEAVOR` |  |
| `Amount` |  |  |  | ✓ | `10`, `3` |  |

### REQUIREMENT_PLAYER_DISCOVERED_NATURAL_WONDER
**Works on:** Game, Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `FeatureType` |  |  |  |  | `FEATURE_MOUNT_EVEREST` |  |

### REQUIREMENT_PLAYER_ELIGIBLE_CS_BONUS
**Works on:** City, Player, Plot, Unit

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `CityStateBonus` |  |  |  | ✓ | `CITY_STATE_BONUS_ANTIQUITY_1`, `CITY_STATE_BONUS_ANTIQUITY_10`, `CITY_STATE_BONUS_ANTIQUITY_11`, `CITY_STATE_BONUS_ANTIQUITY_12`, `CITY_STATE_BONUS_ANTIQUITY_13`, `CITY_STATE_BONUS_ANTIQUITY_14` … (+72 more) |  |

### REQUIREMENT_PLAYER_FIRST_TIME_SETTLEMENT_OCCUPATION
**Works on:** City

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `OwnerSettled` | bool | No | `False` |  | `1` |  |

### REQUIREMENT_PLAYER_FOUNDED_RELIGION_WITH_BELIEF
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `BeliefType` |  |  |  | ✓ | `BELIEF_BONUS_17`, `BELIEF_BONUS_18`, `BELIEF_BONUS_19`, `BELIEF_BONUS_20`, `BELIEF_BONUS_21`, `BELIEF_BONUS_22` … (+12 more) |  |

### REQUIREMENT_PLAYER_HANDICAP_AT
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Handicap` | text | Yes |  | ✓ | `DIFFICULTY_DEITY` | Specific Handicap |

### REQUIREMENT_PLAYER_HAS_ACTIVE_TRADITION
**Works on:** City, Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ActiveAtGoldenAge` | bool | No | `False` |  | `1` | If true, checks active tradition only at start of golden age. Defaults to false |
| `TraditionType` | database | No |  | ✓ | `TRADITION_ASSEMBLY_LINE`, `TRADITION_AUXILIA`, `TRADITION_AVANT_GARDE`, `TRADITION_BAYEUX_TAPESTRY`, `TRADITION_BREAD_DANCE`, `TRADITION_CAM_BINH` … (+41 more) | Kind: `KIND_TRADITION` |

### REQUIREMENT_PLAYER_HAS_AT_LEAST_INDEPENDENT_RELATIONSHIP
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `1` | ✓ | `4` | How many tokens are invested into the independent |

### REQUIREMENT_PLAYER_HAS_AT_LEAST_NUM_BUILDINGS
**Works on:** Player<br>**Use only one of:** `BuildingTag` / `BuildingType`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No |  |  | `1`, `10`, `12`, `2`, `3`, `4` … (+3 more) | The least number of buildings to match the requirement |
| `BuildingTag` | text | No |  |  | `CULTURE`, `DISTRICT_WALL`, `GOLD`, `MILITARY`, `MILL`, `PRODUCTION` … (+1 more) | The tags to be matched in an OR statement fashion<br>Never used together with `BuildingType` |
| `BuildingType` | database | No |  |  | `BUILDING_ACADEMY`, `BUILDING_ALTAR`, `BUILDING_AMPHITHEATER`, `BUILDING_ARENA`, `BUILDING_ARMORER`, `BUILDING_BARRACKS` … (+54 more) | The type on the buildings<br>Never used together with `BuildingTag` |
| `CurrentAge` | bool | No |  |  | `1` | Only buildings from this age |
| `DistantLands` | bool | No |  |  | `1` | Only in distant lands |

### REQUIREMENT_PLAYER_HAS_AT_LEAST_NUM_COASTAL_RAIDS
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No |  | ✓ | `5` | The least number of buildings to match the requirement |

### REQUIREMENT_PLAYER_HAS_AT_LEAST_NUM_GOSSIPS
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `AfterInit` | bool | No | `False` |  | `1` | Sets a turn requirement.  Gossip occurrences before the story was initialized will not be considered.  If used with AfterTurn, the higher of the two will be used instead |
| `AfterTurn` | int | No | `0` |  | `2000`, `5` | Sets a turn requirement.  Gossip occurrences before the turn set will not be considered. If used with AfterInit, the higher of the two will be used instead |
| `Amount` | int | No | `1` |  | `1`, `2`, `3`, `4`, `5` | How many of the listed gossips must have occurred for the requirement to be met.  Functions as an and/or manipulation |
| `Distance` | int | No | `-1` |  | `0`, `1`, `2`, `3`, `4` | Some gossips have a tile location where it occurred.  This sets a max distance of where two gossips must have occurred in order to be met.  If there are more than two gossips in the requirement, this will not check and will always be not met.  Default -1 means it isn't considered. |
| `DuplicateCount` | int | No |  |  | `10`, `2`, `20`, `3`, `4`, `5` … (+2 more) | When using 1 gossip requirement, how many of the same gossip must be met. Error to use multiple entries. |
| `GossipTypes` | database | No |  | ✓ | `GOSSIP_ACTIVATE_GREAT_PERSON01`, `GOSSIP_ALLIED01`, `GOSSIP_ALLIED01,GOSSIP_BECOME_SUZERAIN02`, `GOSSIP_ALLIED01,GOSSIP_BELIEF_ADDED02`, `GOSSIP_ALLIED01,GOSSIP_DIPLOMACY_RESPONSE02`, `GOSSIP_ARMY_FILLED01` … (+141 more) | Comma separated list of gossips to check against.  Each of these gossips becomes a new argument that can be used to provide additional parameters for the gossip.  This does expect two additional characters at the end to allow for duplicate gossip types with different parameters. eg If you want to check two GOSSIP_PILLAGE, enter GOSSIP_PILLAGE01 and GOSSIP_PILLAGE02.  The two additional characters must always be entered, regardless of duplicates or amount.<br>Kind: `KIND_GOSSIP` |
| `OrderedTurnWindow` |  |  |  |  | `10`, `1000`, `20` |  |
| `TurnWindow` | int | No | `-1` |  | `0`, `15` | A turn window in which the gossips must have occurred for the requirement to be met. The earliest gossip occurrence and the last must be within that turn window.  Default -1 means it isn't considered. |

### REQUIREMENT_PLAYER_HAS_AT_LEAST_NUM_MILITARY_UNITS
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` | ✓ | `1`, `10`, `15`, `2`, `20`, `25` … (+5 more) |  |
| `DomainType` | database | No |  |  | `DOMAIN_LAND`, `DOMAIN_SEA` |  |
| `UnitTag` | text | No |  |  | `UNIT_CLASS_AIRCRAFT`, `UNIT_CLASS_CAVALRY`, `UNIT_CLASS_ELITE_INFANTRY`, `UNIT_CLASS_INFANTRY`, `UNIT_CLASS_KESHIG`, `UNIT_CLASS_MEDJAY` … (+3 more) | Uses TAG vocabulary.  Tag can specify a number of units. Do not use with UnitType, UnitClass, or DomainType |

### REQUIREMENT_PLAYER_HAS_AT_LEAST_NUM_NARRATIVE_TAGS
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  |  | `1`, `10`, `2`, `3`, `4`, `5` … (+1 more) |  |
| `NarrativeTagType` |  |  |  | ✓ | `NARRATIVE_TAG_BAYEUX`, `NARRATIVE_TAG_BRAHMA`, `NARRATIVE_TAG_BRASS_PLATES`, `NARRATIVE_TAG_COMET`, `NARRATIVE_TAG_CRISIS_ANTIQUITY_LOYALTY`, `NARRATIVE_TAG_CRISIS_ANTIQUITY_PLAGUE` … (+61 more) |  |

### REQUIREMENT_PLAYER_HAS_AT_LEAST_NUM_TRIBUTARIES
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `2`, `3`, `5` |  |

### REQUIREMENT_PLAYER_HAS_AT_LEAST_NUM_TRIBUTARY_TYPES
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `UseMaxAmount` |  |  |  | ✓ | `1` |  |

### REQUIREMENT_PLAYER_HAS_AT_LEAST_NUM_UNIT_TYPE
**Works on:** Player<br>**Use only one of:** `UnitTag` / `UnitType`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1`, `10`, `15`, `2`, `3`, `4` |  |
| `CountReplacements` |  |  |  |  | `0`, `1` |  |
| `UnitTag` |  |  |  |  | `UNIT_CLASS_COMMAND`, `UNIT_CLASS_MAKE_TRADE_ROUTE`, `UNIT_CLASS_SIEGE`, `UNIT_CLASS_SOLDADERAS` | Never used together with `UnitType` |
| `UnitType` |  |  |  |  | `UNIT_ARMY_COMMANDER`, `UNIT_BATTLESHIP`, `UNIT_DREADNOUGHT`, `UNIT_FLEET_COMMANDER`, `UNIT_FRIGATE`, `UNIT_GALLEON` … (+11 more) | Never used together with `UnitTag` |

### REQUIREMENT_PLAYER_HAS_CITY_REVOLT
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `IsOwner` | bool | No | `True` | ✓ | `0`, `1` | True for if you own the settlement, false if city is revolting in your favour |

### REQUIREMENT_PLAYER_HAS_CITY_WITH_X_WORKERS
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `CityAmount` | int | Yes |  | ✓ | `1` |  |
| `WorkerAmount` | int | Yes |  | ✓ | `5` |  |

### REQUIREMENT_PLAYER_HAS_CIVILIZATION_OR_LEADER_TRAIT
**Works on:** City, Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `TraitType` |  |  |  | ✓ | `TRAIT_ABBASID`, `TRAIT_AKSUM`, `TRAIT_AMERICA`, `TRAIT_ASSYRIA`, `TRAIT_ATTRIBUTE_CULTURAL`, `TRAIT_ATTRIBUTE_ECONOMIC` … (+44 more) |  |

### REQUIREMENT_PLAYER_HAS_COMMANDERS_MAXED_DISCIPLINES
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `CommanderCount` | int | No | `1` | ✓ | `3` | How many commanders need the number of maxed disciplines. |
| `MaxedDisciplineCount` | int | No | `1` | ✓ | `2` | The required number of maxed disciplines per commander. |

### REQUIREMENT_PLAYER_HAS_COMMANDERS_WITH_X_LEVELS
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `CommanderCount` | int | No | `1` |  | `1`, `2`, `3` | How many commanders need the number of promotions. |
| `DomainType` | database | No |  |  | `DOMAIN_LAND` | What type of commanders to look at |
| `LevelCount` | int | No | `1` | ✓ | `1`, `2`, `3`, `5`, `8` | The required number of levels |
| `OnlyCommendations` |  |  |  |  | `0`, `1` |  |

### REQUIREMENT_PLAYER_HAS_COMPLETED_ATTRIBUTE_TREE
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `CompletedProgressionTreeType` |  | No |  |  | `TREE_ATTRIBUTE_CULTURAL`, `TREE_ATTRIBUTE_ECONOMIC`, `TREE_ATTRIBUTE_EXPANSIONIST`, `TREE_ATTRIBUTE_MILITARISTIC`, `TREE_ATTRIBUTE_POLITICAL`, `TREE_ATTRIBUTE_SCIENTIFIC` | The type of the tree to see if it was completed. |
| `TreesCompleted` |  | No |  |  | `2` | The amount of trees to see if they were completed. |
| `TreesInProgress` |  | No |  |  | `6` | The amount of trees to see that are currently in progress. |

### REQUIREMENT_PLAYER_HAS_COMPLETED_NARRATIVE_STORY
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `StoryType` | database | No |  | ✓ | `LEADER_CHAIN_1001B`, `LEADER_CHAIN_1002B`, `LEADER_CHAIN_1004B`, `LEADER_CHAIN_1006B`, `LEADER_CHAIN_1008B`, `LEADER_CHAIN_1009B` … (+200 more) | A specific story to complete.<br>Kind: `KIND_NARRATIVE_STORY` |

### REQUIREMENT_PLAYER_HAS_COMPLETED_PROGRESSION_TREE_NODE
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `MinDepth` |  |  |  |  | `1`, `2` |  |
| `ProgressionTreeNodeType` |  |  |  | ✓ | `NODE_CIVIC_AQ_ASSYRIA_KIBRAT_ARBA_I`, `NODE_CIVIC_AQ_CARTHAGE_SICILIAN_WARS`, `NODE_CIVIC_AQ_MAIN_CHIEFDOM`, `NODE_CIVIC_AQ_MAIN_CITIZENSHIP`, `NODE_CIVIC_AQ_MAIN_CODE_OF_LAWS`, `NODE_CIVIC_AQ_MAIN_DISCIPLINE` … (+66 more) |  |
| `TreeDepth` |  |  |  |  | `2` |  |

### REQUIREMENT_PLAYER_HAS_COMPLETED_PROJECT
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ProjectType` |  |  |  | ✓ | `PROJECT_BREAK_SOUND_BARRIER`, `PROJECT_LAUNCH_ROCKET`, `PROJECT_LAUNCH_SATELLITE`, `PROJECT_OPERATION_IVY`, `PROJECT_TRANS_OCEANIC_FLIGHT` |  |

### REQUIREMENT_PLAYER_HAS_COMPLETED_X_DIPLOMACY_ACTIONS
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ActionType` | database | No |  | ✓ | `DIPLOMACY_ACTION_GROUP_ESPIONAGE` | The diplomacy action group. If not set will be all action types.<br>Kind: `KIND_DIPLOMACY_ACTION_GROUP` |
| `Amount` | int | No | `0` | ✓ | `4` | How many actions have been completed. If both Amount and PlayerAmount are set it is an error. |

### REQUIREMENT_PLAYER_HAS_COMPLETED_X_PROGRESSION_TREE_NODES
**Works on:** Player<br>**Use only one of:** `CultureOnly` / `TechOnly`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `1` | ✓ | `1`, `2`, `4`, `6` | How many nodes must we have unlocked? |
| `CultureOnly` | bool | No | `False` |  | `1` | Do we only care about Civics nodes?<br>Never used together with `TechOnly` |
| `MasteredOnly` | bool | No | `False` |  | `1` | Do we only count Mastered nodes? |
| `TechOnly` | bool | No | `False` |  | `1` | Do we only care about Tech nodes?<br>Never used together with `CultureOnly` |

### REQUIREMENT_PLAYER_HAS_COMPLETED_X_STORIES
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | Yes |  | ✓ | `4` |  |

### REQUIREMENT_PLAYER_HAS_CONSTRUCTIBLE_FILLED_WITH_GREATWORKS
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No |  |  | `1` | How many great works it should be filled with, if unused will default to max for the constructible |
| `ConstructibleType` | database | Yes |  | ✓ | `BUILDING_LIBRARY`, `BUILDING_MUSEUM`, `WONDER_EL_ESCORIAL`, `WONDER_HERMITAGE` | The constructible to check against if filled.<br>Kind: `KIND_CONSTRUCTIBLE` |
| `Count` |  |  |  |  | `1` |  |

### REQUIREMENT_PLAYER_HAS_CONVERTED_X_SETTLEMENTS
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `1` | ✓ | `1`, `3`, `4`, `5` |  |
| `DistantLands` | bool | No | `False` |  | `1` | If true, it only counts settlements on distant lands |
| `OtherOnly` | bool | No | `False` |  | `1` | If true, it only counts the players settlements |

### REQUIREMENT_PLAYER_HAS_EXPLORED_X_TILES
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Repeatable` | int | No |  | ✓ | `1` | Whether the requirement is met every time the threshold is met |
| `Threshold` | int | No |  | ✓ | `100` | The amount of plots revealed on which the requirement is met |

### REQUIREMENT_PLAYER_HAS_FEATURE
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `FeatureType` |  |  |  | ✓ | `FEATURE_VIHREN` |  |

### REQUIREMENT_PLAYER_HAS_FOUNDED_X_CITIES
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No |  | ✓ | `1`, `4` | The amount of settlements founded on which the requirement is met |
| `OnlyTowns` | bool | No |  |  | `1` | Whether the requirement only counts settled towns (via Settlers) towards the amount |

### REQUIREMENT_PLAYER_HAS_GAINED_YIELD
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `DynamicProgressEventName` |  | Yes |  | ✓ | `CHALLENGE_EVENT_MONTHLY_GAIN_GOLD_TRIGGERED` | The name of an event that we need to send the dynamic progress data to. |
| `MinGameTurn` |  |  |  | ✓ | `2` |  |
| `YieldType` |  | Yes |  | ✓ | `YIELD_GOLD` | The type of the yield that player has to gain in order to meet this requirement. |

### REQUIREMENT_PLAYER_HAS_GOVERNMENT
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `GovernmentType` |  | Yes | `NO_GOVERNMENT` | ✓ | `GOVERNMENT_CLASSICAL_REPUBLIC`, `GOVERNMENT_DESPOTISM`, `GOVERNMENT_OLIGARCHY` | The government type to check for. |

### REQUIREMENT_PLAYER_HAS_HIGHER_PROGRESSION
**Works on:** Player<br>**Use only one of:** `CultureOnly` / `TechOnly`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `CultureOnly` |  |  |  |  | `1` | Never used together with `TechOnly` |
| `PlayerPercentile` |  |  |  | ✓ | `50` |  |
| `ProgressionTreeType` |  |  |  | ✓ | `TREE_CIVICS_AQ_MAIN,TREE_CIVICS_EX_MAIN,TREE_CIVICS_MO_MAIN`, `TREE_TECHS_AQ,TREE_TECHS_EX,TREE_TECHS_MO` |  |
| `TechOnly` |  |  |  |  | `1` | Never used together with `CultureOnly` |

### REQUIREMENT_PLAYER_HAS_IDEOLOGY
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `HasAnyIdeology` | bool | No | `False` | ✓ | `1` | If this is true, this requirement will be met if the player has any ideology. Overrides the IdeologyType argument. |

### REQUIREMENT_PLAYER_HAS_IMPROVEMENT_HIT_WITH_FERTILITY
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `EventOperator` | database | No |  | ✓ | `FLOODPLAIN` | The type of improvement that gets fertilized by random event |
| `ImprovementType` | database | No |  | ✓ | `IMPROVEMENT_BARAY` | The type of improvement that gets fertilized by random event |

### REQUIREMENT_PLAYER_HAS_NEGATIVE_YIELD_PER_TURN
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `YieldType` |  |  |  | ✓ | `YIELD_GOLD` |  |

### REQUIREMENT_PLAYER_HAS_NUM_RESOURCES_ASSIGNED
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No |  | ✓ | `15`, `8` | The number of resources slotted |
| `ResourceClassType` | database | No |  |  | `RESOURCECLASS_FACTORY` | The resource class type, such as RESOURCECLASS_FACTORY<br>Kind: `KIND_RESOURCECLASS` |

### REQUIREMENT_PLAYER_HAS_PLUNDERED_X_TRADE_ROUTES
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Count` |  |  |  | ✓ | `2` |  |

### REQUIREMENT_PLAYER_HAS_RESOURCE
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `All` |  |  |  |  | `1` |  |
| `Produced` |  |  |  |  | `1` |  |
| `ResourceType` |  |  |  | ✓ | `RESOURCE_CITRUS`, `RESOURCE_DATES`, `RESOURCE_FISH` |  |

### REQUIREMENT_PLAYER_HAS_SETTLEMENTS_WITH_POPULATION
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | Yes |  | ✓ | `1` |  |
| `RuralPopulation` | int | No |  | ✓ | `10` |  |

### REQUIREMENT_PLAYER_HAS_SPENT_ATTRIBUTE_POINT
**Works on:** City, Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `AttributeType` |  |  |  | ✓ | `ATTRIBUTE_CULTURAL`, `ATTRIBUTE_ECONOMIC`, `ATTRIBUTE_EXPANSIONIST`, `ATTRIBUTE_MILITARISTIC`, `ATTRIBUTE_POLITICAL`, `ATTRIBUTE_SCIENTIFIC` |  |

### REQUIREMENT_PLAYER_HAS_UNHAPPY_CITIES
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Count` |  |  |  |  | `1`, `2`, `3` |  |
| `OnlyCities` |  |  |  |  | `1` |  |
| `OnlyConquered` |  |  |  |  | `1` |  |
| `OnlyDistantLands` |  |  |  |  | `1` |  |
| `OnlyFounded` |  |  |  |  | `1` |  |

### REQUIREMENT_PLAYER_HAS_UNIQUE_QUARTER
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `UniqueQuarterType` |  | No |  | ✓ | `QUARTER_TOFI_A` | Set Value to the enum for the quarter or set to NO_QUARTER if want to check presence of ANY unique quarter |

### REQUIREMENT_PLAYER_HAS_UNLOCK
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `UnlockTypes` |  |  |  | ✓ | `UNLOCK_WON_CULTURAL_VICTORY_2` |  |

### REQUIREMENT_PLAYER_HAS_UNLOCKED_SPECIFIC_REWARD
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Reverse` |  |  |  |  | `1` |  |
| `RewardId` |  |  |  | ✓ | `STRATEGYCARD_ADA_LOVELACE_EXPLORATION_1`, `STRATEGYCARD_ADA_LOVELACE_MODERN_1`, `STRATEGYCARD_AMINA_EXPLORATION_1`, `STRATEGYCARD_AMINA_MODERN_1`, `STRATEGYCARD_ASHOKA_ALT_EXPLORATION_1`, `STRATEGYCARD_ASHOKA_ALT_MODERN_1` … (+126 more) |  |

### REQUIREMENT_PLAYER_HAS_VICTORY_POINTS_FOR_TYPE
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `GreatPersonIndividual` |  |  |  | ✓ | `GREAT_PERSON_INDIVIDUAL_VICTORY_JOHN_MAYNARD_KEYNES` |  |
| `OtherAliveMajors` |  |  |  | ✓ | `1` |  |
| `Points` |  |  |  | ✓ | `1` |  |
| `VictoryType` |  |  |  | ✓ | `VICTORY_MODERN_ECONOMIC` |  |

### REQUIREMENT_PLAYER_HAS_X_ALLIANCES
**Works on:** City, Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` | ✓ | `1`, `2`, `3` | How many other players must you have alliances with? |
| `IsExactAmount` | bool | No | `False` |  | `1` | Are we unmet when you have more than this many alliances? |
| `IsRepeatable` | bool | No | `False` |  | `1` | Will we trigger more than once? |

### REQUIREMENT_PLAYER_HAS_X_CITIES_WITH_BUILDING_SET
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ConstructibleType` |  |  |  | ✓ | `BUILDING_ACADEMY,BUILDING_UNIVERSITY,BUILDING_MUSEUM`, `BUILDING_ALTAR,BUILDING_FISHING_QUAY`, `BUILDING_ALTAR,BUILDING_MONUMENT`, `BUILDING_CANNERY,BUILDING_GROCER`, `BUILDING_FACTORY`, `BUILDING_MEDIEVAL_WALLS` … (+12 more) |  |
| `Count` |  |  |  |  | `1`, `2`, `3`, `4`, `5` |  |

### REQUIREMENT_PLAYER_HAS_X_DISTINCTIVE_BUILDINGS_FROM_CURRENT_AGE
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Count` |  |  |  | ✓ | `15` |  |

### REQUIREMENT_PLAYER_HAS_X_GREAT_WORKS
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Count` |  |  |  | ✓ | `1`, `2`, `3`, `5`, `6`, `8` |  |
| `IncludeArchived` |  |  |  |  | `0` |  |
| `ObjectType` |  |  |  | ✓ | `GREATWORKOBJECT_ARTIFACT`, `GREATWORKOBJECT_RELIC`, `GREATWORKOBJECT_WRITING` |  |

### REQUIREMENT_PLAYER_HAS_X_IMPORTED_RESOURCES
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Count` |  |  |  | ✓ | `10` |  |

### REQUIREMENT_PLAYER_HAS_X_INFECTED_SETTLEMENTS
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  | No |  | ✓ | `6` | The number of settlements to check for. |

### REQUIREMENT_PLAYER_HAS_X_MASTERIES
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No |  | ✓ | `1` | The amount of masteries (technological and cultural) reached on which the requirement is met |

### REQUIREMENT_PLAYER_HAS_X_RELATIONSHIPS
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` | ✓ | `1`, `3` | How many other players must you have this relationship with? |
| `DiplomacyPlayerRelationships` |  |  |  | ✓ | `PLAYER_RELATIONSHIP_FRIENDLY`, `PLAYER_RELATIONSHIP_UNFRIENDLY` |  |

### REQUIREMENT_PLAYER_HAS_X_RELIGIONS
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` | ✓ | `3` | The required number of different religions. |
| `MajorityOnly` | bool | No | `True` |  | `0` | The religions must be the majority in a city. |
| `OnlyFounded` | bool | No |  |  | `1` | Only counts settlements you founded. |

### REQUIREMENT_PLAYER_HAS_X_RESOURCES
**Works on:** Player<br>**Use only one of:** `Amount` / `ResourceType`<br>**Use only one of:** `ResourceClass` / `ResourceType`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  |  | `6` | Never used together with `ResourceType` |
| `ResourceClass` | database | No |  |  | `RESOURCECLASS_FACTORY` | Which resources to check the player has.<br>Kind: `KIND_RESOURCECLASS`<br>Never used together with `ResourceType` |
| `ResourceType` | database | Yes |  |  | `RESOURCE_COCOA,RESOURCE_FURS,RESOURCE_SPICES,RESOURCE_SUGAR,RESOURCE_TEA,RESOURCE_TRUFFLES`, `RESOURCE_COCOA,RESOURCE_TEA,RESOURCE_SUGAR,RESOURCE_SPICES`, `RESOURCE_HORSES,RESOURCE_GOLD,RESOURCE_MARBLE`, `RESOURCE_RICE`, `RESOURCE_TEA,RESOURCE_COCOA`, `RESOURCE_TIN` … (+1 more) | Which resources to check the player has.  Can be a comma separated list.<br>Kind: `KIND_RESOURCE`<br>Never used together with `ResourceClass`, `Amount` |

### REQUIREMENT_PLAYER_HAS_X_RESOURCES_IN_ONE_CITY
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Count` |  |  |  | ✓ | `10`, `8` |  |

### REQUIREMENT_PLAYER_HAS_X_RESOURCE_TYPE
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1`, `2`, `3`, `5` |  |
| `ResourceType` |  |  |  |  | `RESOURCE_CAMELS`, `RESOURCE_CLAY`, `RESOURCE_LLAMAS`, `RESOURCE_TURTLES` |  |

### REQUIREMENT_PLAYER_HAS_X_SETTLEMENTS
**Works on:** City, Player<br>**Use only one of:** `Amount` / `RequiredCount`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  |  | `1` | Never used together with `RequiredCount` |
| `CountPerConqueredSettlement` |  |  |  |  | `1` |  |
| `CountPerOwnSettlement` |  |  |  |  | `1`, `2` |  |
| `Inverse` |  |  |  |  | `1` |  |
| `OnlyCities` |  |  |  |  | `1` |  |
| `OnlyHomelands` |  |  |  |  | `0`, `1` |  |
| `OnlyTowns` |  |  |  |  | `0` |  |
| `RequiredCount` |  |  |  |  | `1`, `2`, `3`, `4`, `5`, `6` … (+1 more) | Never used together with `Amount` |
| `RequiresExactCount` |  |  |  |  | `1` |  |

### REQUIREMENT_PLAYER_HAS_X_SETTLEMENTS_AT
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `2`, `3` |  |
| `SettlementLocationType` |  |  |  | ✓ | `SETTLEMENT_LOCATION_COAST`, `SETTLEMENT_LOCATION_ISLAND`, `SETTLEMENT_LOCATION_LAKE`, `SETTLEMENT_LOCATION_MOUNTAIN`, `SETTLEMENT_LOCATION_NAVIGABLE_RIVER` |  |
| `Tiles` |  |  |  |  | `1`, `15`, `3`, `5` |  |

### REQUIREMENT_PLAYER_HAS_X_SETTLEMENTS_FOREIGN_HEMISPHERE
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Count` |  |  |  | ✓ | `1`, `2`, `3`, `4` |  |

### REQUIREMENT_PLAYER_HAS_X_SETTLEMENTS_IN_BIOME
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `BiomeType` |  | No |  | ✓ | `BIOME_GRASSLAND,BIOME_PLAINS`, `BIOME_TROPICAL`, `BIOME_TROPICAL,BIOME_DESERT`, `BIOME_TUNDRA` | A list of biome types, if multiple biome types are given the count will include settlements in both types. |
| `Count` |  | No |  | ✓ | `3` | The number of settlements needed. |
| `OnlyDistantLands` |  | No |  |  | `0`, `1` | If true, only counts settlements in distant lands. |

### REQUIREMENT_PLAYER_HAS_X_SETTLEMENTS_WITH_RELIGION
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `-1` | ✓ | `4`, `5` | The required number of settlements that must follow a religion. Defaults to all settlements. |
| `OnlyFounded` | int | No | `True` | ✓ | `1` | If true, the cities must follow a religion you founded. Defaults to true |

### REQUIREMENT_PLAYER_HAS_X_STARTING_YIELD
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `250` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_DIPLOMACY` |  |

### REQUIREMENT_PLAYER_HAS_X_TOWNS_PRODUCING_PROJECT
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Count` |  |  |  | ✓ | `1`, `3`, `5` |  |
| `DistantLandsOnly` |  |  |  |  | `1` |  |
| `ProjectType` |  |  |  | ✓ | `PROJECT_TOWN_FORT`, `PROJECT_TOWN_PRODUCTION` |  |

### REQUIREMENT_PLAYER_HAS_X_TRADE_ROUTES_WITH_PLAYER
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `AllPlayers` | bool | No | `False` |  | `1` | Whether to sum up all players for amount. |
| `Amount` | int | Yes |  | ✓ | `1`, `2`, `3`, `4`, `5` | The required number of trade routes established |
| `DistantLands` |  |  |  |  | `1` |  |
| `DomainType` | text | No |  |  | `DOMAIN_SEA` | Is this boost to land routes or sea routes |

### REQUIREMENT_PLAYER_HAS_X_URBAN_DISTRICTS_WITH_YIELD
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Count` |  |  |  | ✓ | `3`, `4`, `5` |  |
| `YieldAmount` |  |  |  | ✓ | `30`, `40` |  |

### REQUIREMENT_PLAYER_HAS_X_VICTORY_POINTS
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `LegacyPathType` |  |  |  | ✓ | `LEGACY_PATH_ANTIQUITY_CULTURE`, `LEGACY_PATH_ANTIQUITY_ECONOMIC`, `LEGACY_PATH_ANTIQUITY_MILITARY`, `LEGACY_PATH_EXPLORATION_CULTURE`, `LEGACY_PATH_EXPLORATION_ECONOMIC`, `LEGACY_PATH_EXPLORATION_MILITARY` … (+1 more) |  |
| `VPNeeded` |  |  |  | ✓ | `12`, `25`, `30`, `5`, `7` |  |

### REQUIREMENT_PLAYER_HAS_X_WARS
**Works on:** City, Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No | `0` | ✓ | `1`, `3` | How many other players must you have alliances with? |
| `CivilizationType` | database | No |  |  | `CIVILIZATION_ABBASID`, `CIVILIZATION_MUGHAL`, `CIVILIZATION_PERSIA`, `CIVILIZATION_ROME` | A war with a specific (other) Civilization?<br>Kind: `KIND_CIVILIZATION` |
| `DeclaredByOpponent` | bool | No | `False` |  | `1` | Exclude wars declared by the owner? |
| `WarType` | database | No |  |  | `FORMAL_WAR` | A specific type of war?<br>Kind: `KIND_WAR` |

### REQUIREMENT_PLAYER_HAS_X_WAR_SUPPORT
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No |  |  | `1`, `4`, `8` | The amount of support required. If MoreThanOpponent or LessThanOpponent is set, then it is difference of tokens between for/against. Otherwise it is total tokens |
| `LessThanOpponent` | bool | No |  |  | `1` | bool for if we are checking for less support than opponents. Amount will compare total against minus total for. |
| `MoreThanOpponent` | bool | No |  |  | `1` | bool for if we are checking for more support than opponents. Amount will compare total for minus total against. |

### REQUIREMENT_PLAYER_HAS_X_WONDERS
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Count` |  |  |  | ✓ | `3`, `4` |  |
| `OriginalConstructor` |  |  |  |  | `0`, `1` |  |
| `RequiresCurrentAge` |  |  |  |  | `1` |  |

### REQUIREMENT_PLAYER_HAS_X_WORKERS
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | Yes |  | ✓ | `10`, `12`, `16`, `8` |  |

### REQUIREMENT_PLAYER_INITIATED_DIPLOMACY_ACTION_RESPONSE_TYPE_MATCHES
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ResponseType` |  |  |  | ✓ | `DIPLOMACY_RESPONSE_ACCEPT`, `DIPLOMACY_RESPONSE_REJECT` |  |

### REQUIREMENT_PLAYER_IS_ATTACKING
**Works on:** Combat

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Inverse` |  |  |  |  | `1` |  |

### REQUIREMENT_PLAYER_IS_AT_PEACE_WITH_ALL_MAJORS
**Works on:** City, Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `OtherPlayer` |  |  |  |  | `Self` |  |

### REQUIREMENT_PLAYER_IS_AT_WAR_WITH_OPPOSING_IDEOLOGY
**Works on:** City, Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `IdeologyType` | text | No | `NO_IDEOLOGY` |  | `IDEOLOGY_DEMOCRACY` | To specify a specific opposing ideology. |

### REQUIREMENT_PLAYER_LEADER_TYPE_MATCHES
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `AcceptVariation` |  |  |  |  | `1` |  |
| `LeaderType` |  | Yes |  | ✓ | `LEADER_ADA_LOVELACE`, `LEADER_AMINA`, `LEADER_ASHOKA`, `LEADER_ASHOKA_ALT`, `LEADER_AUGUSTUS`, `LEADER_BENJAMIN_FRANKLIN` … (+27 more) | Kind: `KIND_LEADER` |

### REQUIREMENT_PLAYER_LEGACY_PATH_MILESTONE_ACHIEVED
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `AgeProgressionMilestoneType` |  | Yes |  | ✓ | `ANTIQUITY_CULTURE_MILESTONE_1`, `ANTIQUITY_CULTURE_MILESTONE_2`, `ANTIQUITY_CULTURE_MILESTONE_3`, `ANTIQUITY_ECONOMIC_MILESTONE_1`, `ANTIQUITY_ECONOMIC_MILESTONE_2`, `ANTIQUITY_ECONOMIC_MILESTONE_3` … (+18 more) | The milestone which has been achieved.<br>Kind: `KIND_AGE_PROGRESSION_MILESTONE` |

### REQUIREMENT_PLAYER_MET_IMMEDIATE_GOSSIP
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `GOSSIP_CONSTRUCT_BUILDING` |  |  |  |  | `Hash,IsWonder,1` |  |
| `GOSSIP_CONSTRUCT_BUILDING01` |  |  |  |  | `Hash,ConstructibleType,BUILDING_ALTAR`, `Hash,ConstructibleType,BUILDING_UNIVERSITY` |  |
| `GOSSIP_DIPLOMACY_RESPONSE` |  |  |  |  | `Hash,DiplomacyResponseType,DIPLOMACY_RESPONSE_REJECT,Hash,DiplomacyActionType,DIPLOMACY_ACTION_IMPROVE_TRADE_RELATIONS,Hash,OtherPlayer,Self`, `Hash,OtherPlayer,Self,Hash,DiplomacyResponseType,DIPLOMACY_RESPONSE_REJECT,Hash,DiplomacyActionGroup,DIPLOMACY_ACTION_GROUP_ENDEAVOR` |  |
| `GOSSIP_PILLAGE` |  |  |  |  | `Hash,ResourceType,RESOURCE_RUBIES,Hash,IsForeignHemisphere,1` |  |
| `GOSSIP_UNIT_COMBAT_DEATH` |  |  |  |  | `Hash,OtherPlayer,Self,Hash,DyingUnitType,UNIT_TREASURE_FLEET` |  |
| `GossipTypes` | database | No |  | ✓ | `GOSSIP_CONSTRUCT_BUILDING`, `GOSSIP_DIPLOMACY_RESPONSE`, `GOSSIP_MAKE_DOW`, `GOSSIP_MAKE_PEACE`, `GOSSIP_PILLAGE`, `GOSSIP_UNIT_COMBAT_DEATH` | Single gossip to check against.<br>Kind: `KIND_GOSSIP` |

### REQUIREMENT_PLAYER_MET_NUM_CIVS
**Works on:** Player<br>**Use only one of:** `ForeignHemisphere` / `HomeHemisphere`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  |  | `1` |  |
| `ForeignHemisphere` |  |  |  |  | `1` | Never used together with `HomeHemisphere` |
| `HomeHemisphere` |  |  |  |  | `1` | Never used together with `ForeignHemisphere` |

### REQUIREMENT_PLAYER_OVERBUILDS
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `AnyOverbuild` | bool | No |  |  | `1` | Overbuilding doesn't track improvements, but this will allow it.  Not compatible with NewCosntructibleType. |
| `BiomeType` | database | No |  |  | `BIOME_TUNDRA` | The biome of the location<br>Kind: `KIND_BIOME` |
| `NewConstructibleType` | database | No |  |  | `BUILDING_TEMPLE` | The constructible replacing the old one<br>Kind: `KIND_CONSTRUCTIBLE` |
| `OldConstructibleType` | database | No |  |  | `BUILDING_ALTAR`, `BUILDING_ARENA`, `BUILDING_LIBRARY`, `BUILDING_TAVERN`, `BUILDING_UNIVERSITY`, `BUILDING_WHARF` … (+2 more) | The constructible being replaced<br>Kind: `KIND_CONSTRUCTIBLE` |

### REQUIREMENT_PLAYER_PLOTS_REVEALED_ARE_X
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `PlotsRevealed` | int | No |  | ✓ | `100` | The amount of plots revealed on which the requirement is met |

### REQUIREMENT_PLAYER_PRODUCES_AT_LEAST_X_RESOURCE
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  |  | `1`, `2`, `3`, `5` |  |
| `DistantLandsOnly` |  |  |  |  | `1` |  |
| `PlayerCount` |  |  |  |  | `2` |  |
| `ResourceType` |  |  |  | ✓ | `RESOURCE_CAMELS`, `RESOURCE_COAL`, `RESOURCE_COTTON`, `RESOURCE_DYES`, `RESOURCE_FURS`, `RESOURCE_GOLD` … (+8 more) |  |

### REQUIREMENT_PLAYER_RAZED_X_CITIES
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |

### REQUIREMENT_PLAYER_RECONQUERED_X_CITIES
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Count` |  | No |  | ✓ | `1` | The number of times a player must have reconquered a settlement they lost in the same age. |

### REQUIREMENT_PLAYER_SPECIFIC_WONDER_BUILT
**Works on:** Player<br>**Use only one of:** `AnyWonder` / `ConstructibleType`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `AnyWonder` | bool | No | `False` |  | `1` | Whether to trigger on building any wonder.<br>Never used together with `ConstructibleType` |
| `ConstructibleType` | text | No |  |  | `WONDER_ANGKOR_WAT`, `WONDER_BATTERSEA_POWER_STATION`, `WONDER_BOROBUDUR`, `WONDER_BOUDHANATH`, `WONDER_BRANDENBURG_GATE`, `WONDER_BRIHADEESWARAR_TEMPLE` … (+37 more) | Never used together with `AnyWonder` |

### REQUIREMENT_PLAYER_STARTS_TRADE_ROUTE_WITH_MATCHING_BUILDING
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `BuildingType` | database | No |  | ✓ | `BUILDING_ALTAR` | The building both endpoints must have. |

### REQUIREMENT_PLAYER_TOTAL_DISTRICTS
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `37` |  |
| `DistrictClass` |  |  |  | ✓ | `URBAN` |  |

### REQUIREMENT_PLAYER_TOTAL_IMPROVED_RESOURCES
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `3` |  |
| `ResourceType` |  |  |  | ✓ | `RESOURCE_CAMELS`, `RESOURCE_FISH`, `RESOURCE_FURS`, `RESOURCE_GOLD`, `RESOURCE_HIDES`, `RESOURCE_HORSES` … (+9 more) |  |

### REQUIREMENT_PLAYER_TOTAL_POPULATION
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `100`, `125`, `15`, `25`, `40`, `50` |  |

### REQUIREMENT_PLAYER_TRADES_FOR_X_RESOURCES
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ResourceType` | database | Yes |  | ✓ | `RESOURCE_GOLD,RESOURCE_IVORY,RESOURCE_DYES,RESOURCE_SILK`, `RESOURCE_JADE`, `RESOURCE_RUBIES`, `RESOURCE_SILVER`, `RESOURCE_TIN`, `RESOURCE_WHALES,RESOURCE_PEARLS` … (+1 more) | Which resource to check for trading.  Can be a comma separated list.<br>Kind: `KIND_RESOURCE` |

### REQUIREMENT_PLAYER_TRADES_WITH_PLAYERS_AT_WAR
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No |  | ✓ | `2` | The number of trade routes to have with each of the players. |

### REQUIREMENT_PLAYER_TRADES_WITH_X_PLAYERS
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | No |  |  | `2`, `3` | The amount of unique trade partners required.  If amount and percent not specified it is every major player |
| `Percent` | int | No |  |  | `66` | The percent of alive players to trade with. If amount and percent not specified it is every major player |

### REQUIREMENT_PLAYER_TRADES_X_RESOURCES
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ResourceType` | database | Yes |  | ✓ | `RESOURCE_SILK` | Which resource to check for trading.  Can be a comma separated list.<br>Kind: `KIND_RESOURCE` |

### REQUIREMENT_PLAYER_TRADE_ROUTE_HAS_X_RESOURCES
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` | int | Yes |  | ✓ | `5` | The required number of resources gained from a trade route |

### REQUIREMENT_PLAYER_TRADITION_SLOTS
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `MinUnlocked` |  |  |  | ✓ | `8` |  |
| `SlotTypes` |  |  |  | ✓ | `POLICY_CULTURE_SLOT,TRADITION_CULTURE_SLOT` |  |

### REQUIREMENT_PLAYER_TRIGGERED_DISCOVERY
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Any` |  |  |  |  | `1` |  |

### REQUIREMENT_PLAYER_UNIT_DESTROYS_DISTRICT_DEFENSES
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `UnitTag` | text | No |  | ✓ | `UNIT_CLASS_SIEGE` | Uses TAG vocabulary.  Tag can specify a number of units. Do not use with UnitType, UnitClass, or DomainType |

### REQUIREMENT_PLAYER_UNIT_DESTROYS_DISTRICT_DEFENSES_TRIGGER
**Works on:** Unit

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `UnitTag` | text | No |  | ✓ | `UNIT_CLASS_COMBAT` | Uses TAG vocabulary.  Tag can specify a number of units. Do not use with UnitType, UnitClass, or DomainType |

### REQUIREMENT_PLAYER_VICTORY_PLACED
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Place` |  | Yes |  | ✓ | `1` | The minimum place required to be met, or if specific, the exact place that needs to be met |
| `Specific` |  | No | `False` | ✓ | `1` | Wether the place needs to be exact, or at a minimum |
| `VictoryClass` |  | No |  | ✓ | `VICTORY_CLASS_CULTURE`, `VICTORY_CLASS_ECONOMIC`, `VICTORY_CLASS_MILITARY`, `VICTORY_CLASS_SCIENCE` | The victory class type to check |

### REQUIREMENT_PLAYER_YIELD_PER_TURN_LEAD
**Works on:** Player

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `YieldType` |  |  |  | ✓ | `YIELD_DIPLOMACY` |  |

### REQUIREMENT_PLOT_ADJACENT_CONSTRUCTIBLE_TYPE_MATCHES
**Works on:** City

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ConstructibleType` |  |  |  | ✓ | `BUILDING_CITY_HALL`, `BUILDING_PALACE`, `WONDER_EL_ESCORIAL` |  |
| `MaxRange` |  |  |  | ✓ | `6`, `7`, `9` |  |

### REQUIREMENT_PLOT_ADJACENT_FEATURE_TYPE_MATCHES
**Works on:** City, Plot

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `FeatureType` |  |  |  | ✓ | `FEATURE_BARRIER_REEF`, `FEATURE_GREAT_BLUE_HOLE`, `FEATURE_GULLFOSS`, `FEATURE_HOERIKWAGGO`, `FEATURE_IGUAZU_FALLS`, `FEATURE_MANGROVE` … (+2 more) |  |

### REQUIREMENT_PLOT_ADJACENT_FRIENDLY_UNIT_TAG_MATCHES
**Works on:** Combat, Unit

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `IncludeCenter` | bool | No | `True` |  | `0` | Whether or not to include the center hex. |
| `Tag` | text | Yes |  | ✓ | `UNIT_CLASS_CAVALRY`, `UNIT_CLASS_COMBAT`, `UNIT_CLASS_COMMAND`, `UNIT_CLASS_GUSA`, `UNIT_CLASS_HOPLITE`, `UNIT_CLASS_INFANTRY` | The tag to match against. |

### REQUIREMENT_PLOT_ADJACENT_NUM_ENEMY_UNITS
**Works on:** Combat, Unit

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `NumUnits` | int | Yes |  | ✓ | `2` | Minimum number of enemy units |

### REQUIREMENT_PLOT_ADJACENT_TERRAIN_TYPE_MATCHES
**Works on:** City, Combat, Plot, Unit

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `TerrainType` |  |  |  | ✓ | `TERRAIN_MOUNTAIN` |  |

### REQUIREMENT_PLOT_ADJACENT_TO_OWNER
**Works on:** Combat, Plot, Unit

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `MaxDistance` |  |  |  |  | `3` |  |
| `MinDistance` |  |  |  |  | `1` |  |

### REQUIREMENT_PLOT_ADJACENT_TO_RIVER
**Works on:** City

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Navigable` |  |  |  |  | `1` |  |

### REQUIREMENT_PLOT_ADJACENT_UNIT_TAG_MATCHES
**Works on:** Unit

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `IncludeCenter` | bool | No | `True` | ✓ | `0` | Whether or not to include the center hex. |
| `Tag` | text | Yes |  | ✓ | `UNIT_CLASS_XUNLEICHONG` | The tag to match against. |

### REQUIREMENT_PLOT_BIOME_TYPE_MATCHES
**Works on:** City, Combat, Plot, Unit

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `BiomeType` |  |  |  | ✓ | `BIOME_DESERT`, `BIOME_DESERT, BIOME_PLAINS`, `BIOME_MARINE`, `BIOME_PLAINS`, `BIOME_TROPICAL`, `BIOME_TUNDRA` |  |

### REQUIREMENT_PLOT_DISTRICT_CLASS
**Works on:** City, District, Plot

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `DistrictClass` |  |  |  | ✓ | `CITYCENTER`, `CITYCENTER, URBAN`, `CITYCENTER, URBAN, WONDER`, `CITY_CENTER`, `RURAL`, `RURAL, URBAN, CITYCENTER` … (+4 more) |  |

### REQUIREMENT_PLOT_FEATURE_TYPE_MATCHES
**Works on:** Combat, Plot, Unit

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `FeatureClassType` | database | No |  | ✓ | `FEATURE_CLASS_FLOODPLAIN`, `FEATURE_CLASS_VEGETATED`, `FEATURE_CLASS_WET` | Kind: `KIND_FEATURE_CLASS` |

### REQUIREMENT_PLOT_HAS_APPEAL
**Works on:** Plot

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `UseAppealHappinessThreshold` |  | No | `False` | ✓ | `1` | Uses the APPEAL_FOR_HAPPINESS_TILE_YIELD() value set in Global Parameters as the Amount. |

### REQUIREMENT_PLOT_HAS_CONSTRUCTIBLE
**Works on:** District, Plot, Unit<br>**Use only one of:** `Tag` / `ConstructibleType`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ConstructibleType` |  | No |  |  | `BUILDING_ALTAR`, `BUILDING_CITADEL`, `BUILDING_CITY_HALL`, `BUILDING_HOSPITAL`, `BUILDING_KUH_NAH`, `BUILDING_MOTTE` … (+17 more) | The specific constructible to check for<br>Never used together with `Tag` |
| `Tag` |  | No |  |  | `CULTURE`, `FORTIFICATION`, `HAPPINESS` | The constructible tag to check for<br>Never used together with `ConstructibleType` |

### REQUIREMENT_PLOT_HAS_NUM_CONSTRUCTIBLES
**Works on:** Plot

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |
| `ConstructibleClass` |  |  |  | ✓ | `BUILDING` |  |

### REQUIREMENT_PLOT_HAS_ROUTE_TYPE
**Works on:** Plot

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `RouteType` | database | Yes |  | ✓ | `ROUTE_STAATSEISENBAHN` | The route expected.<br>Kind: `KIND_ROUTE` |

### REQUIREMENT_PLOT_HAS_YIELD
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `1` |  |
| `YieldType` |  |  |  | ✓ | `YIELD_HAPPINESS` |  |

### REQUIREMENT_PLOT_IN_COMMAND_RADIUS
**Works on:** Unit

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `UnitType` |  |  |  |  | `UNIT_OTTRU` |  |

### REQUIREMENT_PLOT_IS_RIVER
**Works on:** Plot

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Minor` |  |  |  |  | `1` |  |
| `Navigable` |  |  |  |  | `1` |  |

### REQUIREMENT_PLOT_NEAR_CAPITAL
**Works on:** Plot

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `MaxDistance` | int | Yes | `999` | ✓ | `3` |  |
| `OwnedByCapital` | bool | No |  | ✓ | `1` |  |

### REQUIREMENT_PLOT_RESOURCE_CLASS_TYPE_MATCHES
**Works on:** Plot

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ResourceClass` |  |  |  | ✓ | `RESOURCECLASS_TREASURE` |  |

### REQUIREMENT_PLOT_RESOURCE_TYPE_MATCHES
**Works on:** Plot

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ResourceType` |  |  |  | ✓ | `RESOURCE_CITRUS`, `RESOURCE_CRABS`, `RESOURCE_HARDWOOD`, `RESOURCE_HIDES`, `RESOURCE_HORSES`, `RESOURCE_LLAMAS` … (+4 more) |  |

### REQUIREMENT_PLOT_TERRAIN_TYPE_MATCHES
**Works on:** Combat, Plot, Unit

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `TerrainType` |  |  |  | ✓ | `TERRAIN_COAST`, `TERRAIN_FLAT`, `TERRAIN_HILL`, `TERRAIN_MOUNTAIN`, `TERRAIN_NAVIGABLE_RIVER` |  |

### REQUIREMENT_PLOT_UNIQUE_QUARTER
**Works on:** Plot, Unit

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `UniqueQuarterType` |  |  |  |  | `QUARTER_HAVEN`, `QUARTER_KULLIYE`, `QUARTER_TOFI_A`, `QUARTER_ULEMA` |  |

### REQUIREMENT_REQUIREMENTSET_IS_MET
**Works on:** City, Combat, Unit

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `RequirementSetId` |  |  |  | ✓ | `REQSET_CITY_CENTER_ON_TUNDRA`, `REQSET_MEDJAY_FRIENDLY_TERRITORY`, `REQSET_ONLY_CITIES`, `REQSET_ONLY_TOWNS`, `REQSET_PLAYER_HAS_QUARTER_TOFI_A_AND_UNIT_IS_SCOUT`, `REQSET_UNIT_CLASS_INFANTRY` … (+2 more) |  |

### REQUIREMENT_TARGET_IS_ADJACENT_TO_FRIENDLY_UNIT
**Works on:** Combat

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `DefenderDomain` |  |  |  |  | `DOMAIN_SEA` |  |
| `FriendlyAdjacentDomain` |  |  |  |  | `DOMAIN_SEA` |  |
| `IncludeAlliedUnits` |  |  |  |  | `1` |  |

### REQUIREMENT_UNIT_ARMY_REINFORCEMENT_STARTED
**Works on:** Player, Unit

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `SingleWarCount` |  | No |  |  | `3` | Reinforcement calls count during a single war. |

### REQUIREMENT_UNIT_CLASS_MATCHES
**Works on:** Combat, Unit

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `UnitClass` |  |  |  | ✓ | `UNIT_CLASS_AIRCRAFT`, `UNIT_CLASS_ARMY_COMMANDER`, `UNIT_CLASS_COMBAT`, `UNIT_CLASS_COMMAND`, `UNIT_CLASS_KAHUNA`, `UNIT_CLASS_NAVAL` … (+3 more) |  |

### REQUIREMENT_UNIT_CORE_CLASS_MATCHES
**Works on:** Unit

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `UnitCoreClass` |  |  |  | ✓ | `CORE_CLASS_CIVILIAN`, `CORE_CLASS_MILITARY`, `CORE_CLASS_SUPPORT` |  |

### REQUIREMENT_UNIT_DAMAGE_MINIMUM
**Works on:** Combat

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `MinimumAmount` |  |  |  | ✓ | `1` |  |

### REQUIREMENT_UNIT_DOMAIN_MATCHES
**Works on:** Unit

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `UnitDomain` |  |  |  | ✓ | `DOMAIN_AIR`, `DOMAIN_LAND`, `DOMAIN_SEA` |  |

### REQUIREMENT_UNIT_FOCUSED_ATTACK
**Works on:** Unit

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `3`, `5` |  |
| `CommandType` |  |  |  | ✓ | `UNITCOMMAND_FOCUSED_ATTACK_LAND_MELEE`, `UNITCOMMAND_FOCUSED_ATTACK_LAND_RANGED` |  |

### REQUIREMENT_UNIT_FORMATION_CLASS_MATCHES
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `UnitFormationClass` |  |  |  | ✓ | `FORMATION_CLASS_CIVILIAN`, `FORMATION_CLASS_COMMAND` |  |

### REQUIREMENT_UNIT_HAS_ABILITY
**Works on:** Unit

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `UnitAbilityType` |  |  |  | ✓ | `ABILITY_GENGHIS_KHAN_COMMAND_RADIUS_COMBAT` |  |

### REQUIREMENT_UNIT_HAS_PACKED_UNITS
**Works on:** Unit

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  | No | `1` | ✓ | `1` | The minimum number of packed units to check for |
| `CountCombatUnits` |  | No | `True` | ✓ | `1` | Whether or not to count combat units |
| `CountNonCombatUnits` |  | No | `True` | ✓ | `1` | Whether or not to count noncombat units |

### REQUIREMENT_UNIT_HAS_PACKED_UNITS_AFTER_TURN
**Works on:** Unit

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `MinGameTurn` |  |  |  | ✓ | `3` |  |
| `UnitAmount` |  |  |  | ✓ | `4` |  |

### REQUIREMENT_UNIT_HAS_PACKED_UNITS_BY_TAGS_OR_CORE_CLASSES
**Works on:** Unit

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Tags` |  | No |  | ✓ | `UNIT_CLASS_NON_COMBAT,UNIT_CLASS_SIEGE,UNIT_CLASS_CAVALRY,UNIT_CLASS_RANGED,UNIT_CLASS_INFANTRY` | Comma separated unit tags that a unit has to pack |

### REQUIREMENT_UNIT_HAS_XP
**Works on:** Unit

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  |  |  | ✓ | `100` |  |

### REQUIREMENT_UNIT_HEALTH_THRESHOLD
**Works on:** Combat

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `Amount` |  | No |  | ✓ | `50` | The threshold amount to check |
| `BelowAmount` |  | No |  | ✓ | `1` | Check for below the threshold |

### REQUIREMENT_UNIT_IN_OWNER_TERRITORY
**Works on:** Combat, Unit

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `friendlyOnly` |  | No | `True` |  | `0`, `1` | Whether to only check the owner's units or all units. |

### REQUIREMENT_UNIT_IS_STATIONED_ON_DISTRICT
**Works on:** City, Combat, Unit

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `DistrictType` |  | No |  |  | `DISTRICT_CITY_CENTER`, `DISTRICT_CITY_CENTER, DISTRICT_URBAN`, `DISTRICT_RURAL`, `DISTRICT_URBAN, DISTRICT_CITY_CENTER` | The required district type. All types are included if this is empty |
| `Owned` |  | No |  |  | `0` | Is it required that the player owns the district? |

### REQUIREMENT_UNIT_NEAR_CITY_WITH_PROJECT
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `FriendlyCity` |  |  |  | ✓ | `1` |  |
| `ProjectType` |  |  |  | ✓ | `PROJECT_TOWN_FORT` |  |

### REQUIREMENT_UNIT_ON_DISTRICT
| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `DistrictType` |  | No |  | ✓ | `DISTRICT_CITY_CENTER, DISTRICT_URBAN` | A list of the district types to check for. Requirement will be met if unit is occupying any of those types |
| `Friendly` | Boolean | No | `True` | ✓ | `1` | Wether or not to only check for districts in friendly territory |

### REQUIREMENT_UNIT_ON_FEATURE
**Works on:** Unit

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `FeatureType` |  |  |  | ✓ | `FEATURE_BERMUDA_TRIANGLE` |  |

### REQUIREMENT_UNIT_TAG_MATCHES
**Works on:** Combat, Narrative, Unit, Units<br>**Use only one of:** `Tag` / `UnitType`

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `MatchAllTags` |  | No | `False` |  | `1` | Set true if the unit must match all supplied tags. Default behavior is that only one provided tag needs to match. |
| `Tag` | text | No |  |  | `UNIT_CLASS_AIRCRAFT`, `UNIT_CLASS_AIR_FIGHTER`, `UNIT_CLASS_AIR_LAND_ATTACK_SPECIALIST`, `UNIT_CLASS_ANTIQUARIAN`, `UNIT_CLASS_ARMY_COMMANDER`, `UNIT_CLASS_BUCCANEER` … (+77 more) | A comma separated list of tags to match with the unit.<br>Never used together with `UnitType` |
| `UnitType` |  |  |  |  | `UNIT_COURSER`, `UNIT_GALLEY` | Never used together with `Tag` |

### REQUIREMENT_UNIT_TYPE_MATCHES
**Works on:** Unit

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `UnitType` |  |  |  | ✓ | `UNIT_ARCHER`, `UNIT_ARMY_COMMANDER`, `UNIT_AT_GUN`, `UNIT_BALIK`, `UNIT_BALLISTA`, `UNIT_CATAPULT` … (+18 more) |  |

### REQUIREMENT_WONDER_IS_ACTIVE
**Works on:** City, Combat, District, Player, Plot, Unit

| Argument | Type | Required | Default | In every use | Example values | Notes |
|---|---|---|---|---|---|---|
| `ConstructibleType` |  |  |  | ✓ | `WONDER_ANGKOR_WAT`, `WONDER_BATTERSEA_POWER_STATION`, `WONDER_BOROBUDUR`, `WONDER_BRANDENBURG_GATE`, `WONDER_BRIHADEESWARAR_TEMPLE`, `WONDER_CHENGDE_MOUNTAIN_RESORT` … (+52 more) |  |
