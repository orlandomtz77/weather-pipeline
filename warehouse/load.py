import pandas as pd
import os
import psycopg2
from psycopg2.extras import execute_values
base_dir = os.path.dirname(os.path.abspath(__file__))
processed_path = os.path.join(os.path.join(base_dir,'..','data/processed'))
df = pd.read_csv(f'{processed_path}/weather_clean.csv')
conn = psycopg2.connect(
    host="localhost",
    port=5432,
    database="weather_db",
    user="weather_user",
    password="weather1234"
)
cur = conn.cursor()
cur.execute("""
CREATE TABLE IF NOT EXISTS weather_facts(
time TIMESTAMP,
temperature NUMERIC,
precipitation NUMERIC,
windspeed NUMERIC
)
""")
data = [tuple(row) for row in df.to_numpy()]
insert_query = """
INSERT INTO weather_facts(
time,
temperature,
precipitation,
windspeed
)VALUES %s
"""
execute_values(cur,insert_query,data)
conn.commit()
cur.close()
conn.close()