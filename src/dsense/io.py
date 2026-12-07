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

from dataclasses import dataclass, field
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


# ---------------------------------------------------------------------------
# Phase 0 A2~A4 초안 — 노트북에서 만든 것을 옮겨 왔다 (A5)
# ---------------------------------------------------------------------------

def summarize(path: str | Path, n_lines: int = 5, *, sep: str | None = None) -> dict:
    """파일 하나의 크기·줄 수·앞 n줄 토큰 수를 dict로 돌려준다"""
    path = Path(path)
    with open(path, encoding="utf-8") as f:
        lines = f.readlines()
    tokens = [len(t.split(sep)) for t in lines[:n_lines]]
    answer = {"size": path.stat().st_size, "n_lines": len(lines), "tokens": tokens}
    return answer


def summarize_many(*paths, **kwargs):
    """여러 파일을 summarize 해서 {파일 이름: 요약} dict로 돌려준다. kwargs 는 summarize 로 넘긴다"""
    answer = {}
    for path in paths:
        answer[Path(path).name] = summarize(path, **kwargs)
    return answer


def load_all(paths: list[Path]) -> tuple[dict[str, list[float]], list[tuple[str, str]]]:
    """파일들을 숫자 리스트로 읽는다. 실패한 파일은 (이름, 예외 종류 이름)으로 따로 모은다"""
    ok = {}
    failed = []
    for p in paths:
        p = Path(p)
        try:
            tokens = p.read_text(encoding="utf-8").split()
            values = [float(t) for t in tokens]
            if not values:
                raise ValueError(f"숫자가 없다: {p.name}")
            ok[p.name] = values
        except (ValueError, OSError) as e:
            failed.append((p.name, type(e).__name__))
    return ok, failed


@dataclass
class DatasetMeta:
    """데이터 파일 하나의 메타정보"""

    name: str
    path: Path
    n_rows: int
    n_cols: int
    kind: str
    notes: list[str] = field(default_factory=list)

    @classmethod
    def from_path(cls, path):
        results = summarize(path)
        name = Path(path).stem
        n_rows = results["n_lines"]
        n_cols = results["tokens"][0]
        if name.endswith("_te"):
            kind = "test"
        else:
            kind = "train"
        return cls(name=name, path=path, n_rows=n_rows, n_cols=n_cols, kind=kind)

    def __post_init__(self):
        kind = self.kind
        if kind != "train" and kind != "test":
            raise ValueError

    @property
    def shape(self):
        n_cols = self.n_cols
        n_rows = self.n_rows
        return (n_rows, n_cols)
if __name__=="__main__":
    root = Path(__file__).resolve().parents[2]       # ① 저장소 루트 (/Users/jpj/data-sense)
    tep_dir = root / "data" / "raw" / "tep"          # ② TEP 파일이 있는 폴더
    for path in sorted(tep_dir.glob("*.dat")):       # ③ .dat 파일을 이름순으로 하나씩
        info = summarize(path)                       #    파일 하나 요약 → dict
        print(path.name, info["n_lines"], info["tokens"][0])   # 이름, 줄 수, 첫 줄 토큰 수
    