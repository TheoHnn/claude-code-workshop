-- Worldwide box office per MCU phase (USD).
SELECT
    phase,
    COUNT(*) AS film_count,
    SUM(box_office_usd) AS box_office
FROM films_clean
GROUP BY phase
ORDER BY phase
