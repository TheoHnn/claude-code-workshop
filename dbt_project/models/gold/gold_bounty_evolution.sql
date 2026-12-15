WITH bounty_history AS (
    SELECT * FROM {{ ref('silver_bounty_history') }}
),

characters AS (
    SELECT
        character_id,
        character_name,
        crew_id,
        role,
        devil_fruit,
        has_devil_fruit,
        has_haki
    FROM {{ ref('silver_characters') }}
)

SELECT
    bh.record_id,
    bh.character_id,
    c.character_name,
    c.crew_id,
    c.role,
    c.devil_fruit,
    c.has_devil_fruit,
    c.has_haki,
    bh.bounty_amount,
    bh.bounty_date,
    bh.bounty_year,
    bh.reason,
    bh.previous_bounty,
    bh.bounty_increase_number,
    bh.bounty_delta,
    bh.bounty_pct_change,

    -- Alerte Marine : pic de prime > 200%
    CASE
        WHEN bh.bounty_pct_change > 200 THEN TRUE
        ELSE FALSE
    END                             AS is_threat_spike,

    -- Catégorie d'augmentation pour le dashboard
    CASE
        WHEN bh.bounty_pct_change IS NULL   THEN 'Prime initiale'
        WHEN bh.bounty_pct_change >= 200    THEN '🚨 Spike critique'
        WHEN bh.bounty_pct_change >= 100    THEN '🔺 Forte hausse'
        WHEN bh.bounty_pct_change >= 50     THEN '↑ Hausse modérée'
        ELSE '→ Hausse faible'
    END                             AS increase_category

FROM bounty_history bh
LEFT JOIN characters c ON bh.character_id = c.character_id
ORDER BY bh.character_id, bh.bounty_date
