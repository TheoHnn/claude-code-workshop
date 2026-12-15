WITH bronze AS (
    SELECT * FROM {{ ref('bronze_sea_incidents') }}
)

SELECT
    incident_id,
    incident_date,
    sea_region,
    incident_type,
    severity,
    crew_id,
    casualties,
    resolved,
    EXTRACT(YEAR FROM incident_date)    AS incident_year,

    -- Score de sévérité pour agrégations
    CASE severity
        WHEN 'Critical' THEN 4
        WHEN 'High'     THEN 3
        WHEN 'Medium'   THEN 2
        WHEN 'Low'      THEN 1
        ELSE 0
    END                                 AS severity_score

FROM bronze
