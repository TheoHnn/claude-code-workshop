-- One row per bounty update.
-- Cleaning rules:
--   * bounty arrives as text in 3 formats: 1500000000 / 1,500,000,000 / 1.5B or 300.0M
--     (M/B values are rounded at the source: precision is lost, see docs/IMPROVEMENT.md)
--   * updates dated after the extract date are excluded (data entry errors)
WITH parsed AS (
    SELECT
        history_id,
        character_id,
        bounty AS raw_bounty,
        CASE
            WHEN bounty LIKE '%B' THEN CAST(ROUND(CAST(REPLACE(bounty, 'B', '') AS DOUBLE) * 1e9) AS BIGINT)
            WHEN bounty LIKE '%M' THEN CAST(ROUND(CAST(REPLACE(bounty, 'M', '') AS DOUBLE) * 1e6) AS BIGINT)
            ELSE CAST(REPLACE(bounty, ',', '') AS BIGINT)
        END AS bounty,
        CAST(effective_date AS DATE) AS effective_date,
        reason
    FROM {{ ref('bronze_bounty_history') }}
)

SELECT
    history_id,
    character_id,
    raw_bounty,
    bounty,
    effective_date,
    reason
FROM parsed
WHERE effective_date <= CAST('{{ var("extract_date") }}' AS DATE)
