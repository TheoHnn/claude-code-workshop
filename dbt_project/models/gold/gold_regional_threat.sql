WITH crews AS (
    SELECT * FROM {{ ref('gold_crew_analytics') }}
),

incidents AS (
    SELECT * FROM {{ ref('silver_sea_incidents') }}
),

marine AS (
    SELECT * FROM {{ ref('silver_marine_officers') }}
),

-- Agrégation des équipages par région
crew_by_region AS (
    SELECT
        sea_region,
        COUNT(crew_id)                                                  AS active_crew_count,
        SUM(total_bounty)                                               AS region_total_bounty,
        MAX(total_bounty)                                               AS highest_crew_bounty,
        ROUND(AVG(threat_index), 4)                                     AS avg_threat_index,
        SUM(CASE WHEN threat_level = 'Critical' THEN 1 ELSE 0 END)     AS critical_crews,
        SUM(CASE WHEN threat_level = 'High'     THEN 1 ELSE 0 END)     AS high_crews
    FROM crews
    GROUP BY sea_region
),

-- Agrégation des incidents par région
incident_by_region AS (
    SELECT
        sea_region,
        COUNT(incident_id)                                              AS total_incidents,
        SUM(casualties)                                                 AS total_casualties,
        SUM(CASE WHEN severity = 'Critical' THEN 1 ELSE 0 END)        AS critical_incidents,
        SUM(CASE WHEN resolved = FALSE      THEN 1 ELSE 0 END)        AS unresolved_incidents
    FROM incidents
    GROUP BY sea_region
),

-- Couverture Marine par région
marine_by_region AS (
    SELECT
        assigned_region,
        COUNT(officer_id)                                               AS officer_count,
        MAX(fighting_power)                                             AS max_fighting_power,
        ROUND(AVG(fighting_power), 0)                                  AS avg_fighting_power
    FROM marine
    GROUP BY assigned_region
)

SELECT
    cr.sea_region,
    cr.active_crew_count,
    cr.region_total_bounty,
    cr.highest_crew_bounty,
    cr.avg_threat_index,
    cr.critical_crews,
    cr.high_crews,
    COALESCE(ir.total_incidents, 0)                                     AS total_incidents,
    COALESCE(ir.total_casualties, 0)                                    AS total_casualties,
    COALESCE(ir.critical_incidents, 0)                                  AS critical_incidents,
    COALESCE(ir.unresolved_incidents, 0)                                AS unresolved_incidents,
    COALESCE(mr.officer_count, 0)                                       AS marine_officer_count,
    COALESCE(mr.max_fighting_power, 0)                                  AS marine_max_power,
    COALESCE(mr.avg_fighting_power, 0)                                  AS marine_avg_power,

    -- Niveau d'alerte régional
    CASE
        WHEN cr.critical_crews >= 2
          OR COALESCE(ir.critical_incidents, 0) >= 3  THEN '🔴 DANGER EXTRÊME'
        WHEN cr.critical_crews >= 1
          OR cr.avg_threat_index >= 0.7              THEN '🟠 DANGER ÉLEVÉ'
        WHEN cr.high_crews >= 2
          OR cr.avg_threat_index >= 0.4              THEN '🟡 SURVEILLANCE RENFORCÉE'
        ELSE '🟢 SURVEILLANCE STANDARD'
    END                                                                 AS regional_alert_level

FROM crew_by_region cr
LEFT JOIN incident_by_region ir   ON cr.sea_region = ir.sea_region
LEFT JOIN marine_by_region mr     ON cr.sea_region = mr.assigned_region
ORDER BY cr.avg_threat_index DESC
