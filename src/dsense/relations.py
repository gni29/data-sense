"""week4 — 변수 간 구조.

구현 대상
---------
partial_corr : 회귀 잔차 기반 부분상관
lagged_xcorr : 시차별 교차상관 스캔
pca_svd      : SVD 기반 PCA
"""

from __future__ import annotations

from typing import NamedTuple

import numpy as np
import pandas as pd


class PCAResult(NamedTuple):
    """pca_svd 반환값.

    scores       : (n, k) 주성분 점수
    loadings     : (p, k) 적재
    eigenvalues  : 길이 k, 성분별 분산
    explained    : 길이 k, 설명 분산 비율
    mean         : 길이 p, 중심화에 쓴 평균
    scale        : 길이 p, 스케일링에 쓴 값 (스케일링 안 했으면 1)
    """

    scores: np.ndarray
    loadings: np.ndarray
    eigenvalues: np.ndarray
    explained: np.ndarray
    mean: np.ndarray
    scale: np.ndarray


def partial_corr(df: pd.DataFrame, x: str, y: str, covars: list[str]) -> float:
    """covars 를 통제한 x·y 의 부분상관.

    입력
    ----
    df     : 행 = 시점, 열 = 변수
    x, y   : 상관을 볼 두 변수명
    covars : 통제할 변수명 목록

    출력
    ----
    float — 부분상관계수. 계산 불가면 NaN
    """
    raise NotImplementedError


def lagged_xcorr(
    x: pd.Series, y: pd.Series, max_lag: int, standardize: bool = True
) -> pd.DataFrame:
    """시차를 바꿔 가며 두 변수의 상관을 훑는다.

    입력
    ----
    x, y        : 같은 시간 인덱스의 두 시계열
    max_lag     : 음·양 양쪽으로 볼 최대 시차
    standardize : 각 시계열을 표준화할지

    출력
    ----
    DataFrame — 열: lag, corr, n. lag 가 양수면 y 가 x 보다 뒤따름
    """
    raise NotImplementedError


def pca_svd(
    X: np.ndarray, n_components: int | None = None, scale: bool = True
) -> PCAResult:
    """SVD 로 주성분을 구한다.

    입력
    ----
    X            : (n, p) 행렬, 결측 없음
    n_components : 남길 성분 수. None 이면 min(n, p)
    scale        : 열별 표준편차로 나눌지

    출력
    ----
    PCAResult
    """
    raise NotImplementedError
