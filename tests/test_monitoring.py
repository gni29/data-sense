# week5 — 다변량 관리도. 직접 구현한 함수를 아래와 대조한다.
#
# hotelling_t2      : 대조할 표준 함수 없음.
#                     주성분을 전부 남기면 마할라노비스 거리 제곱과 같아야 한다
#                     (scipy.spatial.distance.mahalanobis 로 확인).
# t2_limit          : scipy.stats.f.ppf 로 만든 기대값과 비교.
# spe               : 주성분을 전부 남기면 0 에 수렴해야 한다.
#                     sklearn PCA 의 inverse_transform 잔차와 비교.
# spe_limit         : Jackson–Mudholkar 식을 손으로 계산한 값, chi2 근사와 비교.
# *_contributions   : 기여도 합 == 해당 시점의 통계량 인지 확인.
