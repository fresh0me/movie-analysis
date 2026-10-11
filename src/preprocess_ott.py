import glob
import pandas as pd

# 1. 원본 Excel 파일 찾기
file_path = glob.glob("data/raw/ott/*.xlsx")[0]

# 2. Excel 읽기
df = pd.read_excel(file_path, header=None)
df = df.iloc[:3, :].T
# 3. 데이터 크기 확인
print("데이터 크기:", df.shape)

# 4. 앞부분을 행/열을 바꿔서 확인
print('\n[원본 구조 확인]')
print(df.iloc[:3, :].T.to_string())

# 열 이름 지정
df.columns = ["연도","서비스","이용률"]

# 5 머리글 행 제거
df = df.iloc[1:].copy()

# 6 서비스 이름 정리
df["서비스"] =(
    df["서비스"]
    .str.replace(r"\(.*\)","", regex=True)
    .str.strip()
)

# 7 분석에 사용할 OTT 서비스만 선택
target_services = ["웨이브" , "티빙" , "왓챠" , "넷플릭스", "쿠팡플레이"]
df = df[df["서비스"].isin(target_services)].copy()

# 8 연도를 숫자형으로 변환
df["연도"] = pd.to_numeric(df["연도"], errors="coerce")

# 9 2020~2025년 데이터만 선택
df = df[df["연도"].between(2020, 2025)].copy()

# 10 열 순서 정리
df = df[["연도", "서비스", "이용률"]]

# 11. 연도와 서비스 기준으로 정렬
df = df.sort_values(["연도", "서비스"]).reset_index(drop=True)

# 12. 전처리 데이터 저장
output_path = "data/processed/ott_service.csv"

df.to_csv(output_path, index=False, encoding="utf-8-sig")

print(f"\n저장완료: {output_path}")

'''
print("\n[최종 OTT 서비스 데이터]")
print(df)

print("\n[데이터 크기]")
print(df.shape)
'''