# 분포·이상·결측

| 분석법 | 위치 | 비고 |
|---|---|---|
| KDE | scipy.stats.gaussian_kde(bw_method), sklearn.neighbors.KernelDensity | Scott·Silverman 비교 |
| QQ plot | scipy.stats.probplot, statsmodels.api.qqplot | |
| 정규성 검정 | scipy.stats.shapiro, normaltest, anderson | 대표본에서는 거의 항상 기각 |
| MAD | scipy.stats.median_abs_deviation(scale='normal') | |
| 다봉성 | sklearn.mixture.GaussianMixture, .bic() | |
| 결측 패턴 | pandas.isna, missingno(matrix, heatmap) | |
