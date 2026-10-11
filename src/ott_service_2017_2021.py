import pandas as pd

data = {
    "연도": [2017, 2018, 2019, 2020, 2021],
    "넷플릭스": [0.8, 1.3, 4.9, 16.3, 24.0],
    "티빙": [3.1, 1.3, 2.2, 3.0, 4.4],
    "왓챠": [None, 0.2, 0.3, 0.8, 1.4],
    "웨이브": [None, None, None, 3.2, 4.4],
    "쿠팡플레이": [None, None, None, None, 0.3]
}

df = pd.DataFrame(data)

df = df.melt(
    id_vars="연도",
    var_name="서비스",
    value_name="이용률"
)

df.to_csv(
    "data/processed/ott_service_2017_2021.csv",
    index=False,
    encoding="utf-8-sig"
)

print(df)