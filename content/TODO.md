---
title: TODO
draft: true
---
Porting the guide from Civ VI to Civ VII. Civ VII facts were checked against `gameplay-copy.sqlite` (1.4.0).

## Decisions
- **DLL Modding**: cut entirely.
- **ModBuddy**: remove the "Modbuddy and its flaws" section from Hello World.
- **Art**: rebuild around the Civ VII art tool. Keep Civ VI references in art as "this is how it worked in VI" comparisons, since VI's preset pipeline makes the concepts clearer.
- **Everything else**: update to Civ VII table names, types and paths.
- **Structure** (index, links, orphans, drafts): later, see the bottom section.

## 1. Beginner path (broken in Civ VII as written)

### [[Hello World. The Simplest Mod]]
- [ ] Replace the mod manager and Monument screenshots with Civ VII ones (the `%% TODO %%` markers were removed, but the 4 images are still the Civ VI ones).

### [[Game Table Data]]
- [x] Replace every `Building_YieldChanges` / `BuildingType` with `Constructible_YieldChanges` / `ConstructibleType`.
- [x] Fix example yields: the Monument is 3 Culture + 2 Diplomacy in Civ VII; the Academy example is Civ VI. Mention the Civ VII yields (Diplomacy, Happiness).
- [x] Finish the cut-off sentence "If i made a file that inserted into Building".
- [x] Finish the Foreign Keys section.
- [x] Fix `[[ XML->SQL]]` (leading space).
- [ ] Regenerate the `BuildingYieldChanges_CSV.png` screenshot from Civ VII data.

### [[Database Debugging]]
> [!note] Needs an in-game session (shelved until then)
> Deploy Hello World plus two broken variants to the Mods folder: a duplicate-row INSERT (`BUILDING_MONUMENT` + `YIELD_CULTURE`) and a trailing-comma syntax error. Launch, start an Antiquity game with one enabled at a time, and copy the exact Database.log / Modding.log output into the chapter. Also confirm the plain-text "Congratulations" rename displays (Name normally holds a `LOC_` key), and take the Civ VII screenshots for Hello World / Game Table Data. Remove the test mods afterwards.

- [x] Fix the log paths (Windows currently points at Mods; Mac mixes VII/VI).
- [ ] Redo the log examples with the Civ VII modinfo and `Constructible_YieldChanges`.
- [x] Replace "Common Gotchas" (RulersOfTheSahara, JuliusCaesar, carousel) with Civ VII's known log noise.
- [ ] Add: Modding.log "Target Mods" list, and `Mods.sqlite` for checking whether a mod was discovered/parsed.
- [ ] Rework the modinfo error examples for the Civ VII format (missing `<Files>` error no longer applies).
- [ ] Update screenshots and the flowchart if they show Civ VI.

## 2. Database

### [[Modifiers]]
- [x] Replace Trajan / `TRAJANS_COLUMN_TRAIT` with a Civ VII leader (e.g. Augustus, `TRAIT_LEADER_AUGUSTUS_ABILITY`).
- [x] `EFFECT_ADJUST_CITY_YIELD_CHANGE` → `EFFECT_CITY_ADJUST_YIELD`; replace the Urban Planning reference example.
- [x] Plains is a biome in Civ VII (`TERRAIN_FLAT` + `BIOME_PLAINS`), fix the requirement example.
- [x] `REQUIREMENT_PLAYER_HAS_TECHNOLOGY` → `REQUIREMENT_PLAYER_UNLOCKED_TECHNOLOGY` or `REQUIREMENT_PLAYER_HAS_COMPLETED_PROGRESSION_TREE_NODE`; fix the `TECH_FLIGHT` value in the "Bronze Working" example.
- [x] Replace Knight and Sewer examples (not in Civ VII).
- [x] Remove the Gathering Storm / Rise and Fall DLC note.
- [x] Show the GameEffects XML version for the simple and requirement examples.
- [ ] GameEffects XML for the later examples (attachment nesting, nested requirements, collection count). Good job for the civ7-database MCP once it works.
- [x] Replace the Civ VI examples in ModifierStrings (diplo `Sample`, Drill promotion).

