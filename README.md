# data-sense

TEP(재현 데이터)와 Flotation(실데이터)으로 5주간 데이터 감각과 분석 코드 작성 능력을 기르는 개인 학습 프로젝트.

분석 함수는 직접 구현한다. `src/dsense/` 의 함수는 시그니처와 입출력 명세만 있는 빈 스텁(`NotImplementedError`)이며,
구현하면서 하나씩 채운다.

## 하루 배분 (약 3.5시간, 주 5일)

| 블록 | 시간 | 내용 |
|---|---|---|
| 원시 데이터 관찰 | 30분 | 가공 없이 값을 직접 보고 오늘 다룰 특성 확인 |
| 구현 | 120분 | 그날의 분석법을 함수로 직접 작성 |
| 대조·해석 | 60분 | 라이브러리 결과와 비교, 두 데이터에 적용해 해석 |

## 구현 원칙

- 함수는 TEP와 Flotation 양쪽에 그대로 돌아가게 일반화한다.
- 핵심 통계량은 직접 구현 → 라이브러리 결과와 일치 확인(`tests/`) → 이후 라이브러리 사용.
- 노트북에서 검증된 함수는 `src/dsense/` 로 옮겨 누적한다.
- 매주 D5는 그 주 함수 정리·리팩터링(중복 제거, 인자 일반화, 입력 검증).

## 주차별 일정

각 노트북 상단에 해당 줄의 주제와 핵심 질문이 적혀 있다.

### week0 — 공정 이해
- D1 TEP 공정: Downs & Vogel(1993) 공정도에서 XMEAS·XMV 위치와 제어 관계 파악, 변수 사전 작성
- D2 부유선광 공정: 역부유선광 원리, 변수별 측정 위치와 방식(온라인/실험실), 변수 사전 작성

### week1 — 측정 구조
- D1 로딩·형식: 파일 구조가 예상과 같은가 (행·열 방향, 소수점 구분자, 자료형)
- D2 시간 인덱스: 해상도, 중복, 간격 불균일
- D3 갱신 주기: 변수별로 값이 실제로 바뀌는 간격
- D4 해상도·고착: 유효 자릿수, 연속 반복값 길이, 계단·보간 흔적
- D5 정리·리팩터링

### week2 — 분포·이상·결측
- D1 정상 구간 단변량 분포 형태
- D2 다봉성 원인 (운전 모드, 정지, 레짐)
- D3 공정 이상 / 센서 고착 / 운전 정지 / 범위 이탈 구분
- D4 결측·공백 구간이 무작위인지, 특정 조건과 엮이는지
- D5 정리·리팩터링

### week3 — 시간 구조
- D1 ACF/PACF와 측정 주기·보간의 관계
- D2 정상성: 이동창 평균·분산, ADF·KPSS
- D3 레짐 전환·드리프트, 변화점
- D4 집계(짧은 주기 → 시간 단위)가 구조를 어떻게 바꾸는가
- D5 정리·리팩터링

### week4 — 변수 간 구조
- D1 상관행렬과 공정도 대조
- D2 시차 교차상관으로 체류시간 추정
- D3 제어 루프가 만드는 상관 왜곡 (제어변수 분산 축소, 조작변수가 변동 흡수)
- D4 공선성, PCA 고윳값으로 본 유효 차원
- D5 정리·리팩터링

### week5 — 이상·라벨
- D1 TEP 고장별 영향 변수와 전파 순서
- D2 탐지가 어려운 고장(3, 9, 15번)이 안 보이는 이유
- D3 Flotation 품질값(% Silica Concentrate) 생성 방식과 입력 변수와의 시간 정합
- D4 누수 점검 (타깃과 동시 측정·파생 변수)
- D5 최종 정리, 툴킷 리팩터링

## 직접 구현 대상

| 모듈 | 구현 대상 |
|---|---|
| `io.py` | TEP(.dat, .RData), Flotation(csv) 로더 |
| `measurement.py` | 연속 반복값 길이, 변수별 갱신 주기 추정, 유효 자릿수 추정, 시간 간격 요약 |
| `distribution.py` | KDE(대역폭 선택 포함), MAD 기반 이상 판정, 결측 패턴 집계 |
| `timeseries.py` | ACF, 이동창 통계, CUSUM 변화점 |
| `relations.py` | 회귀 잔차 기반 부분상관, 시차별 교차상관 스캔, SVD 기반 PCA |
| `monitoring.py` | Hotelling T², SPE, 각 관리한계, 변수별 기여도 |

## cookbook

| 파일 | 내용 |
|---|---|
| `cookbook/00_data_sources.md` | 데이터 받는 방법과 둘 위치 |
| `cookbook/01_measurement.md` | 측정 구조 분석법이 어느 라이브러리에 있는가 |
| `cookbook/02_distribution.md` | 분포·이상·결측 |
| `cookbook/03_timeseries.md` | 시간 구조 |
| `cookbook/04_relations.md` | 변수 간 구조 |
| `cookbook/05_monitoring.md` | 다변량 관리도 |
| `cookbook/references.md` | 참고 문헌 |

## notes

매주 D5 정리와 그날의 해석을 글로 남긴다. 코드는 `src/dsense/`, 과정은 `notebooks/`, 결론과
틀린 해석은 `notes/`. 자세한 건 `notes/README.md`.

## 환경

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
python -c "import dsense"
```

주피터 커널은 `data-sense` 로 등록돼 있다. 다시 만들어야 하면:

```bash
python -m ipykernel install --user --name data-sense --display-name "data-sense"
```

### 선택 설치

`pyreadr`(TEP 확장판 .RData)와 `pingouin`(week4 D1 부분상관 대조)은 따로 뺐다.
설치가 깨지기 쉽고 쓰는 곳이 좁아서, 필요해질 때 받는다.

```bash
pip install -e ".[dev,extra]"
```

- `pyreadr` — TEP 확장판(Rieth 2017)을 쓰기로 정했을 때만. Braatz 원본 `.dat` 만 쓰면 필요 없다.
- `pingouin` — `partial_corr` 대조 1곳. 없으면 그 테스트만 skip 한다.

## 데이터

저장소에 데이터는 넣지 않는다(`.gitignore` 에서 `data/` 제외). 받는 방법은 `cookbook/00_data_sources.md`.
