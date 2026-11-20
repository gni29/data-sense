# week2 — 분포·이상·결측. 직접 구현한 함수를 아래와 대조한다.
#
# select_bandwidth : scipy.stats.gaussian_kde 의 factor (scott / silverman) 와 비교.
# kde              : scipy.stats.gaussian_kde 를 같은 grid 에서 평가한 값과 비교.
#                    sklearn.neighbors.KernelDensity(kernel='gaussian') 도 교차 확인.
# mad_outliers     : scipy.stats.median_abs_deviation(scale='normal') 로 만든 기대 마스크와 비교.
# missing_pattern  : pandas.isna().value_counts() 조합과 비교. missingno 는 그림만.
