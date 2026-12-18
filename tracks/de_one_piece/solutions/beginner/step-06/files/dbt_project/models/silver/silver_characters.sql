-- One row per pirate.
-- Cleaning rules (see docs/IMPROVEMENT.md and docs/decisions/001-silver-cleaning-rules.md):
--   * duplicated character_id: keep the cleanest spelling (no padding, not all caps)
--   * sea_region: normalised to the 6 official regions
--   * crew_id pointing to an unknown crew: set to NULL, raw value kept in raw_crew_id
WITH ranked AS (
    SELECT
        *,
        ROW_NUMBER() OVER (
            PARTITION BY character_id
            ORDER BY (name <> TRIM(name)), (name = UPPER(name)), name
        ) AS duplicate_rank
    FROM {{ ref('bronze_characters') }}
),

deduplicated AS (
    SELECT *
    FROM ranked
    WHERE duplicate_rank = 1
)

SELECT
    characters.character_id,
    TRIM(characters.name) AS name,
    characters.epithet,
    crews.crew_id AS crew_id,
    characters.crew_id AS raw_crew_id,
    characters.role,
    {{ normalize_sea_region('characters.sea_region') }} AS sea_region,
    characters.devil_fruit,
    characters.devil_fruit_type,
    characters.haki,
    CAST(characters.current_bounty AS BIGINT) AS current_bounty,
    characters.status,
    CAST(characters.first_seen_date AS DATE) AS first_seen_date
FROM deduplicated AS characters
LEFT JOIN {{ ref('bronze_crews') }} AS crews
    ON characters.crew_id = crews.crew_id
