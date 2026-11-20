"""week1 D1 — 로더.

구현 대상
---------
load_tep_dat      : TEP 원본 .dat 1개 → DataFrame
load_tep_rdata    : TEP 확장판 .RData 1개 → 이름별 DataFrame
load_flotation    : Flotation csv → DataFrame

공통 규약
---------
반환 DataFrame 은 1행 = 1 관측 시점, 1열 = 1 변수. 열 이름은 변수명.
시간 인덱스를 만들 수 있으면 DatetimeIndex, 없으면 RangeIndex 를 그대로 둔다.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd


def load_tep_dat(path: str | Path, transpose: bool | None = None) -> pd.DataFrame:
    """TEP 원본 .dat 파일 1개를 읽는다.

    입력
    ----
    path : .dat 파일 경로 (d00.dat, d01_te.dat 등)
    transpose : True 면 읽은 뒤 전치, False 면 그대로,
                None 이면 파일 모양을 보고 결정한다

    출력
    ----
    DataFrame — 행 = 관측 시점, 열 = 52개 변수(XMEAS 41 + XMV 11)

    판정 기준
    --------
    열 수가 52가 아니면 방향이 틀린 것으로 본다.
    """
    raise NotImplementedError


def load_tep_rdata(path: str | Path) -> dict[str, pd.DataFrame]:
    """TEP 확장판(Rieth 2017) .RData 파일 1개를 읽는다.

    pyreadr 가 필요하다 (선택 의존성 — `pip install -e ".[extra]"`).
    모듈 import 때가 아니라 이 함수 안에서 import 한다.

    입력
    ----
    path : .RData 파일 경로

    출력
    ----
    {R 객체 이름: DataFrame}
    """
    raise NotImplementedError


def load_flotation(path: str | Path) -> pd.DataFrame:
    """Flotation csv 를 읽는다.

    입력
    ----
    path : csv 파일 경로

    출력
    ----
    DataFrame — 시간 열은 DatetimeIndex 로, 나머지 열은 float

    판정 기준
    --------
    숫자 열이 object 로 남으면 소수점 구분자 해석이 틀린 것이다.
    """
    raise NotImplementedError
