SELECT
    CAST(character_id AS INTEGER)       AS character_id,
    TRIM(name)                          AS character_name,
    CAST(crew_id AS INTEGER)            AS crew_id,
    TRIM(role)                          AS role,
    CAST(bounty AS BIGINT)              AS bounty,
    NULLIF(TRIM(devil_fruit), '')       AS devil_fruit,
    NULLIF(TRIM(devil_fruit_type), '')  AS devil_fruit_type,
    NULLIF(TRIM(haki), '')              AS haki,
    TRIM(origin_island)                 AS origin_island,
    CAST(age AS INTEGER)                AS age,
    CAST(height_cm AS INTEGER)          AS height_cm,
    CAST(is_alive AS BOOLEAN)           AS is_alive
FROM read_csv_auto('{{ env_var("DBT_DATA_PATH", "../data/raw/characters.csv") }}')
