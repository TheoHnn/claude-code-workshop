-- Top 10 films by worldwide box office (USD).
SELECT
    title,
    release_date,
    box_office_usd AS box_office
FROM films_clean
ORDER BY box_office_usd DESC
LIMIT 10
