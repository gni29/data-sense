# week1 — 측정 구조. 직접 구현한 함수를 아래와 대조한다.
#
# run_lengths          : 대조할 라이브러리 없음.
#                        손으로 만든 짧은 배열(예: [1,1,2,2,2,3])의 구간 길이와 비교.
# update_interval      : pandas.Series.diff / pandas.infer_freq 로 만든 기대값과 비교.
# effective_resolution : numpy.unique + numpy.diff 로 직접 만든 기대값과 비교.
#                        눈금을 알고 만든 합성 데이터(예: 0.05 단위)로 역산 확인.
# time_gap_summary     : pandas.Index.duplicated, Series.diff().value_counts() 와 비교.
