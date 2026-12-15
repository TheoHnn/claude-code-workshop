WITH bronze AS (
    SELECT * FROM {{ ref('bronze_devil_fruits') }}
)

SELECT
    fruit_id,
    fruit_name,
    fruit_type,
    current_owner_id,
    is_awakened,
    power_description,

    -- Tier de puissance selon l'éveil
    CASE
        WHEN is_awakened AND fruit_type = 'Logia'      THEN 'Logia Éveillé'
        WHEN is_awakened AND fruit_type = 'Paramecia'  THEN 'Paramecia Éveillé'
        WHEN is_awakened AND fruit_type = 'Zoan'       THEN 'Zoan Éveillé'
        WHEN fruit_type = 'Logia'                      THEN 'Logia'
        WHEN fruit_type = 'Mythical Zoan'              THEN 'Zoan Mythique'
        ELSE fruit_type
    END                                 AS power_tier

FROM bronze
