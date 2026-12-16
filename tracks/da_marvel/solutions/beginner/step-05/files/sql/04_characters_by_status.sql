-- Characters per alignment and status.
SELECT
    ALIGN AS alignment,
    ALIVE AS status,
    COUNT(*) AS character_count
FROM characters
GROUP BY ALIGN, ALIVE
ORDER BY character_count DESC
