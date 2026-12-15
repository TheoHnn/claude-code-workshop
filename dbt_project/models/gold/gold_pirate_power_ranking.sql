WITH characters AS (
    SELECT * FROM {{ ref('silver_characters') }}
),

last_bounty_update AS (
    SELECT
        character_id,
        MAX(bounty_date) AS last_bounty_date
    FROM {{ ref('silver_bounty_history') }}
    GROUP BY character_id
),

crews AS (
    SELECT crew_id, crew_name, sea_region
    FROM {{ ref('silver_crews') }}
)

SELECT
    c.character_id,
    c.character_name,
    c.role,
    cr.crew_name,
    cr.sea_region,
    c.bounty,
    lb.last_bounty_date,
    c.devil_fruit,
    c.devil_fruit_type,
    c.is_fruit_awakened,
    c.haki,
    c.haki_type_count,
    c.is_alive,

    -- Score de puissance composite (0–1) : bounty 60% + haki 25% + fruit 15%
    ROUND(
        LEAST(1.0,
            CAST(c.bounty AS DOUBLE) / 2000000000.0 * 0.6
            + c.haki_type_count / 3.0 * 0.25
            + CASE WHEN c.has_devil_fruit  THEN 0.10 ELSE 0 END
            + CASE WHEN c.is_fruit_awakened THEN 0.05 ELSE 0 END
        ),
        4
    )                                   AS power_score,

    -- Classement par région (tous personnages vivants)
    RANK() OVER (
        PARTITION BY cr.sea_region
        ORDER BY c.bounty DESC
    )                                   AS regional_rank,

    -- Classement global
    RANK() OVER (ORDER BY c.bounty DESC) AS global_rank

FROM characters c
LEFT JOIN last_bounty_update lb ON c.character_id = lb.character_id
LEFT JOIN crews cr ON c.crew_id = cr.crew_id
WHERE c.is_alive = TRUE
ORDER BY c.bounty DESC