### [[Modifier Attachment Points]]
- [x] `PolicyModifiers` → `TraditionModifiers`.
- [x] Add `ConstructibleModifiers`, `UnitAbilityModifiers` and other Civ VII attachment tables.

### [[AI Modding]]
- [ ] Remove Civ VI agendas (`HistoricalAgendas`, `ExclusiveAgendas`, Darwinist, Gandhi).
- [ ] Remove or label the plot-property diplomacy example (relies on Lua bridging, not possible in VII).
- [ ] Rewrite around `AiLists`, `BehaviorTrees` / `BehaviorTreeNodes`, `TriggeredBehaviorTrees`, `Diplomacy*` tables.

### [[XML->SQL]]
- [x] Replace the Papal Primacy example with a Civ VII one.
- [x] Fix the missing `)` in the Trenchworks `Requirements` insert.
- [x] Root tag: says XML is always inside `<GameInfo>`; Civ VII data files use `<Database>`.
- [ ] **Check yourself:** the new second paragraph on the Lakshmibai memento. Database shows `MEMENTO_LAKSHMIBAI_DHAL_MODIFIER_2_SUBJECT_REQUIREMENTS_1` has `Inverse = 0` plus a stray RequirementArgument `Inverse = true`, so the guide now claims the bonus applies when *attacking*. Not tested in game; confirm (or correct) before publishing.

### [[Unit Abilities]]
- [x] Close the SQL spoiler block.
- [x] `AMINA_MOD_CHECK_FOR_BIOME` vs `AMINA_LEAD_MOD_CHECK_FOR_BIOME` was not a typo: rewrote the section to show the full two-ability chain.
- [x] Close `<UnitAbilityModifiers>` in the Amina example.
- [x] Typo: "Hulche".

### [[Glossary]]
- [x] Replace Civ VI examples (Oxford University, Varu, Bermuda Triangle).
- [x] Re-check the "unused" column claims against the Civ VII database.

### [[Appendix of Tables]]
- [x] Replace the Oppidum / `Districts_XP2` example.
- [x] "Over 400 tables" → 499.
- [ ] Regenerate `DebugGameplay_hierarchical.svg` from the Civ VII database (confirmed Civ VI; hidden in a `%%` comment until replaced).

### [[ModifierArgument Index]]
- [x] Turned into a hub page linking the generated [[Effect Index]] and [[Requirement Index]] (from `db_spec`, via `scripts/generate_effect_index.py`; re-run after patches).
- [x] Remove the Zombies game mode note and the old mining SQL.
- [ ] Decide whether to delete `Documents/GameEffectsArgumentsModifiers.csv` / `GameEffectsArgumentsRequirements.csv` (superseded by the index pages, nothing links to them any more).
- [ ] Optional: add a description column to the indexes for effects Firaxis left undocumented.

### [[Names and Descriptions. Localization]]
- [ ] Write it (currently a placeholder).

## 3. Javascript

### [[User Interface Mod]]
- [x] Replace all Civ VI Lua/XML content (`AddUserInterfaces`, `ContextPtr`, `ReplaceUIScript`, `include`, InstanceManager).
- [x] Write the Civ VII patterns: file replacement via UIScripts, prototype patch, MutationObserver, `ImportFiles` vs UIScripts.
- [x] Dock button example (via `Controls.decorate`).
- [x] New note [[Advanced UI Patterns]]: monkey patching and MutationObservers in depth.
- [ ] Example of defining a brand new panel with `Controls.define` and opening it (placeholder in the note).

### [[An Introduction to Javascript]]
- [x] Fix the import example (names `leader-model-manager.js`, shows `diplomacy-manager.js` path).
- [x] Remove the Sublime / Lua library screenshot.
- [ ] Code completion section using `globals.d.ts` / `discovered_types.ts`, with a screenshot (placeholder `%% TODO %%` in the note). Do this after regenerating the globals.
- [x] Expand contexts: UIScripts vs AgeTransitionScripts, and the `Configuration` bridge between them.
- [x] Add a working JS example under Implementation.

### Modifier Bridging
- [x] Cut (Civ VI Lua technique, not possible in Civ VII). Removed from the index; AI Modding's mention is now plain text.

