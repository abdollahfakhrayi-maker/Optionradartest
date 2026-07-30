import requests
import json
from datetime import datetime

url = "https://cdn.tsetmc.com/api/Instrument/GetInstrumentOptionMarketWatch/1"

r = requests.get(url, timeout=60)

data = r.json()

with open("options.json","w",encoding="utf-8") as f:
    json.dump(data,f,ensure_ascii=False)

print("Saved:", datetime.now())
