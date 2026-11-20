# 데이터 출처

저장소에 데이터 파일은 넣지 않는다(`.gitignore` 에서 `data/` 제외). 아래에서 직접 받아 둔다.

## 받는 곳

| 데이터 | 위치 | 비고 |
|---|---|---|
| TEP 원본 (Braatz) | GitHub 미러, IEEE DataPort | 22개 실행, 52개 변수. d00~d21.dat 학습, d00_te~d21_te.dat 테스트. d00.dat 행·열 방향 확인 필요 |
| TEP 확장판 (Rieth 2017) | Harvard Dataverse, DOI 10.7910/DVN/6C3JR1 | .RData, pyreadr.read_r로 로딩 |
| Flotation | Kaggle "Quality Prediction in a Mining Process" (OpenML 43311) | 일부 열 시간 단위 샘플링, 마지막 두 열은 실험실 품질값. 소수점 쉼표면 read_csv(decimal=',') |

## 어느 TEP 를 쓸 것인가 (week0 D1 에서 정한다)

| | Braatz 원본 | Rieth 2017 확장판 |
|---|---|---|
| 형식 | `.dat` (공백 구분 텍스트) | `.RData` |
| 분량 | 실행당 480~960행 | 실행당 500 시뮬레이션 × 더 긴 구간 |
| 추가 설치 | 없음 | `pip install -e ".[extra]"` (pyreadr) |
| 비고 | week1~5 전부 이것만으로 된다 | 표본이 필요하면 week5 에서 추가 |

기본은 **원본**이다. 확장판은 쓰기로 정한 뒤에 받는다.

## 둘 위치 (로더가 가정하는 경로)

```
data/
  raw/
    tep/
      d00.dat  d01.dat  ...  d21.dat          학습 (정상 d00 + 고장 21종)
      d00_te.dat  d01_te.dat  ...  d21_te.dat 테스트
      (확장판을 쓰면) TEP_FaultFree_Training.RData 등 .RData 파일
    flotation/
      MiningProcess_Flotation_Plant_Database.csv
  interim/                                     직접 만든 중간 산출물
```

`src/dsense/io.py` 의 로더는 **파일 1개 경로**를 받는다. 폴더를 통째로 넘기지 않는다.
파일명이 위와 다르면 경로만 바꿔 부르면 되고, 로더를 고칠 필요는 없다.

## 받은 뒤 확인할 것 (week1 D1)

- `d00.dat` 를 읽었을 때 열이 52개인가. 아니면 전치해야 한다.
- Flotation csv 의 숫자 열이 object 로 남지 않았는가. 남았으면 소수점 구분자 문제다.
- 파일 크기·행 수를 적어 둔다. 다음에 다시 받았을 때 같은 것인지 대조할 근거가 된다.
