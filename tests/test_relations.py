# week4 — 변수 간 구조. 직접 구현한 함수를 아래와 대조한다.
#
# partial_corr : pingouin.partial_corr 의 r 값과 비교.
# lagged_xcorr : statsmodels.tsa.stattools.ccf,
#                scipy.signal.correlate + correlation_lags 와 비교 (lag 부호 방향 확인).
# pca_svd      : sklearn.decomposition.PCA 의 explained_variance_,
#                explained_variance_ratio_, components_ 와 비교 (부호는 뒤집힐 수 있음).
