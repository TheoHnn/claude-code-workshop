-- One row per MCU film, box office in USD.
-- Cleaning rules (see docs/IMPROVEMENT.md):
--   * some box office values are in millions of USD: values < 100,000 are multiplied by 1,000,000
--   * two films are listed twice under a variant title: keep the lowest film_id per release date
CREATE OR REPLACE VIEW films_clean AS
WITH normalised AS (
    SELECT
        film_id,
        title,
        CAST(release_date AS DATE) AS release_date,
        phase,
        CASE
            WHEN box_office_worldwide < 100000 THEN box_office_worldwide * 1000000
            ELSE box_office_worldwide
        END AS box_office_usd,
        budget AS budget_usd,
        ROW_NUMBER() OVER (PARTITION BY release_date ORDER BY film_id) AS duplicate_rank
    FROM films
)

SELECT
    film_id,
    title,
    release_date,
    phase,
    CAST(box_office_usd AS BIGINT) AS box_office_usd,
    budget_usd
FROM normalised
WHERE duplicate_rank = 1
