SELECT
time,
temperature,
precipitation,
windspeed
FROM {{source('weather','weather_facts')}}