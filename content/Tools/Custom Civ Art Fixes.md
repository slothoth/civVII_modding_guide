Custom Civ Art Fixes is a mod that does 3 main things:
- Catches blp: prefixes being applied to Icon lookups so a modder can use the ImportFiles approach for their icons and they show up
- Handles the background panel that fades in on Civ Select
- Allows an enterprising modder to define rules to place 3d models on the map

This last one is what we will focus on here. In short, the reason for this is that currently there is no way to place
3d assets on the map for new improvements. This implements a way to do so. It technically can also be used for 
Wonders and Buildings, but this is impractical for different reasons:
- For Wonders, the game will always display the fallback Pyramids on the tile, so any 3d model you would want for that would need to cover it
- For Buildings, Districts have one of 6 random rotations, and there is no way to measure which way it has ended up in the UI. In addition, there is assigned space for those districts, defined by the urban clutter buildings. Since its not possible to know the rotation, the buildings will clip with the clutter.
- Morover for Buildings, the urban clutter spaces are predefined, unlike real ones, which can be different shapes and sizes.

Some mods that use this are Icthiolavarunt's Dutch and Porkbean's Yamatai, if you wanted to see how they did it.
# Implementing an improvement art
The mod adds a few new tables that you can add to:
- **ImprovementRemaps**: Maps an ImprovementType and a State (Complete/Pillaged/ In Construction) to a remap object.
- **AssetAssignments**: defines remap objects by all the 3d models they contain (AssetSpecification). So one remap object could contain many 3d models.
- **AssetSpecifications**: defines the 3d models used by AssetAssignments. Including the name of the model to use, and various parameters like scale, location, alpha etc.
You can find the names of all the 3d models usable in the mod on in it, under `remap/world-ui-asset-names.js`.
For example, this defines a layout that has the Hawaiin Lo I Kalo, and a windmill too:
```sql
INSERT INTO AssetSpecifications
    (AssetSpecification, AssetName, OffsetX, OffsetY, OffsetZ, Angle, Alpha, TintRed, TintGreen, TintBlue)
VALUES
    ('REMAP_FARM_LO_I_KALO_COMPLETED_MAIN', 'IMPROVEMENT_LO_I_KALO', 0, 0, 0, 180, 1.0, 0, 255, 0),
    ('REMAP_FARM_LO_I_KALO_COMPLETED_WINDMILL', 'PROP_IMP_Obshchina_WindMill_A', 0.25, 0, 0.25, 0, 1.0, NULL, NULL, NULL),
    ('REMAP_FARM_LO_I_KALO_CONSTRUCTION_MAIN', 'Lo_I_Kalo_Layout_A_Construction', 0, 0, 0, 180, 1.0, 0, 255, 0),
    ('REMAP_FARM_LO_I_KALO_CONSTRUCTION_WINDMILL', 'IMP_Obshchina_WindMill_A_Construction', 0.25, 0, 0.25, 0, 1.0, NULL, NULL, NULL),
    ('REMAP_FARM_LO_I_KALO_PILLAGED_MAIN', 'IMP_Lo_I_Kalo_A_PIL', 0, 0, 0, 180, 1.0, 0, 255, 0);

INSERT INTO AssetAssignments (ImprovementRemap, AssetSpecification)
VALUES
    ('REMAP_FARM_LO_I_KALO_COMPLETED', 'REMAP_FARM_LO_I_KALO_COMPLETED_MAIN'),
    ('REMAP_FARM_LO_I_KALO_COMPLETED', 'REMAP_FARM_LO_I_KALO_COMPLETED_WINDMILL'),
    ('REMAP_FARM_LO_I_KALO_CONSTRUCTED', 'REMAP_FARM_LO_I_KALO_CONSTRUCTION_MAIN'),
    ('REMAP_FARM_LO_I_KALO_CONSTRUCTED', 'REMAP_FARM_LO_I_KALO_CONSTRUCTION_WINDMILL'),
    ('REMAP_FARM_LO_I_KALO_PILLAGED', 'REMAP_FARM_LO_I_KALO_PILLAGED_MAIN');

INSERT INTO ImprovementRemaps (ImprovementType, State, ImprovementRemap)
VALUES
    ('IMPROVEMENT_MODEL_TEST', 'COMPLETED', 'REMAP_FARM_LO_I_KALO_COMPLETED'),
    ('IMPROVEMENT_MODEL_TEST', 'CONSTRUCTION', 'REMAP_FARM_LO_I_KALO_CONSTRUCTED'),
    ('IMPROVEMENT_MODEL_TEST', 'PILLAGED', 'REMAP_FARM_LO_I_KALO_PILLAGED');
```

# Fast Improvement testing
You can also do do some quick testing by just refreshing the UI and using the debug mode. If you go into the Custom Civ Art Fixes mod
(it should be in your steam install, under `/Steam/steamapps/workshop/content/1295660/3735898897/remap/debug.js`) you can comment out the `DEBUG_MODE = false;`
You can then change the models displaying at will using the DEBUG_DATA object, which works in the same way as the tables do.
%% Nyguitas Argentina %%