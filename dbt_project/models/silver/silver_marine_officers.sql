WITH bronze AS (
    SELECT * FROM {{ ref('bronze_marine_officers') }}
)

SELECT
    officer_id,
    officer_name,
    rank,
    assigned_region,
    fighting_power,
    haki_types,
    is_active,

    -- Nombre de types de haki maîtrisés
    CASE
        WHEN haki_types IS NULL THEN 0
        ELSE LENGTH(haki_types) - LENGTH(REPLACE(haki_types, '+', '')) + 1
    END                                 AS haki_type_count,

    -- Score hiérarchique pour pondérer la couverture Marine
    CASE rank
        WHEN 'amiral'           THEN 5
        WHEN 'vice-amiral'      THEN 4
        WHEN 'contre-amiral'    THEN 3
        WHEN 'capitaine'        THEN 2
        ELSE 1
    END                                 AS rank_score

FROM bronze
WHERE is_active = TRUE
