SELECT
    character_id,
    TRIM(name) AS name,
    epithet,
    crew_id,
    role,
    sea_region,
    devil_fruit,
    devil_fruit_type,
    haki,
    TRY_CAST(current_bounty AS BIGINT) AS current_bounty,
    status,
    CAST(first_seen_date AS DATE) AS first_seen_date
FROM {{ ref('bronze_characters') }}
