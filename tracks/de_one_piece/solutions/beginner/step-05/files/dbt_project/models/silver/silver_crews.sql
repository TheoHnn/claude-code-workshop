SELECT
    crew_id,
    crew_name,
    ship_name,
    sea_region,
    threat_level,
    CAST(founded_year AS INTEGER) AS founded_year
FROM {{ ref('bronze_crews') }}
