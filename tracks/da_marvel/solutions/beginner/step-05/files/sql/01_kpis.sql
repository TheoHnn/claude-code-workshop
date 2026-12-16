-- Headline KPIs for the board.
SELECT
    (SELECT SUM(box_office_worldwide) FROM films) AS total_box_office,
    (SELECT COUNT(*) FROM films) AS film_count,
    (SELECT COUNT(*) FROM characters) AS character_count,
    (SELECT AVG(CASE WHEN ALIVE = 'Living Characters' THEN 1.0 ELSE 0.0 END) FROM characters) AS alive_share
