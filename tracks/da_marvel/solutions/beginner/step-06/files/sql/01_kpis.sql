-- Headline KPIs for the board (cleaned views only).
SELECT
    (SELECT SUM(box_office_usd) FROM films_clean) AS total_box_office,
    (SELECT COUNT(*) FROM films_clean) AS film_count,
    (SELECT COUNT(*) FROM characters_clean) AS character_count,
    (SELECT AVG(CASE WHEN status = 'Alive' THEN 1.0 ELSE 0.0 END) FROM characters_clean WHERE status IS NOT NULL)
        AS alive_share
