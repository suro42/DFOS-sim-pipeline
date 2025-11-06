from __future__ import annotations

import numpy as np


def spatial_decorrelate(signal: np.ndarray, corr_len_pts: int) -> np.ndarray:
    if corr_len_pts <= 1:
        return signal
    kernel = np.exp(-np.arange(0, 5 * corr_len_pts) / corr_len_pts)
    kernel /= kernel.sum()
    return np.convolve(signal, kernel, mode="same")