SELECT
    CAST(incident_id AS INTEGER)        AS incident_id,
    CAST(incident_date AS DATE)         AS incident_date,
    TRIM(sea_region)                    AS sea_region,
    TRIM(incident_type)                 AS incident_type,
    TRIM(severity)                      AS severity,
    CAST(crew_id AS INTEGER)            AS crew_id,
    CAST(casualties AS INTEGER)         AS casualties,
    CAST(resolved AS BOOLEAN)           AS resolved
FROM read_csv_auto('{{ env_var("DBT_DATA_PATH", "../data/raw/sea_incidents.csv") }}')
