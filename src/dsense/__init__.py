"""data-sense 툴킷.

주차별로 직접 구현한 분석 함수를 모듈별로 누적한다.
노트북에서 검증이 끝난 함수만 여기로 옮긴다.

모듈
----
io           : TEP(.dat/.RData), Flotation(csv) 로더
measurement  : 측정 구조 (연속 반복값, 갱신 주기, 유효 자릿수, 시간 간격)
distribution : 분포·이상·결측 (KDE, MAD, 결측 패턴)
timeseries   : 시간 구조 (ACF, 이동창 통계, CUSUM 변화점)
relations    : 변수 간 구조 (부분상관, 시차 교차상관, SVD PCA)
monitoring   : 다변량 관리도 (T², SPE, 관리한계, 기여도)
"""

__version__ = "0.1.0"
