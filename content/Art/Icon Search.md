There are lots of icons in the base game, and they might be useful for your UI modding needs, as you are then not burdened by art. 
To find the names of all icons, you can use the Icon Browser, which is accessible from the Debug panel, and go to %% TODO check how to get there %%.
This then opens a very long list of all the icons registered in the game. 
%% TODO picture of icon browser and how to get there %%
# Alternatives
There are some downsides to this list however. It shows aliases,
so like every darn technology modifier that uses the same icon takes up a lot of room. Its also not searchable. For that purpose
I have made a little drop in replacement that adds a search bar and removes these duplicates for easier use. %% TODO link %%

Another alternative for this is a mod I made, that adds a little UI for extracting these icons. It also has a more advanced
search that can be inclusive/exclusive and also search for multiple items, and display them at different sizes. It also places them on a background designed for easy 
extraction via tools like Photoshop.

## Extracting textures via Screenshot
You can extract icon textures via 3 screenshots of the icons you want with different backgrounds. A white background, a black background, and a black background with boosted alpha.
you can have these 3 screenshots overlaid in a tool like GIMP and use layer subtraction and masking to extract the icon with minimal bleed-in.

%% TODO icon extraction tutorial %%