"""week2 — 분포·이상·결측.

구현 대상
---------
select_bandwidth : KDE 대역폭 선택 (Scott / Silverman)
kde              : 커널 밀도 추정
mad_outliers     : MAD 기반 이상 판정
missing_pattern  : 결측 패턴 집계
"""

from __future__ import annotations

import numpy as np
import pandas as pd


def select_bandwidth(x: np.ndarray, rule: str = "scott") -> float:
    """KDE 대역폭을 고른다.

    입력
    ----
    x    : 1차원 표본 (결측 제외)
    rule : "scott" 또는 "silverman"

    출력
    ----
    float — 대역폭
    """
    raise NotImplementedError


def kde(x: np.ndarray, grid: np.ndarray, bw: float | str = "scott") -> np.ndarray:
    """가우시안 커널 밀도를 grid 위에서 계산한다.

    입력
    ----
    x    : 1차원 표본
    grid : 밀도를 평가할 지점
    bw   : 대역폭 값, 또는 select_bandwidth 에 넘길 규칙 이름

    출력
    ----
    grid 와 같은 길이의 밀도값
    """
    raise NotImplementedError


def mad_outliers(x: np.ndarray, threshold: float = 3.5) -> np.ndarray:
    """MAD 기준으로 이상값을 표시한다.

    입력
    ----
    x         : 1차원 표본
    threshold : 중앙값에서 몇 배의 MAD 만큼 떨어지면 이상으로 볼지

    출력
    ----
    x 와 같은 길이의 bool 배열 (True = 이상)

    판정 기준
    --------
    MAD 가 0 이면 판정하지 않고 전부 False 로 둔다.
    """
    raise NotImplementedError


def missing_pattern(df: pd.DataFrame) -> pd.DataFrame:
    """결측이 어떤 조합으로 함께 나타나는지 집계한다.

    입력
    ----
    df : 행 = 시점, 열 = 변수

    출력
    ----
    DataFrame — 한 행이 하나의 결측 조합. 조합과 발생 횟수
    """
    raise NotImplementedError
