-- Characters per alignment and status (unknown values grouped as 'Unknown').
SELECT
    COALESCE(alignment, 'Unknown') AS alignment,
    COALESCE(status, 'Unknown') AS status,
    COUNT(*) AS character_count
FROM characters_clean
GROUP BY ALL
ORDER BY character_count DESC
