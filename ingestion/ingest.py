import requests
import json
import os
current_dir = os.path.dirname(os.path.abspath(__file__))
config_dir = os.path.join(current_dir,'..','data/raw')
normalized_path = os.path.normpath(config_dir)
url = "https://api.open-meteo.com/v1/forecast?latitude=22.15&longitude=-100.98&hourly=temperature_2m,precipitation,windspeed_10m&forecast_days=7"

response = requests.get(url)

if response.status_code == 200:
    data = response.json()

    filename = f'{normalized_path}/weather_raw.json'
    with open(filename,'w',encoding='utf-8') as f:
        json.dump(data,f,ensure_ascii=False,indent=4)

    print(f'Codigo de estado: {response.status_code}')
else:
    print('Status incorrecto, el archivo no se guardó')