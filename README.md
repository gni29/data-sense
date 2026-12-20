# data-sense

Python 근력 → 데이터 감각·분석 코드 작성 능력 → 제조·산업 AI FDE 스택을 순서대로 쌓는 개인 학습 프로젝트.
데이터는 TEP(재현 데이터)와 Flotation(실데이터). 작업 규칙은 `CLAUDE.md`.

분석 함수는 직접 구현한다. `src/dsense/` 의 함수는 시그니처와 입출력 명세만 있는 빈 스텁(`NotImplementedError`)이며,
구현하면서 하나씩 채운다.

## 전체 구성 (약 14주)

| 단계 | 기간 | 목표 | 코딩 도구 규칙 |
|---|---|---|---|
| Phase 0. Python 근력 | 2주 | 자주 쓰는 문법과 pandas·numpy 동작이 검색 없이 나오게 | 공식 문서만, AI 코드 생성 금지 |
| Phase 1. 데이터 감각 | 0주차 + 5주 | 데이터 특성 진단과 분석법 직접 구현 | 같음 |
| Phase 2. FDE 스택 | 6주 | dsense 툴킷을 배포 가능한 서비스와 에이전트로 확장 | AI 코딩 도구 허용, 생성 코드는 설명 가능해야 함 |

노트북은 `notebooks/phase0/weekA·B`, `notebooks/phase1/week0~5`, `notebooks/phase2/week1~6` 에 하루 하나씩 있다.

## 복습

배운 것은 한 번 보고 끝내지 않고, 뒤 일정에서 계속 다시 쓰며 익힌다.

- **외울 것 표**: 노트북마다 그날 쓰는 문법·라이브러리를 "하고 싶은 것 · 쓰는 것 · 형태 · 주의" 로 정리해 둔다. 설치된 버전에서 동작을 확인한 내용이다. 표 아래 셀에 직접 쳐 보며 외운다.
- **복습 카드 (간격 반복)**: 표의 각 행이 카드가 된다. 노트북마다 1·3·7·14·30일 전에 배운 카드가 두 장씩 나온다. 먼저 떠올려 쳐 보고, 답을 펼쳐 맞춰 본다. 틀린 카드는 마감 노트의 '틀린 카드'에 적고, "오늘 시작" 때 다시 낸다.
- **주간 재작성**: 매주 D5 에 그 주 D1~D4 미니 과제를 한 흐름으로 잇는 과제를 그 주 노트북을 보지 않고 푼다. 문제·데이터 로딩·결과 자리·확인 assert 는 노트북에 주어지고, 푸는 코드만 쓴다. 끝나면 "재작성 점검" 으로 원본과 비교한다. (매일 하던 재작성은 2026-12-19 에 없앴다 — 한 줄 문법은 복습 카드, 이어 쓰기는 주간 재작성과 "다시 쓰는 것" 이 맡는다.)
- **다시 쓰는 것**: 과제마다 앞에서 배운 도구를 일부러 다시 쓰게 짰다 (노트북의 "다시 쓰는 것" 줄). Phase 1 에는 pandas 로 한 것을 SQL 로도 해 보는 복습 항목이 있다.

## Phase 0. Python 근력 (2주)

노트북: `notebooks/phase0/weekA/`, `notebooks/phase0/weekB/`. 각 노트북 상단에 그날 주제와 미니 과제가 적혀 있다.
week B 는 pandas 로 한 것을 SQL(DuckDB)로도 한다 — Phase 2 의 PostgreSQL 로 이어진다.

### 하루 배분

| 블록 | 시간 | 내용 |
|---|---|---|
| 복습 | 10분 | 복습 카드 |
| 문법·동작 학습 | 60분 | 공식 문서·튜토리얼로 그날 주제 학습 |
| 미니 과제 | 140분 | TEP·Flotation 파일로 그날 주제 적용 |

D5 는 복습 10분 · 주간 재작성 60분 · 문법·동작 학습 50분 · 미니 과제 90분.

