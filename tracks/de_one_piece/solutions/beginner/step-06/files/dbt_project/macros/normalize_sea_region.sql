{% macro normalize_sea_region(column) %}
    CASE REPLACE(LOWER(TRIM({{ column }})), ' ', '')
        WHEN 'eastblue' THEN 'East Blue'
        WHEN 'westblue' THEN 'West Blue'
        WHEN 'northblue' THEN 'North Blue'
        WHEN 'nortblue' THEN 'North Blue'
        WHEN 'southblue' THEN 'South Blue'
        WHEN 'grandline' THEN 'Grand Line'
        WHEN 'newworld' THEN 'New World'
        WHEN 'newwolrd' THEN 'New World'
    END
{% endmacro %}
