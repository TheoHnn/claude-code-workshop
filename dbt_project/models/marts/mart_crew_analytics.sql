WITH crews AS (
    SELECT * FROM {{ ref('stg_crews') }}
),

characters AS (
    SELECT * FROM {{ ref('stg_characters') }}
),

-- Agrégation des caractéristiques par équipage
crew_stats AS (
    SELECT
        c.crew_id,
        COUNT(c.character_id)                           AS member_count,
        SUM(CASE WHEN c.has_devil_fruit THEN 1 ELSE 0 END) AS members_with_fruit,
        SUM(CASE WHEN c.has_haki THEN 1 ELSE 0 END)    AS members_with_haki,
        MAX(c.bounty)                                   AS highest_individual_bounty,
        SUM(c.bounty)                                   AS sum_individual_bounties
    FROM characters c
    GROUP BY c.crew_id
),

final AS (
    SELECT
        cr.crew_id,
        cr.crew_name,
        cr.captain_name,
        cr.sea_region,
        cr.threat_level,
        cr.threat_label,
        cr.total_bounty,
        cr.crew_size,
        cr.is_active,
        cs.members_with_fruit,
        cs.members_with_haki,
        cs.highest_individual_bounty,

        -- Taux de membres avec un fruit du démon
        ROUND(
            CAST(cs.members_with_fruit AS DOUBLE) / NULLIF(cr.crew_size, 0),
            4
        )                                               AS devil_fruit_rate,

        -- Taux de membres maîtrisant le haki
        ROUND(
            CAST(cs.members_with_haki AS DOUBLE) / NULLIF(cr.crew_size, 0),
            4
        )                                               AS haki_rate

        -- TODO (Marine HQ): Ajouter le calcul du bounty moyen par membre
        -- Formule attendue : total_bounty / NULLIF(crew_size, 0) AS avg_bounty_per_member

        -- TODO (Marine HQ): Joindre avec devil_fruits pour compter les fruits éveillés (is_awakened = true) par équipage
        -- Aide : créer une CTE devil_fruits AS (SELECT * FROM read_csv_auto(...))
        -- puis LEFT JOIN sur current_owner_id → character_id → crew_id

        -- TODO (Marine HQ): Ajouter un filtre pour exclure les équipages dissous (crew_size = 0)
        -- Aide : utiliser la colonne is_active ou WHERE crew_size > 0 dans le SELECT final

    FROM crews cr
    LEFT JOIN crew_stats cs ON cr.crew_id = cs.crew_id
)

SELECT * FROM final
ORDER BY total_bounty DESC
