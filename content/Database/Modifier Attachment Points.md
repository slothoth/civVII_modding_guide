A Modifier does nothing until it is attached to something. The table you attach it in decides the **Owner** of the modifier, which matters for two reasons:
- `COLLECTION_OWNER` means "just the owner", so the Effect has to make sense for that kind of object.
- *OwnerRequirementSetId* checks the owner, so the Requirements have to make sense for it too.

These owner types were inferred from our existing data for Effects Firaxis uses with `COLLECTION_OWNER` in each table:

# Player level
The owner is the player. This is where most leader, civ and tradition bonuses live.
- **TraitModifiers**: attached to a Trait. Leaders and Civilizations get their Traits through *LeaderTraits* and *CivilizationTraits*.
- **TraditionModifiers**: Tradition, Policies.
- **MementoModifiers**
- **LegacyModifiers**: Dedications chosen after Age Transition.
- **GoldenAgeModifiers**: Celebration rewards. Celebrations are often referred to as Golden Ages.
- **PlayerModifiers**: Modifiers applied to every player. Used for things like difficulty scaling, victory scoring and Mount Everest's reveal.

# City level
- **ConstructibleModifiers**: Buildings, improvements, Wonders
- **ProjectModifiers**

# Unit level
- **UnitAbilityModifiers**
- **UnitPromotionModifiers**

# Game level
- **GameModifiers**: keyed by Age rather than by an object, and applied to the whole game. There's no meaningful owner, so these use wide collections like **COLLECTION_ALL_CITIES**, **COLLECTION_MAJOR_PLAYERS** or **COLLECTION_ALL_UNITS** which can be reached from any object.

# Others
There are more attachment tables for specialised systems, which you can explore with a [[Database Viewer]] by looking at tables whose names end in *Modifiers*:
- **GreatPersonIndividualActionModifiers**: what a Great Person does when activated. Oddly great people seem to allow many different attachment methods
- **CityStateBonusModifiers**: the bonuses for becoming suzerain of a City-State, this may be for the AI sake only, as actually all players get the CS bonuses on game start, with the requirement they are suzerained to that bonus.
- **DiplomaticActionResponseModifiers** and **EnterStageModifiers**: diplomatic actions and their stages. Stages let you have different modifiers activate at different point during the actions progression. So for example, in Incite raid, it spawns the army at one stage, and then progresses, so you cant just spawn one per turn.
- **ProjectCompletionModifiers**
- **MetaprogressionModifiers**: leader challenge rewards, filtered by *RequiredCivilizationType* and *RequiredLeaderType*.

%% TODO more info on each object types context and what it can reach %% 