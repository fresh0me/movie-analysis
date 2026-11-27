import os
import requests
import json

API_KEY = os.environ["KOBIS_API_KEY"]

url = (
    "https://kobis.or.kr/kobisopenapi/webservice/rest/"
    f"boxoffice/searchDailyBoxOfficeList.json?key={API_KEY}&targetDt=20250730"
)

response = requests.get(url)

data = response.json()

with open(
    "data/raw/kobis/daily_20250730.json",
    "w",
    encoding="utf-8"
) as f:
    json.dump(data, f, ensure_ascii=False, indent=4)

print("저장 완료!")
