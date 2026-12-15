WITH bronze AS (
    SELECT * FROM {{ ref('bronze_bounty_history') }}
),

with_lag AS (
    SELECT
        record_id,
        character_id,
        bounty_amount,
        bounty_date,
        reason,
        EXTRACT(YEAR FROM bounty_date)  AS bounty_year,
        LAG(bounty_amount) OVER (
            PARTITION BY character_id
            ORDER BY bounty_date
        )                               AS previous_bounty,
        ROW_NUMBER() OVER (
            PARTITION BY character_id
            ORDER BY bounty_date
        )                               AS bounty_increase_number
    FROM bronze
)

SELECT
    record_id,
    character_id,
    bounty_amount,
    bounty_date,
    reason,
    bounty_year,
    previous_bounty,
    bounty_increase_number,

    -- Delta absolu
    bounty_amount - COALESCE(previous_bounty, 0)        AS bounty_delta,

    -- Progression en pourcentage (NULL pour la première prime)
    CASE
        WHEN previous_bounty IS NULL OR previous_bounty = 0 THEN NULL
        ELSE ROUND(
            (bounty_amount - previous_bounty) * 100.0 / previous_bounty,
            2
        )
    END                                                 AS bounty_pct_change

FROM with_lag
ORDER BY character_id, bounty_date
