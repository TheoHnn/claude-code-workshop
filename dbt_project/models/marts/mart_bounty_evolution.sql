WITH bounty_history AS (
    SELECT * FROM {{ ref('stg_bounty_history') }}
),

characters AS (
    SELECT
        character_id,
        character_name,
        crew_id,
        role
    FROM {{ ref('stg_characters') }}
),

-- Jointure bounty history avec informations personnage
history_enriched AS (
    SELECT
        bh.record_id,
        bh.character_id,
        c.character_name,
        c.crew_id,
        c.role,
        bh.bounty_amount,
        bh.bounty_date,
        bh.bounty_year,
        bh.reason,
        -- Bounty précédent pour calculer la progression
        LAG(bh.bounty_amount) OVER (
            PARTITION BY bh.character_id
            ORDER BY bh.bounty_date
        )                               AS previous_bounty,
        -- Rang chronologique par personnage
        ROW_NUMBER() OVER (
            PARTITION BY bh.character_id
            ORDER BY bh.bounty_date
        )                               AS bounty_increase_number
    FROM bounty_history bh
    LEFT JOIN characters c ON bh.character_id = c.character_id
),

final AS (
    SELECT
        record_id,
        character_id,
        character_name,
        crew_id,
        role,
        bounty_amount,
        bounty_date,
        bounty_year,
        reason,
        previous_bounty,
        bounty_increase_number,
        -- Delta absolu
        bounty_amount - COALESCE(previous_bounty, 0) AS bounty_delta

        -- TODO (Marine HQ): Calculer la progression en pourcentage par rapport au bounty précédent
        -- Formule attendue :
        --   CASE
        --     WHEN previous_bounty IS NULL OR previous_bounty = 0 THEN NULL
        --     ELSE ROUND((bounty_amount - previous_bounty) * 100.0 / previous_bounty, 2)
        --   END AS bounty_pct_change
        -- Objectif : identifier les "pics" de menace (augmentations > 200%) pour alertes Marine

    FROM history_enriched
)

SELECT * FROM final
ORDER BY character_id, bounty_date
