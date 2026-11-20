"""week3 — 시간 구조.

구현 대상
---------
acf                : 자기상관 함수
rolling_stats      : 이동창 통계
cusum_changepoints : CUSUM 변화점
"""

from __future__ import annotations

import numpy as np
import pandas as pd


def acf(x: np.ndarray, nlags: int, demean: bool = True) -> np.ndarray:
    """자기상관을 lag 0..nlags 까지 계산한다.

    입력
    ----
    x      : 1차원 시계열 (결측 없음)
    nlags  : 최대 시차
    demean : 평균을 빼고 계산할지

    출력
    ----
    길이 nlags+1 배열. 0번 원소는 1
    """
    raise NotImplementedError


def rolling_stats(
    s: pd.Series, window: int, stats: tuple[str, ...] = ("mean", "std")
) -> pd.DataFrame:
    """이동창 통계를 한 표로 모은다.

    입력
    ----
    s      : 1개 변수의 시계열
    window : 창 길이 (관측 개수)
    stats  : 계산할 통계량 이름

    출력
    ----
    DataFrame — 인덱스는 s 와 같고, 열은 stats
    """
    raise NotImplementedError


def cusum_changepoints(x: np.ndarray, k: float, h: float) -> list[int]:
    """양방향 CUSUM 으로 변화 시점을 찾는다.

    입력
    ----
    x : 1차원 시계열
    k : 허용 폭 (표준편차 단위)
    h : 경보 한계 (표준편차 단위)

    출력
    ----
    변화점으로 판정된 인덱스 목록 (오름차순)

    판정 기준
    --------
    누적합이 h 를 넘은 시점을 변화점으로 보고, 그 시점에서 누적합을 0 으로 되돌린다.
    """
    raise NotImplementedError
