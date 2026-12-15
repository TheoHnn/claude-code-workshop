SELECT
    CAST(officer_id AS INTEGER)         AS officer_id,
    TRIM(name)                          AS officer_name,
    TRIM(rank)                          AS rank,
    TRIM(assigned_region)               AS assigned_region,
    CAST(fighting_power AS INTEGER)     AS fighting_power,
    NULLIF(TRIM(haki_types), '')        AS haki_types,
    CAST(is_active AS BOOLEAN)          AS is_active
FROM read_csv_auto('{{ env_var("DBT_DATA_PATH", "../data/raw/marine_officers.csv") }}')
