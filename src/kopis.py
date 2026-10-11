import glob
import os
import re
import pandas as pd

# KKOPIS 원본 엑셀 파일 찾기
files = glob.glob("data/raw/kopis/*.xlsx")

result = []

for file in files:

    # 파일명에서 연도 추출
    filename = os.path.basename(file)
    year = int(re.search(r"20\d{2}", filename).group())

    # 원본 엑셀 읽기
    df = pd.read_excel(file, header=None, engine="openpyxl")

    print("\n" + "=" * 60)
    print("연도:", year)

    # kopis 지표의 실제 열 위치
    metric_columns = {
        "공연건수": 2,
        "상연횟수": 6,
        "총 티켓판매수": 12,
        "총 티켓판매액": 14
    }
        
    # 장르가 연극/뮤지컬인 행만 추출
    genre_rows = df[df[1].isin(["연극", "뮤지컬"])].copy()

    # 필요한 데이터 추출
    temp = pd.DataFrame({
        "연도": year,
        "장르": genre_rows[1],
        "공연건수": genre_rows[metric_columns["공연건수"]],
        "상연횟수": genre_rows[metric_columns["상연횟수"]],
        "총 티켓판매수": genre_rows[metric_columns["총 티켓판매수"]],
        "총 티켓판매액": genre_rows[metric_columns["총 티켓판매액"]]
    })

    result.append(temp)

# 모든 연도 합치기
result = pd.concat(result, ignore_index=True)

# 숫자형으로 변환
numeric_columns = [
    "공연건수",
    "상연횟수",
    "총 티켓판매수",
    "총 티켓판매액"
]

for col in numeric_columns:
    result[col] = pd.to_numeric(
        result[col], 
        errors="coerce"
    )

# 같은 연도 + 장르별 전국 합계
result = (
    result
    .groupby(
        ["연도", "장르"],
        as_index=False
        )[numeric_columns]
        .sum()
)

# 연도/장르 순서 정리
result = result.sort_values(
    ["연도", "장르"]
    )

# 장르(연극/뮤지컬)를 컬럼으로 펼치기
result = result.pivot(
    index='연도',
    columns='장르',
    values=numeric_columns
)

result.columns = [
    f"{metric}_{genre}"
    for metric, genre in result.columns
]

# 연도를 일반 컬럼으로 복원
result = result.reset_index()

# 저장
result.to_csv(
    "data/processed/kopis_performance.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\n최종 결과")
print(result.to_string(index=False))
