# 측정 구조

| 분석법 | 위치 | 비고 |
|---|---|---|
| 시간 간격 분포 | pandas.Series.diff, value_counts | |
| 주기 추론 | pandas.infer_freq | 불규칙하면 None |
| 중복 시각 | pandas.Index.duplicated | |
| 연속 반복값 길이 | 전용 함수 없음 | shift → cumsum → groupby. 직접 구현 |
| 갱신 주기 추정 | 전용 함수 없음 | 값 변화 시점 간격 분포 |
| 양자화·유효 자릿수 | numpy.unique, numpy.diff | 정렬 고유값 최소 간격 |
