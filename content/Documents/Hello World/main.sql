-- Hello World: rename the Monument
UPDATE Constructibles SET Name = 'Congratulations' WHERE ConstructibleType = 'BUILDING_MONUMENT';

-- Used in the Game Table Data chapter
INSERT INTO Constructible_YieldChanges(ConstructibleType, YieldType, YieldChange) VALUES
('BUILDING_MONUMENT', 'YIELD_SCIENCE', 5),
('BUILDING_MONUMENT', 'YIELD_GOLD', 20);

UPDATE Constructible_YieldChanges SET YieldChange = 10 WHERE ConstructibleType = 'BUILDING_MONUMENT' AND YieldType = 'YIELD_CULTURE';
