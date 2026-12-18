-- Typed crews. Crews are clean in this extract; regions are normalised the same way as characters.
SELECT
    crew_id,
    TRIM(crew_name) AS crew_name,
    TRIM(ship_name) AS ship_name,
    {{ normalize_sea_region('sea_region') }} AS sea_region,
    threat_level,
    CAST(founded_year AS INTEGER) AS founded_year
FROM {{ ref('bronze_crews') }}