### 일정

| 주 | 일 | 주제 | 미니 과제 |
|---|---|---|---|
| A | D1 | 리스트·딕셔너리·셋, 컴프리헨션 | TEP 변수명 목록 생성, XMEAS/XMV 분류 |
| A | D2 | 함수, 인자(기본값, *args, **kwargs), 타입 힌트 | 파일 경로를 받아 요약 정보를 반환하는 함수 |
| A | D3 | 파일 입출력, pathlib, 예외 처리 | 폴더의 .dat 파일 전체 순회·로딩, 실패 기록 |
| A | D4 | 클래스 기초, dataclass | 데이터셋 메타정보 클래스 |
| A | D5 | 모듈·패키지 구조, import, pytest 기초 | 위 코드를 dsense/io.py 초안으로 정리, 테스트 3개 |
| B | D1 | numpy 인덱싱, 브로드캐스팅, axis 연산 | TEP 변수별 평균·표준편차를 반복문 없이 계산 |
| B | D2 | pandas 선택·필터(loc/iloc, 불리언 마스크) + SQL SELECT·WHERE + 정규식 기초 | Flotation 기간·조건 구간 추출 (pandas·SQL), 열 이름 패턴으로 고르기 |
| B | D3 | groupby, agg, merge + SQL GROUP BY·JOIN | Flotation 시간대별 집계, 품질값-센서값 결합 (pandas·SQL) |
| B | D4 | 시간 인덱스: resample, rolling, shift, diff + SQL date_trunc·윈도우 함수 | Flotation 1시간 리샘플링, 이동평균 (pandas·SQL) |
| B | D5 | matplotlib 기초(Figure·Axes, 서브플롯) | 여러 변수를 서브플롯으로 |

## Phase 1. 데이터 감각 (0주차 + 5주)

노트북: `notebooks/phase1/week0/` ~ `notebooks/phase1/week5/`. 각 노트북 상단에 그날 주제와 핵심 질문이 적혀 있다.

### 하루 배분

| 블록 | 시간 | 내용 |
|---|---|---|
| 복습 | 10분 | 복습 카드 |
| 원시 데이터 관찰 | 15분 | 가공 없이 값을 직접 보고 오늘 다룰 특성 확인 |
| 정의 확인 | 15분 | 구현할 통계량의 수식을 참고서에서 확인(분모 n/n−1, 평균 제거 여부 등) |
| 구현 + 합성 데이터 검증 | 110분 | 직접 구현 후 정답을 아는 합성 입력으로 검증(예: AR(1)의 ACF = φᵏ) |
| 실데이터 적용 | 30분 | TEP·Flotation 양쪽에 적용, 한쪽만 실패하면 일반화 보완 |
| 라이브러리 대조 | 30분 | cookbook의 라이브러리 함수와 비교, 차이 나면 정의 차이 해소 |

### 구현 원칙

- 함수는 TEP와 Flotation 양쪽에 그대로 돌아가게 일반화한다.
- `src/dsense/` 로 옮기는 기준: 합성 데이터 검증 통과 + 두 데이터 모두 실행 + 라이브러리 대조 일치. 대조 내용은 `tests/` 에 남긴다.
- 30분 이상 막히면 해당 라이브러리 함수의 소스 코드를 읽는다.
- 매주 D5: 복습 10분 · 주간 재작성 60분(이번 주 정리 15분 포함) · 입력 검증 원칙 15분 · 그 주 함수 리팩터링 80분 · 노트 없이 처음 보는 데이터(예: SECOM 일부)에 45분 안에 적용해 보기.

### 일정

- week0 (2일) — 변수 사전은 이미 채워져 있어(`data/interim/`) 옮겨 적지 않고 읽고 점검한다. D1 이 일찍 끝나면 같은 날 D2 로 넘어간다
  - D1 TEP 공정: Downs & Vogel(1993) 공정도에서 XMEAS·XMV 위치와 제어 관계, 변수 사전 읽기
  - D2 부유선광 공정: 역부유선광 원리, 변수별 측정 위치·방식(온라인/실험실), 변수 사전 읽기
