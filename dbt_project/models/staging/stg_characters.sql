WITH source AS (
    SELECT * FROM read_csv_auto('{{ env_var("DBT_DATA_PATH", "../../data/raw/characters.csv") }}')
),

cleaned AS (
    SELECT
        CAST(character_id AS INTEGER)       AS character_id,
        TRIM(name)                          AS character_name,
        CAST(crew_id AS INTEGER)            AS crew_id,
        LOWER(TRIM(role))                   AS role,
        CAST(bounty AS BIGINT)              AS bounty,
        NULLIF(TRIM(devil_fruit), '')       AS devil_fruit,
        NULLIF(TRIM(devil_fruit_type), '')  AS devil_fruit_type,
        NULLIF(TRIM(haki), '')              AS haki,
        TRIM(origin_island)                 AS origin_island,
        CAST(age AS INTEGER)                AS age,
        CAST(height_cm AS INTEGER)          AS height_cm,
        CAST(is_alive AS BOOLEAN)           AS is_alive,
        -- Colonnes calculées
        CASE
            WHEN devil_fruit IS NOT NULL AND TRIM(devil_fruit) != '' THEN TRUE
            ELSE FALSE
        END                                 AS has_devil_fruit,
        CASE
            WHEN haki IS NOT NULL AND TRIM(haki) != '' THEN TRUE
            ELSE FALSE
        END                                 AS has_haki
    FROM source
)

SELECT * FROM cleaned
