# 시간 구조

| 분석법 | 위치 | 비고 |
|---|---|---|
| ACF/PACF | statsmodels.tsa.stattools.acf, pacf / graphics.tsaplots.plot_acf, plot_pacf | |
| ADF/KPSS | statsmodels.tsa.stattools.adfuller, kpss | 귀무가설 반대, 함께 해석 |
| 이동창 통계 | pandas.Series.rolling | |
| 분해 | statsmodels.tsa.seasonal.STL | |
| 스펙트럼 | scipy.signal.periodogram, welch | |
| 변화점 | ruptures(Pelt, Binseg) | CUSUM은 직접 구현 |