- week1 측정 구조
  - D1 로딩·형식: 파일 구조가 예상과 같은가(행·열 방향, 소수점 구분자, 자료형)
  - D2 시간 인덱스: 해상도, 중복, 간격 불균일
  - D3 갱신 주기: 변수별로 값이 실제로 바뀌는 간격
  - D4 해상도·고착: 유효 자릿수, 연속 반복값 길이, 계단·보간 흔적
  - D5 정리·리팩터링
- week2 분포·이상·결측
  - D1 정상 구간 단변량 분포 형태
  - D2 다봉성 원인(운전 모드, 정지, 레짐)
  - D3 공정 이상 / 센서 고착 / 운전 정지 / 범위 이탈 구분
  - D4 결측·공백이 무작위인지, 특정 조건과 엮이는지
  - D5 정리·리팩터링
- week3 시간 구조
  - D1 ACF/PACF와 측정 주기·보간의 관계
  - D2 정상성: 이동창 평균·분산, ADF·KPSS
  - D3 레짐 전환·드리프트, 변화점
  - D4 집계(짧은 주기 → 시간 단위)가 구조를 어떻게 바꾸는가
  - D5 정리·리팩터링
- week4 변수 간 구조
  - D1 상관행렬과 공정도 대조
  - D2 시차 교차상관으로 체류시간 추정
  - D3 제어 루프가 만드는 상관 왜곡(제어변수 분산 축소, 조작변수가 변동 흡수)
  - D4 공선성, PCA 고윳값으로 본 유효 차원
  - D5 정리·리팩터링
- week5 이상·라벨
  - D1 TEP 고장별 영향 변수와 전파 순서
  - D2 탐지가 어려운 고장(3, 9, 15번)이 안 보이는 이유
  - D3 Flotation 품질값(% Silica Concentrate) 생성 방식과 입력 변수와의 시간 정합
  - D4 누수 점검(타깃과 동시 측정·파생 변수)
  - D5 최종 정리, 툴킷 리팩터링

### 직접 구현 대상

| 모듈 | 구현 대상 |
|---|---|
| `io.py` | TEP(.dat, .RData), Flotation(csv) 로더 |
| `measurement.py` | 연속 반복값 길이, 변수별 갱신 주기 추정, 유효 자릿수 추정, 시간 간격 요약 |
| `distribution.py` | KDE(대역폭 선택 포함), MAD 기반 이상 판정, 결측 패턴 집계 |
| `timeseries.py` | ACF, 이동창 통계, CUSUM 변화점 |
| `relations.py` | 회귀 잔차 기반 부분상관, 시차별 교차상관 스캔, SVD 기반 PCA |
| `monitoring.py` | Hotelling T², SPE, 각 관리한계, 변수별 기여도 |

## Phase 2. FDE 스택 (6주)

### 하루 배분

| 블록 | 시간 | 내용 |
|---|---|---|
| 학습 | 60분 | 그 주 기술의 공식 문서·튜토리얼 |
| 구현 | 120분 | dsense 위에 그 주 결과물 구현 |
| 점검 | 30분 | 생성·작성 코드 설명 정리, 동작 확인 |

### 일정

