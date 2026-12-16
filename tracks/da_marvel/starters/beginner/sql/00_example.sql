-- Example query: number of characters per alignment.
SELECT
    ALIGN AS alignment,
    COUNT(*) AS character_count
FROM characters
GROUP BY ALIGN
ORDER BY character_count DESC
