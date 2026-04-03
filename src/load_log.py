"""tiny helpers for loading the sample log into pm4py."""
from __future__ import annotations

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
SAMPLE = ROOT / "data" / "sample_p2p.csv"


def load_sample() -> pd.DataFrame:
    df = pd.read_csv(SAMPLE)
    df = df.rename(
        columns={
            "case_id": "case:concept:name",
            "activity": "concept:name",
            "timestamp": "time:timestamp",
            "resource": "org:resource",
        }
    )
    df["time:timestamp"] = pd.to_datetime(df["time:timestamp"])
    return df.sort_values(["case:concept:name", "time:timestamp"]).reset_index(drop=True)
