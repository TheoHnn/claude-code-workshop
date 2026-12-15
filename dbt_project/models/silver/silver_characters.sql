WITH bronze AS (
    SELECT * FROM {{ ref('bronze_characters') }}
),

devil_fruits AS (
    SELECT
        current_owner_id,
        is_awakened
    FROM {{ ref('bronze_devil_fruits') }}
)

SELECT
    b.character_id,
    b.character_name,
    b.crew_id,
    LOWER(TRIM(b.role))                 AS role,
    b.bounty,
    b.devil_fruit,
    b.devil_fruit_type,
    b.haki,
    b.origin_island,
    b.age,
    b.height_cm,
    b.is_alive,

    -- Booléens de capacité
    CASE WHEN b.devil_fruit IS NOT NULL THEN TRUE ELSE FALSE END AS has_devil_fruit,
    CASE WHEN b.haki IS NOT NULL THEN TRUE ELSE FALSE END        AS has_haki,

    -- Nombre de types de haki maîtrisés
    CASE
        WHEN b.haki IS NULL THEN 0
        ELSE LENGTH(b.haki) - LENGTH(REPLACE(b.haki, '+', '')) + 1
    END                                 AS haki_type_count,

    -- Fruit éveillé (source : table devil_fruits)
    COALESCE(df.is_awakened, FALSE)     AS is_fruit_awakened

FROM bronze b
LEFT JOIN devil_fruits df ON b.character_id = df.current_owner_id
