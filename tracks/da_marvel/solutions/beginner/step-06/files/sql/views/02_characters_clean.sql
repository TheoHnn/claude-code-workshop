-- One row per Marvel character.
-- Cleaning rules (see docs/IMPROVEMENT.md):
--   * exact duplicate rows removed (DISTINCT after normalisation)
--   * ALIVE spelled 7 ways → status 'Alive' / 'Deceased' (NULL when unknown)
--   * Year stored as a float with NULLs → INTEGER, NULLs kept (unknown first appearance)
CREATE OR REPLACE VIEW characters_clean AS
SELECT DISTINCT
    page_id,
    name,
    ALIGN AS alignment,
    SEX AS sex,
    CASE
        WHEN LOWER(ALIVE) IN ('living characters', 'alive', 'living') THEN 'Alive'
        WHEN LOWER(ALIVE) IN ('deceased characters', 'dead', 'deceased') THEN 'Deceased'
    END AS status,
    CAST(APPEARANCES AS INTEGER) AS appearances,
    CAST(Year AS INTEGER) AS first_appearance_year
FROM characters
