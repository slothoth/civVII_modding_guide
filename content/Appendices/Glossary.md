Glossary of terms and columns in database tables. Usage counts are from the base game database as of patch 1.4.0.

# Tables
## Modifiers
- *Permanent* means just that, that the modifier, once turned on, is always on, even if the requirement later on is not satisfied. If its not mentioned, its by default off, as 0.
- *RunOnce* is used for effects that you only want to apply once. Granting Science to cities with Granaries is an effect we want to be persistent, across all future turns. But something like the age transition card that grants you a Settler, **CARD_GRANT_SETTLER**, we would only want to happen once, so it has *RunOnce* set to 1.
- *SubjectStackLimit*: limits how many instances of this exact modifier can affect the same subject. Not often used, for example on the Commander promotion **MOD_PROMOTION_ARMY_HARASSMENT**, where several Commanders all applying it to the same unit would be too strong.
- *OwnerStackLimit*: the same idea, but limiting how many instances one owner can have. Oddly used on city state bonuses, couldnt say why.
- *NewOnly*: This makes it so when the modifier is applied, it only effects subjects that are new, i.e. those that did not exist when the modifier was first applied. So like, new charges on built missionaries on modifiers like **RELIGIOUS_ZEAL_MOD_MISSIONARY_CHARGES** and not increasing the pop on your existing towns on age transition as mughal with **TRAIT_MOD_ZAMINDAR_POPULATION_BONUS**.

In GameEffects XML these are attributes on the Modifier tag: `permanent`, `run-once`, `subject-stack-limit`, `owner-stack-limit` and `new-only`.

## ModifierArguments
- *ModifierId*: The modifier this argument is for
- *Name*: The name of the parameter this argument is targetting
- *Value*: The value the parameter is being set to. Depending on EffectType, can take comma separated list of arguments like `YIELD_SCIENCE, YIELD_GOLD`
- *Type*: empty by default, which means just use the Value as written. The other values Civ VII uses scale the Value:
	- **ScaleByGameAge**: scales by age, where antiquity=1, exploration 2, modern 3 etc. *Extra* is the percentage multiplied by that amount, so at 100 it would be tripled in modern.
	- **ScaleByGameSpeed**: scales by game speed, most often yield reward adjustments from like Online speed to Marathon.
	- **LinearScaleFromDefaultHandicap** (7 uses) and **NextLowestHandicapValue** (7 uses): scale by difficulty. These are used for the AI difficulty bonuses, like **HANDICAP_CULTURE_SCALING**, where *Extra* is the step per difficulty level and *SecondExtra* names the handicap value.
- *Extra* and *SecondExtra* are only used when Type is set, and give the scaling amount, or the variables dependant on the effect.

In GameEffects XML: `<Argument name="Amount" type="ScaleByGameAge" extra="100">1</Argument>`.

## Requirements
- *Inverse*: This inverts the requirement satisfaction. Rather than turn on if the requirement is satisfied, instead it turns on only when the requirement is not satisfied. In GameEffects XML it's the `inverse="true"` attribute on the Requirement tag, **not** an Argument, see [[XML->SQL]].
- *Persistent*: Only used 5 times, 4 of those on **REQUIREMENT_ALWAYS_MET** and once on **REQUIREMENT_PLAYER_HAS_CONSTRUCTIBLE**. Unclear what it does, but is needed so they show correctly in Victories, which they are all involved in?
- *ProgressWeight*: Literally always 1, and defaults to 1.
- *Triggered*, *Reverse*, *Impact*, *Likeliness*, *AiWeighting*, *BehaviorTree*: Unused in the base game, always left at their defaults.

## RequirementArguments
- *RequirementId*: The requirement this argument is for
- *Name*: The name of the parameter this argument is targetting
- *Value*: The value the parameter is being set to. Some requirements take a comma separated list here, like `BIOME_DESERT, BIOME_PLAINS` for **REQUIREMENT_PLOT_BIOME_TYPE_MATCHES**.
- *Type*, *Extra* and *SecondExtra*: Never used in the base game, but presumably behave the same as ModifierArguments.
