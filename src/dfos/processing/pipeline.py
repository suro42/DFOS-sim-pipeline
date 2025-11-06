from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

import numpy as np


@dataclass
class ProcConfig:
    denoise: Literal["none", "median"] = "median"
    median_kernel_pts: int = 5
    drift_remove: bool = True

try:
    from scipy.signal import medfilt
except Exception:  # pragma: no cover
    medfilt = None


def process_trace(raw: dict, cfg: dict) -> dict:
    x = raw["x"]
    y = raw["df"].copy()
    pcfg = cfg.get("processing", {})

    if pcfg.get("denoise", "median") == "median" and medfilt is not None:
        k = int(pcfg.get("median_kernel_pts", 5))
        if k % 2 == 0:
            k += 1
        y = medfilt(y, kernel_size=k)

    if pcfg.get("drift_remove", True):
        # simple linear detrend
        p = np.polyfit(x, y, deg=1)
        y = y - np.polyval(p, x)

    return {"x": x, "df_proc": y, "eps_true": raw.get("eps_micro")}