WITH source AS (
    SELECT * FROM read_csv_auto('{{ env_var("DBT_DATA_PATH", "../../data/raw/crews.csv") }}')
),

cleaned AS (
    SELECT
        CAST(crew_id AS INTEGER)            AS crew_id,
        TRIM(crew_name)                     AS crew_name,
        TRIM(captain_name)                  AS captain_name,
        TRIM(sea_region)                    AS sea_region,
        TRIM(ship_name)                     AS ship_name,
        CAST(crew_size AS INTEGER)          AS crew_size,
        CAST(total_bounty AS BIGINT)        AS total_bounty,
        TRIM(threat_level)                  AS threat_level,
        TRIM(first_appearance_arc)          AS first_appearance_arc,
        -- Label lisible pour le dashboard
        CASE threat_level
            WHEN 'Critical' THEN '🔴 CRITIQUE'
            WHEN 'High'     THEN '🟠 ÉLEVÉ'
            WHEN 'Medium'   THEN '🟡 MOYEN'
            WHEN 'Low'      THEN '🟢 FAIBLE'
            ELSE '⚪ INCONNU'
        END                                 AS threat_label,
        -- Flag équipages actifs (crew_size > 0)
        CASE WHEN CAST(crew_size AS INTEGER) > 0 THEN TRUE ELSE FALSE END AS is_active
    FROM source
)

SELECT * FROM cleaned
