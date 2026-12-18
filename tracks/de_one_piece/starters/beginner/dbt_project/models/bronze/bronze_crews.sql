-- Raw crews, loaded as text. Paths are relative to dbt_project/ (run dbt from there).
SELECT *
FROM read_csv('../data/raw/crews.csv', header = true, all_varchar = true)
