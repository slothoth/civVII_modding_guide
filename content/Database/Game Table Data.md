Civ has a lot of data. How much a building costs, how many movement points a unit has, which age it belongs to. This data is defined in an SQL database that is built when you load into the game. If you don't know what an SQL database is, you can imagine it as a series of Excel spreadsheets, which are referred to as tables. Mods use the UpdateDatabase action to execute files with commands to add or edit existing entries in those spreadsheets. That database is then uneditable, though a copy of it is spat out for people to debug their mods, which you can open with a [[Database Viewer]].

Civ VII builds a fresh database for each age, so the copy you get is for whichever age you last loaded into. Here is an excerpt of a table, Constructible_YieldChanges, visualised:

![[BuildingYieldChanges_CSV.png]]

This specifies the base yields that Constructibles have. Constructible is Civ VII's word for Buildings, Improvements and Wonders, with extra details in tables like Buildings. The City Hall has two rows here, `BUILDING_CITY_HALL, YIELD_FOOD, 9` and `BUILDING_CITY_HALL, YIELD_PRODUCTION, 9`. If you changed that last value on the Food row to 20, all City Halls would then give 20 Food.

There are two formats you can write the commands to change the database, XML or SQL. XML is the standard used by Firaxis. That XML is then translated into SQL code by the game, which then applies those changes. SQL can do more complicated commands than XML. So I will provide both ways. See the [[XML->SQL]] chapter for more details on differences and how they translate.

In the example mod under the Hello World folder, the main.sql file has these lines:
```sql
INSERT INTO Constructible_YieldChanges(ConstructibleType, YieldType, YieldChange) VALUES
('BUILDING_MONUMENT', 'YIELD_SCIENCE', 5),
('BUILDING_MONUMENT', 'YIELD_GOLD', 20);
```

SQL statements end in a semi colon, so this is one command. It says, add two entries in Constructible_YieldChanges with these values, where each comma separated value in the bracketed section on the INSERT INTO line is the column used for the comma separated values on the two later lines.

While not used in this case, SQL tables will often have default values for certain columns. This means when you are adding rows, if you don't specify a value for those columns, they will be filled with the default. Here is the equivalent in XML:
```xml
<Database>
  <Constructible_YieldChanges>
    <Row ConstructibleType="BUILDING_MONUMENT" YieldType="YIELD_SCIENCE" YieldChange="5"/>
    <Row ConstructibleType="BUILDING_MONUMENT" YieldType="YIELD_GOLD" YieldChange="20"/>
  </Constructible_YieldChanges>
</Database>
```

The next line in the file is:
```sql
UPDATE Constructible_YieldChanges SET YieldChange = 10 WHERE ConstructibleType = 'BUILDING_MONUMENT' AND YieldType = 'YIELD_CULTURE';
```
This second statement is a little more complicated. It is a command to change rows of the database to set the value of a column, YieldChange, to 10, but only in rows where the ConstructibleType column value is equal to 'BUILDING_MONUMENT' and the YieldType column value is equal to 'YIELD_CULTURE'. There is sometimes behaviour you might not expect, like if you misspelled 'YIELD_CULTURE' as 'YLIED_CULTURE', it would not change anything, and not tell you either, because zero rows matching is a perfectly valid result as far as SQL is concerned.

And in XML:
```xml
<Database>
  <Constructible_YieldChanges>
    <Update>
      <Where ConstructibleType="BUILDING_MONUMENT" YieldType="YIELD_CULTURE"/>
      <Set YieldChange="10"/>
    </Update>
  </Constructible_YieldChanges>
</Database>
```

There are lots of tables, and the information of what we would think of as one object, like BUILDING_MONUMENT, is stored across many tables. Searching the database copy for every place 'BUILDING_MONUMENT' is mentioned is the fastest way to find them all, see [[Database Viewer]].

In your modding journey, you will certainly make syntax errors and mistakes that cause your mod not to work. Don't worry, this is a normal part of development, what matters is being able to quickly understand the cause of your problem, which is where [[Database Debugging]] comes in.

# SQL

## Restrictions
There are certain restrictions that can be set up on the columns of each table. For example, for a building's cost, it wouldn't make sense if it cost "Food", so the table is set up to reject any change that causes that to happen, it would only allow number values in that column. So a modder can see they made that mistake and correct the bug.

Similarly, you wouldn't want there to be two entries for the Monument, as if they had different costs, which one should be used? So a given column is called the "Primary Key", which means that only one row of the table can have that exact value in that column. A Primary Key can also be set as the combination of two column values. For example, a Constructible can have multiple yields, so if the Primary Key of Constructible_YieldChanges was just ConstructibleType, then you could not give a building both a Culture yield and a Diplomacy yield. Instead, the Primary Key for each row is the unique combination of ConstructibleType and YieldType. So a row with BUILDING_MONUMENT and YIELD_CULTURE and a row with BUILDING_MONUMENT and YIELD_DIPLOMACY can co-exist in the same table.

A common error people often have is when they redefine something that already exists. If I made a file that inserted a row into Constructible_YieldChanges for BUILDING_MONUMENT and YIELD_CULTURE, it would fail, because that combination already exists. If you want to change an existing row, use UPDATE. If you're not sure whether the row exists, `INSERT OR REPLACE` will overwrite it if it does, and add it if it doesn't. We will see what that failure looks like in the logs in [[Database Debugging]].

## Foreign Keys
Another concept that SQL databases have is Foreign Keys. There is a lot of interconnected data, so for example all the yields, Food, Production, Gold, Science, Culture, Happiness and Diplomacy, are specified in the Yields table. When a Constructible has a yield attached to it in Constructible_YieldChanges, the YieldType column is a Foreign Key pointing at the Yields table, and the ConstructibleType column is a Foreign Key pointing at the Constructibles table. That means every value you put in those columns must already exist in the table it points at.

So if you added a row with 'YIELD_FAITH', which doesn't exist in Civ VII, or a ConstructibleType you forgot to define, the database would reject it. Unlike the Primary Key check, which happens on each statement, Foreign Keys are checked once after all mods have loaded, which is the "Validating Foreign Key Constraints..." line you will see in Database.log. Failing that check is one of the more serious errors, so it's worth getting used to reading it in [[Database Debugging]].

This is also why order matters. If your mod adds a new building, the row in Constructibles (and the Types table, which every new type needs) has to exist before anything that points at it is checked.
