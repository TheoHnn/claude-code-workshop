SELECT
    history_id,
    character_id,
    TRY_CAST(bounty AS BIGINT) AS bounty,
    CAST(effective_date AS DATE) AS effective_date,
    reason
FROM {{ ref('bronze_bounty_history') }}
