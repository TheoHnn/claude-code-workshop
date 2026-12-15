SELECT
    CAST(fruit_id AS INTEGER)           AS fruit_id,
    TRIM(fruit_name)                    AS fruit_name,
    TRIM(fruit_type)                    AS fruit_type,
    CAST(current_owner_id AS INTEGER)   AS current_owner_id,
    CAST(is_awakened AS BOOLEAN)        AS is_awakened,
    TRIM(power_description)             AS power_description
FROM read_csv_auto('{{ env_var("DBT_DATA_PATH", "../data/raw/devil_fruits.csv") }}')
