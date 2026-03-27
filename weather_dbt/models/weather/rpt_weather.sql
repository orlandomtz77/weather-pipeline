SELECT
DATE(time) as date,
AVG(temperature) as temp_prom,
MAX(temperature) as temp_max,
MIN(temperature) as temp_min,
AVG(windspeed) as wdspd_prom
FROM {{ ref('fct_weather') }}
GROUP BY DATE(time)
