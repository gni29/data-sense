# 데이터 출처

저장소에 데이터 파일은 넣지 않는다. 아래에서 직접 받아 `data/raw/` 아래에 둔다.

| 데이터 | 위치 | 비고 |
|---|---|---|
| TEP 원본 (Braatz) | GitHub 미러, IEEE DataPort | 22개 실행, 52개 변수. d00~d21.dat 학습, d00_te~d21_te.dat 테스트. d00.dat 행·열 방향 확인 필요 |
| TEP 확장판 (Rieth 2017) | Harvard Dataverse, DOI 10.7910/DVN/6C3JR1 | .RData, pyreadr.read_r로 로딩 |
| Flotation | Kaggle "Quality Prediction in a Mining Process" (OpenML 43311) | 일부 열 시간 단위 샘플링, 마지막 두 열은 실험실 품질값. 소수점 쉼표면 read_csv(decimal=',') |

## 둘 위치

```
data/raw/tep/         d00.dat, d00_te.dat, ... d21_te.dat  (또는 .RData)
data/raw/flotation/   csv 1개
data/interim/         가공 중간 산출물 (직접 만든 것)
```
