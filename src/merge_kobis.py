import pandas as pd
import glob
import os

# KOBIS 파일 경로
files = glob.glob("data/raw/kobis/*.xls")

# 데이터 저장용
df_list = []
files = sorted(glob.glob("data/raw/kobis/*.xls"))

print(files)

for file in files:
    year = os.path.basename(file).split("_")[1].split(".")[0]

    df = pd.read_html(file, encoding="utf-8")[1]

    
    
    # 연도 컬럼 추가
    df["연도"] = int(year)

    df_list.append(df)

# 하나로 합치기
kobis = pd.concat(df_list, ignore_index=True)
# 영화별 순위가 숫자로 되어 있는 행만 남김
# "합계" 등의 집계 행은 제외
kobis['순위'] = pd.to_numeric(
    kobis['순위'],
    errors='coerce'
)
kobis = kobis[kobis['순위'].notna()].copy()

kobis = kobis.sort_values(
    by=["연도", "순위"]
).reset_index(drop=True)

# 저장
kobis.to_csv(
    "data/processed/kobis_all.csv",
    index=False,
    encoding="utf-8-sig"
)
