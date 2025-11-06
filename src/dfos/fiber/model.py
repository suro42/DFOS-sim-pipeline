from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass
class FiberModel:
    length_m: float
    spatial_resolution_m: float
    gauge_length_m: float
    routing: str = "linear"

    def positions(self) -> np.ndarray:
        n = int(self.length_m / self.spatial_resolution_m) + 1
        return np.linspace(0.0, self.length_m, n)