from __future__ import annotations

from pathlib import Path

import pandas as pd


def save_csv(proc: dict, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    df = pd.DataFrame({
        "x_m": proc["x"],
        "df_proc": proc["df_proc"],
        "eps_true": proc.get("eps_true"),
    })
    df.to_csv(path, index=False)