import glob
import os
import pandas as pd

# KOSIS 원본 엑셀 파일 3개 가져오기
files = glob.glob("data/raw/kosis/*.xlsx")

# 파일명과 문화활동 종류 연결
genre_map = {
    "movies_count.xlsx": "영화_관람횟수",
    "dreams_count.xlsx": "연극_관람횟수",
    "musicals_count.xlsx": "뮤지컬_관람횟수"
}

result = []

for file in files:

    filename = os.path.basename(file)
    genre = genre_map[filename]

    # KOSIS 엘셀을 원보 형태 그대로 읽기
    df = pd.read_excel(file, header=None)

    # 1행에서 '전체평균'이 있는 열 찾기
    average_columns = [
        i for i, value in enumerate(df.iloc[1])
        if value == "전체평균"
    ]

    # 연도 + 전체평균 값 추출
    data = []

    for col in average_columns:

        year = df.iloc[0, col]
        value = df.iloc[2, col]

        data.append({
            "연도": year,
            "값": value
        })

    temp = pd.DataFrame(data)

    #문화활동 종류 컬럼 추가
    temp["문화활동"] = genre

    result.append(temp)

#세 파일 합치기
result = pd.concat(result, ignore_index=True)

# 연도 숫자로 변환
result['연도'] = pd.to_numeric(result["연도"], errors="coerce")

# 값 숫자로 변환
result['값'] = pd.to_numeric(result['값'], errors="coerce")

# 영화 / 연극 / 뮤지컬을 가로 방향으로 변환
result = result.pivot(
    index="연도",
    columns="문화활동",
    values="값"
).reset_index()

# 연도순 정렬
result = result.sort_values("연도")

# 컬럼 순서 정리
result = result[["연도", "영화_관람횟수", "연극_관람횟수", "뮤지컬_관람횟수"]]

# csv 저장
result.to_csv(
    "data/processed/kosis_culture_count.csv",
    index=False,
    encoding="utf-8-sig"
)

print(result)