# week3 — 시간 구조. 직접 구현한 함수를 아래와 대조한다.
#
# acf                : statsmodels.tsa.stattools.acf (adjusted 인자 유무를 맞출 것) 와 비교.
# rolling_stats      : pandas.Series.rolling(...).mean()/std() 와 비교.
#                      std 의 ddof 기본값 차이에 주의.
# cusum_changepoints : 대조할 표준 함수 없음.
#                      평균이 한 번 점프하는 합성 데이터에서 알려진 시점을 찾는지 확인하고,
#                      ruptures(Pelt, Binseg) 결과와 자리수준에서 비교.