### [[DevTools Setup]]
- [x] Finish it: `UIDebugger 1` in AppOptions.txt, then connect from Chrome.

## 4. Tools
- [x] [[AppOptions.txt]]: Civ VII paths (Win/Mac/Linux); the five Firaxis-recommended settings (`CopyDatabasesToDisk`, `EnableTuner`, `EnableDebugPanels`, `UIDebugger`, `UIFileWatcher`) plus `ShowIntroSequences`, `ShowDebugTooltips`, log levels.
- [x] [[Database Viewer]]: Debug folder paths, `CopyDatabasesToDisk` requirement, what each copy holds, per-age caveat.
- [x] [[Firetuner]]: Civ VII Modding SDK, JS console/contexts, Civ VII panels (Player, Map, Units, Modifiers/Requirements, Autoplay).
- [x] [[Firetuner]]: Windows only; Mac section points to FiretunerTerminal.
- [x] [[Documentation]]: points to the official Civ VII SDK docs.
- [x] [[Documentation]]: TypeScript UI source comes with the dev tools.
- [x] [[Tool Links]]: Civ VI links removed; official SDK, in-guide indexes, editors/viewers.
- [ ] [[Tool Links]]: add community Civ VII tools once chosen.
- [x] [[Mods to speed up Modding]]: replaced Civ VI Workshop mods with built-in equivalents (intro skip, FireTuner/debug panels).
- [ ] [[Mods to speed up Modding]]: add community Civ VII mods if any are worth recommending.
- [x] [[Code Editors]]: Lua/WildW → Javascript; Find in Files over Civ VII install; finished "Fast logging checks".
- [ ] Delete now-unused Civ VI images in `img/`: `lua_*.png`, `print_lua_*.png`, `wildW*.png`/`wildw_marketplace.png`, `sublime_*.png`, `DebugGameplay_hierarchical.png` (nothing links them any more).
- [x] Follow-ups from the official docs: `UIFileWatcher 1` is needed for UI hot reload (fixed in JS notes); DevTools is Chrome-only; Linux paths added to Hello World.

## 5. Preamble and overview
- [ ] [[Preamble]]: "Civ VI can be modded" → VII; fix the "TODO CHANGE LINK"; soften "database modding is almost entirely identical".
- [ ] [[Civ VII relevant differences]]: expand (ages, ActionGroups/criteria, Constructibles, progression trees, GameEffects XML).
- [ ] [[Workflows]]: replace the Civ VI Quick Start mod reference.

## 6. Cuts
- [x] Delete `DLL Modding/` notes (done). Index section still links them, see structure.
- [ ] Delete the DLL-only images: `build_solution.png`, `debug_dll_*.png`, `db_dll_exception_thrown_debugger.png`, `unhandled_exception.png`.

## Leftover Civ VI files
- [ ] `content/Database/` holds 428 Civ VI table CSVs (~5 MB: Districts, Policies, Governors, `_XP2` tables…). They're the old "database as spreadsheets" download, get published as raw files, and nothing links them. Delete, or replace with a Civ VII export.

## 7. Art (around the Civ VII art tool)
- [x] [[Art in Civ VII]] overview: binary packages, `UpdateArt`, the DLC-folder gotcha, ArtDef.log, Civ VI comparisons (Artdefs, unit members, ModBuddy/Asset Editor, CivNexus6).
- [x] [[Civ Art Studio]]: what it is, first project, sections, build & deploy (two output folders), donors, troubleshooting. Source: `reference/appdata/civ7_art_studio`.
- [x] [[Civ Art Studio]]: download link (CivFanatics thread), Mac marked as possibly unsupported. No GitHub/PyPI to mention.
- [ ] [[Civ Art Studio]]: worked example with screenshots (Slothoth to do later; `%% TODO %%` in note).
- [ ] Confirm Mac support for Civ Art Studio and update the note.
- [ ] Art reference export: dump the full JSON of every art type's objects (Artdef-style), i.e. the connections and references between assets without textures/models/audio. Publish as a reference like the Effect Index.
- [x] [[Visual Remaps]]: written. Unit remaps only affect the human player's units; building remaps only work for the Palace; toggled in Options → Game → Extras from the main menu.
- [x] [[Visual Remaps]]: confirmed a UNIT remap `To` can point at another regular unit.
- [ ] **Using your own art** (`UpdateArt`): worked examples from the mansa-musa and sloth-leader-model-remapper mods.
- [ ] **2D assets and icons**: `ImportFiles` for .png/.dds, `UpdateIcons`; covers the old "dds vs png" and "bulk import" outline items.
- [ ] Replace the Civ VI Art outline in `index.md` with links to these pages.
- [ ] [[Art and Artdefs]] broken link in `index.md`: point it at [[Art in Civ VII]] (structure pass).

