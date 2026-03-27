SELECT
time,
temperature,
precipitation,
windspeed,
(13.12 + 0.6215 * temperature - 11.37 * (windspeed ^ 0.16) +
 0.3965 * temperature * (windspeed ^ 0.16)) AS feels_like

FROM {{ ref('stg_weather')}}