| 주 | 주제 | 핵심 학습 | 만들 것 |
|---|---|---|---|
| 1 | Linux·Git·개발 환경 | 셸, ssh, 프로세스·로그, launchd, Git 브랜치·PR, ruff, pytest, GitHub Actions | 맥미니 서버 운영, push 시 테스트 자동 실행 CI |
| 2 | 데이터 인프라 | PostgreSQL·TimescaleDB(Docker), SQL(윈도우 함수, time_bucket), SQLAlchemy | TEP·Flotation 적재 파이프라인과 조회 쿼리 |
| 3 | 서비스화 | FastAPI, pydantic, Docker Compose(API+DB), 로깅, 헬스체크 | 데이터를 받아 진단 결과를 돌려주는 dsense API |
| 4 | 산업 데이터 연동 | OPC UA(asyncua), 실시간 수집 구조, (선택) MQTT | TEP 재생 OPC UA 서버 → 수집기 → DB → 실시간 T²/SPE 감시 |
| 5 | LLM 기초 | API 호출, 구조화 출력, 임베딩, RAG, 로컬 LLM(Ollama, 폐쇄망 대응) | cookbook·참고 문서 대상 RAG 질의 |
| 6 | 에이전트·통합 | 도구 호출 에이전트, 평가셋, 데모 시나리오 | dsense 함수를 도구로 쓰는 데이터 품질 보고서 에이전트, 고객 브리핑 1장 |

### 일별 (제안)

노트북: `notebooks/phase2/week1/` ~ `week6/`. 각 주의 핵심 학습을 D1~D4 에 나눴다. 시작할 때 조정한다.

| 주 | D1 | D2 | D3 | D4 | D5 |
|---|---|---|---|---|---|
| 1 | 셸·ssh·프로세스·로그 | launchd 주기 작업 | Git 브랜치·커밋·PR | ruff·pytest → GitHub Actions CI | 정리 + 브리핑 |
| 2 | Docker 로 PostgreSQL·TimescaleDB | SQL 윈도우 함수 | hypertable·time_bucket | SQLAlchemy 적재 파이프라인 | 조회 쿼리 + 브리핑 |
| 3 | FastAPI 기초 | pydantic 입출력 검증 | dsense 진단 엔드포인트 | Compose(API+DB)·로깅·헬스체크 | 정리 + 브리핑 |
| 4 | OPC UA 개념, asyncua 예제 | TEP 재생 OPC UA 서버 | 수집기 → DB | 실시간 T²/SPE 감시 (선택 MQTT) | 정리 + 브리핑 |
| 5 | LLM API·구조화 출력 | 임베딩 | 문서 RAG | 로컬 LLM(Ollama), 폐쇄망 | 정리 + 브리핑 |
| 6 | 도구 호출 에이전트 | dsense 함수를 도구로 | 평가셋 | 품질 보고서 에이전트 + 데모 | 고객 브리핑 1장 + 최종 정리 |

- 매주 D5: 그 주 결과물을 고객에게 설명한다는 가정으로 5분 분량 설명 작성(`docs/briefings/`).
- Phase 2용 디렉터리(`service/`, `infra/`, `agent/` 등)는 Phase 2 시작 시점에 만든다. 지금은 만들지 않는다.

## cookbook

| 파일 | 내용 |
|---|---|
| `cookbook/00_data_sources.md` | 데이터 받는 방법과 둘 위치 |
| `cookbook/00_python_basics.md` | Phase 0 학습 자료 |
| `cookbook/01_measurement.md` | 측정 구조 분석법이 어느 라이브러리에 있는가 |
| `cookbook/02_distribution.md` | 분포·이상·결측 |
| `cookbook/03_timeseries.md` | 시간 구조 |
| `cookbook/04_relations.md` | 변수 간 구조 |
| `cookbook/05_monitoring.md` | 다변량 관리도 |
| `cookbook/06_fde_stack.md` | Phase 2 도구별 공식 문서 |
| `cookbook/references.md` | 참고 문헌 |

## drills

노트북 밖에서 따로 연습할 때 쓰는 자리 (선택). 날짜별 하위 폴더(`drills/YYYY-MM-DD/`). 주간 재작성은 D5 노트북 안에서 한다.

## notes

매주 D5 정리와 그날의 해석을 글로 남긴다. 코드는 `src/dsense/`, 과정은 `notebooks/`, 결론과
틀린 해석은 `notes/`. 파일은 날짜별 `notes/YYYY-MM-DD.md`. 자세한 건 `notes/README.md`.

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
