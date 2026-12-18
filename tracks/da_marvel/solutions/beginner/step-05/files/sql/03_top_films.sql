-- Top 10 films by worldwide box office.
SELECT
    title,
    release_date,
    box_office_worldwide AS box_office
FROM films
ORDER BY box_office_worldwide DESC
LIMIT 10
