SELECT
    CAST(record_id AS INTEGER)          AS record_id,
    CAST(character_id AS INTEGER)       AS character_id,
    CAST(bounty_amount AS BIGINT)       AS bounty_amount,
    CAST(date AS DATE)                  AS bounty_date,
    TRIM(reason)                        AS reason
FROM read_csv_auto('{{ env_var("DBT_DATA_PATH", "../data/raw/bounty_history.csv") }}')
