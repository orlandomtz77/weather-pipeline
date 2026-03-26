import pandas as pd
import os
import json
base_dir = os.path.dirname(os.path.abspath(__file__))
raw_path = os.path.join(os.path.join(base_dir,'..','data/raw'))
processed_path = os.path.join(os.path.join(base_dir,'..','data/processed'))

with open(f'{raw_path}/weather_raw.json','r',encoding='utf-8') as file:
    data = json.load(file)

df = pd.DataFrame(data['hourly'])
df.rename(columns={'temperature_2m':'temperature','windspeed_10m':'windspeed'},inplace= True)
df.to_csv(f'{processed_path}/weather_clean.csv',index=False)