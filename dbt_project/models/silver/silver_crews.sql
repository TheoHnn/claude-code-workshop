WITH bronze AS (
    SELECT * FROM {{ ref('bronze_crews') }}
)

SELECT
    crew_id,
    crew_name,
    captain_name,
    sea_region,
    ship_name,
    crew_size,
    total_bounty,
    threat_level,
    first_appearance_arc,

    -- Label lisible pour le dashboard
    CASE threat_level
        WHEN 'Critical' THEN '🔴 CRITIQUE'
        WHEN 'High'     THEN '🟠 ÉLEVÉ'
        WHEN 'Medium'   THEN '🟡 MOYEN'
        WHEN 'Low'      THEN '🟢 FAIBLE'
        ELSE '⚪ INCONNU'
    END                                 AS threat_label,

    -- Flag équipage actif
    CASE WHEN crew_size > 0 THEN TRUE ELSE FALSE END AS is_active,

    -- Score numérique pour tri / calculs
    CASE threat_level
        WHEN 'Critical' THEN 4
        WHEN 'High'     THEN 3
        WHEN 'Medium'   THEN 2
        WHEN 'Low'      THEN 1
        ELSE 0
    END                                 AS threat_score

FROM bronze
