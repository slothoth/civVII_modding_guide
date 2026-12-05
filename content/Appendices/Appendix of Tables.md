There are 499 SQL tables in the gameplay database. As a result, it would be very impractical to detail all of them, especially as a lot of them are rather obvious. However, it can be very useful to search the columns of various tables to try find what controls a given feature. Like what makes the Bath have to go on a river? you might think `Constructibles.RiverPlacement`, with `RIVER` for the Bath, the Gristmill and the bridges, and `ANCHORED` for harbour buildings like the Shipyard. But NOPE, that is to do with how it visually appears. You might think its TypeTags and the WATER tag? nope! thats for Modifiers acting on buildings. Its actually just Constructible_ValidTerrains and TERRAIN_NAVIGABLE_RIVER.

The quickest way to do that search is with a [[Database Viewer]], where you can look through table and column names, or run a query against the database's own list of tables:
```sql
SELECT m.name AS TableName, p.name AS ColumnName
FROM sqlite_master m
JOIN pragma_table_info(m.name) p
WHERE m.type = 'table' AND p.name LIKE '%River%';
```

%% TODO: regenerate this chart from the Civ VII database. The current one is from Civ VI (it still has Districts_XP2 and no ProgressionTree tables), so it's hidden until then.
Here is a full chart of all of the tables. As you can see, its wayyy too big to even really understand just from this document, but it can be useful in other formats. In the Documents file, you can download the file DebugGameplay_hierarchical.svg and open it in a web browser, probably just with a double click. You can then ctrl-F to search for certain text, like Constructible. ![[DebugGameplay_hierarchical.svg]]

This was generated using the Database viewer of DBeaver, exporting to GraphML format, then loading that into the online tool [yEd](https://www.yworks.com/yed-live/), then exporting as SVG, with a few tweaks to colour of the text using Inkscape.
%%
