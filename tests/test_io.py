# week1 D1 — 로더. 직접 구현한 함수를 아래와 대조한다.
#
# load_tep_dat   : 대조할 라이브러리 없음. 형태로 검증한다.
#                  - 열 수가 52 (XMEAS 41 + XMV 11)
#                  - 모든 열이 float (object 로 남으면 구분자 해석 실패)
#                  - 같은 파일을 transpose=True/False 로 읽어 한쪽만 52열인지
#                  - d00.dat 과 d00_te.dat 의 열 수가 같은지 (행 수는 다름)
# load_tep_rdata : pyreadr.read_r 결과(dict)와 키·shape 비교.
#                  pyreadr 는 선택 의존성이므로 미설치면 skip.
# load_flotation : pandas.read_csv 로 직접 읽은 결과와 shape·dtype 비교.
#                  - 시간 열이 DatetimeIndex 인지
#                  - 숫자 열에 object dtype 이 없는지
#                  - 행 수가 원본 csv 줄 수 - 1 인지
