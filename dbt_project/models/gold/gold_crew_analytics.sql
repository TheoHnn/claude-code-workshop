WITH crews AS (
    SELECT * FROM {{ ref('silver_crews') }}
),

characters AS (
    SELECT * FROM {{ ref('silver_characters') }}
),

crew_stats AS (
    SELECT
        crew_id,
        COUNT(character_id)                                             AS member_count,
        SUM(CASE WHEN has_devil_fruit THEN 1 ELSE 0 END)               AS members_with_fruit,
        SUM(CASE WHEN has_haki THEN 1 ELSE 0 END)                      AS members_with_haki,
        SUM(CASE WHEN is_fruit_awakened THEN 1 ELSE 0 END)             AS awakened_fruit_count,
        MAX(bounty)                                                     AS highest_individual_bounty,
        SUM(bounty)                                                     AS sum_individual_bounties,
        ROUND(AVG(CAST(haki_type_count AS DOUBLE)), 2)                 AS avg_haki_types
    FROM characters
    GROUP BY crew_id
)

SELECT
    cr.crew_id,
    cr.crew_name,
    cr.captain_name,
    cr.sea_region,
    cr.threat_level,
    cr.threat_label,
    cr.threat_score,
    cr.total_bounty,
    cr.crew_size,
    cs.members_with_fruit,
    cs.members_with_haki,
    cs.awakened_fruit_count,
    cs.highest_individual_bounty,
    cs.avg_haki_types,

    -- Bounty moyen par membre
    ROUND(
        CAST(cr.total_bounty AS DOUBLE) / NULLIF(cr.crew_size, 0),
        0
    )                                                                   AS avg_bounty_per_member,

    -- Taux de membres avec un fruit du démon
    ROUND(
        CAST(cs.members_with_fruit AS DOUBLE) / NULLIF(cr.crew_size, 0),
        4
    )                                                                   AS devil_fruit_rate,

    -- Taux de membres maîtrisant le haki
    ROUND(
        CAST(cs.members_with_haki AS DOUBLE) / NULLIF(cr.crew_size, 0),
        4
    )                                                                   AS haki_rate,

    -- Taux de fruits éveillés parmi les porteurs
    ROUND(
        CAST(cs.awakened_fruit_count AS DOUBLE) / NULLIF(cs.members_with_fruit, 0),
        4
    )                                                                   AS awakening_rate,

    -- Threat index composite (0–1) : bounty 50% + fruit 30% + haki 20%
    ROUND(
        LEAST(1.0,
            CAST(cr.total_bounty AS DOUBLE) / 10000000000.0 * 0.5
            + CAST(cs.members_with_fruit AS DOUBLE) / NULLIF(cr.crew_size, 0) * 0.3
            + CAST(cs.members_with_haki AS DOUBLE) / NULLIF(cr.crew_size, 0) * 0.2
        ),
        4
    )                                                                   AS threat_index

FROM crews cr
LEFT JOIN crew_stats cs ON cr.crew_id = cs.crew_id
WHERE cr.is_active = TRUE
ORDER BY cr.total_bounty DESC
