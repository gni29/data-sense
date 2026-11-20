# 다변량 관리도

| 분석법 | 위치 | 비고 |
|---|---|---|
| Hotelling T² | 표준 함수 없음 | PCA 점수로 구현, 한계는 scipy.stats.f.ppf |
| SPE | 표준 함수 없음 | 재구성 잔차, 한계는 Jackson–Mudholkar 또는 chi2 근사 |
| 기여도 | 표준 함수 없음 | T²·SPE 변수별 분해 |
| 시간 정합 | pandas.merge_asof, resample | |
