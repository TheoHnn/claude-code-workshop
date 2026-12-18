-- Worldwide box office per MCU phase.
SELECT
    phase,
    COUNT(*) AS film_count,
    SUM(box_office_worldwide) AS box_office
FROM films
GROUP BY phase
ORDER BY phase
