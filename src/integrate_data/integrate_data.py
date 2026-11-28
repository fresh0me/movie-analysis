import pandas as pd

# ================================
# 1. KOBIS 영화 데이터 연도별 집계
# ================================

kobis = pd.read_csv(
    "data/processed/kobis_all.csv"
)

# 분석 기간: 2016~2025
kobis = kobis[kobis["연도"].between(2016, 2025)]

kobis_yearly = (
    kobis
    .groupby("연도", as_index=False)
    .agg(
        영화관_관객수=("관객수", "sum"),
        영화_매출액=("매출액", "sum")
    )
)

print("\nKOBIS 연도별 집계 확인")
print(kobis_yearly)
# 1인당 평균 영화 매출
# 실제 티켓 가격이 아니라 전체 영화 매출액을 전체 관객수로 나눈 값
kobis_yearly["1인당_평균_영화매출"] = (
    kobis_yearly["영화_매출액"]
    / kobis_yearly["영화관_관객수"]
)

# ================================
# 2. KBO 관중 데이터
# ================================

kbo = pd.read_csv(
    "data/raw/kbo/kbo_관중데이터.csv"
)

# -------------------------------
# 4. KOSIS 문화활동 데이터 
# -------------------------------

culture = pd.read_csv(
    "data/processed/kosis_culture_count.csv"
)

# -------------------------------
# 5. KOPIS 공연 데이터
# -------------------------------

kopis = pd.read_csv(
    "data/processed/kopis_performance.csv"
)

# 연극 / 뮤지컬을 가로 방향으로 변환
kopis_wide = kopis.pivot(
    index="연도",
    columns="장르",
    values=[
        "공연건수",
        "상연횟수",
        "총 티켓판매수",
        "총 티켓판매액"
    ]
).reset_index()

# MultiIndex 컬럼 정리
kopis_wide.columns = [
    "연도" if col[0] == "연도"
    else f"{col[0]}_{col[1]}"
    for col in kopis_wide.columns
]

# -------------------------------------------
# 6. 모든 데이터 연도 기준으로 통합
# -------------------------------------------

master = kobis_yearly.merge(
    kbo,
    on='연도',
    how='outer'
)

master = master.merge(
    culture,
    on='연도',
    how="outer"
)

master = master.merge(
    kopis_wide,
    on='연도',
    how='outer'
)

# ------------------------------------
# 7. 연도순 정렬
# ------------------------------------

master = master.sort_values('연도')

# -------------------------------------
# 8. 저장
# -------------------------------------

master.to_csv(
    "data/processed/analysis_master.csv",
    index=False,
    encoding='utf-8-sig'
)

# -------------------------------------
# 9. 결과 확인
# -------------------------------------

print("\n최종 통합 데이터")
print(master.to_string(index=False))

print("\n데이터 크기:", master.shape)

print("\n데이터 결측치")
print(master.isna().sum())