## FireTuner on Mac
- [x] Done: [[Firetuner]] links FiretunerTerminal.

## Tooling
- [ ] Regenerate `globals.d.ts` / type declarations (needed before the code completion section).
- [ ] Get the `civ7-database` MCP server connecting again (code in `.devcontainer/mcp/`). Use it to convert SQL back into GameEffects XML so chapters can show both forms side by side.
- [x] Mined effect/requirement data in `reference/appdata/db_spec/` now feeds the [[Effect Index]] and [[Requirement Index]] via `scripts/generate_effect_index.py`.

## In-page TODOs (scanned 2026-11-30)
Collated from comments and placeholders across all notes. **Visible** = shows on the published site (not inside `%% %%`).

### Visible on the site, fix before publishing
- [x] [[Modifier Attachment Points]] line 35: `% TODO more info on each object types context and what it can reach%` uses single `%`, so it renders. Use `%%` or write the section.
- [ ] [[Names and Descriptions]]: whole note is a placeholder ("yadda yadda … TODO").
- [ ] [[Narratives]]: note is just "TODO:".

### Hidden comments (`%% %%`)
- [ ] [[An Introduction to Javascript]]: add index of all found events from the event sniffer.
- [ ] [[An Introduction to Javascript]] / [[Code Editors]]: code completion with `globals.d.ts` (after regenerating the globals).
- [ ] [[ModifierArgument Index]]: include unused Effects/Requirements in a separate index?
- [ ] [[Database Viewer]]: testing SQL against the DB with easy rollback (transactions).
- [ ] [[Firetuner]]: insert your extended `.ltp` panel (search bar, noise filtering).
- [ ] [[Mods to speed up Modding]]: add the (edited) Fancy Cheat Panel mod.
- [ ] [[Tool Links]]: add community tools.
- [ ] [[Icon Search]]: how to reach the Icon Browser from the Debug panel; picture of it; link to your search-bar replacement; icon extraction tutorial.
- [ ] [[Civ Art Studio]]: add screenshots.
- [ ] [[Appendix of Tables]]: regenerate the schema chart from Civ VII (Civ VI one hidden).
- [ ] [[Modinfo Tags]]: placeholder.
- [ ] [[Civilization Specification/Intro|Civilization Specification]]: placeholder.
- [ ] [[Custom Civ Art Fixes]]: stray hidden note "Nyguitas Argentina" (line 50). Intentional?

### Broken links found during the scan
- [ ] `[[Names and Descriptions. Localization]]` in `index.md` and [[Hello World. The Simplest Mod|Hello World]]: the note is now called [[Names and Descriptions]].
- [ ] `index.md` still links deleted/missing notes: Modding Types, ModBuddy, What is DLL Modding?, Debugging Unhandled Exceptions, Context Bridging., Art and Artdefs.

## Later: structure
- [ ] `index.md`: "# Lua" heading → Javascript.
- [ ] Broken links: `[[Context Bridging.]]`, `[[Art and Artdefs]]`.
- [ ] Orphans: Workflows, Mods to speed up Modding, Tool Links, Civilization Specification/Intro.
- [ ] Add index entries for Advanced UI Patterns, Effect Index, Requirement Index, Civ VII relevant differences, XML->SQL, DevTools Setup, Modifier Attachment Points, ModifierArgument Index.
- [ ] Decide on stubs (ModBuddy, Modding Types, Modinfo Tags, Civilization Specification): `draft: true` or "Coming soon".
- [ ] Move Civ VII relevant differences to right after the Preamble.
