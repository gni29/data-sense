# 변수 간 구조

| 분석법 | 위치 | 비고 |
|---|---|---|
| 상관 | pandas.DataFrame.corr(pearson, spearman, kendall) | |
| 부분상관 | pingouin.partial_corr | 잔차 상관으로 직접 구현 후 대조 |
| 교차상관 | statsmodels.tsa.stattools.ccf, scipy.signal.correlate + correlation_lags | |
| Granger | statsmodels.tsa.stattools.grangercausalitytests | 인과가 아닌 예측력 검정 |
| 다중공선성 | statsmodels.stats.outliers_influence.variance_inflation_factor | |
| PCA | numpy.linalg.svd, sklearn.decomposition.PCA | |
| 비선형 의존 | sklearn.feature_selection.mutual_info_regression | |
