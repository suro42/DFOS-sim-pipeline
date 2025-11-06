from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass
class StaticPointLoad:
    at_m: float
    eps_micro: float

@dataclass
class SineLoad:
    amplitude_microstrain: float
    frequency_hz: float
    phase_deg: float
    window_s: float

class Loading:
    @staticmethod
    def static_point(x: np.ndarray, load: StaticPointLoad) -> np.ndarray:
        # toy model: triangular distribution around point
        influence_len = max(0.5, 0.05 * (x[-1] - x[0]))
        return load.eps_micro * np.maximum(0, 1 - np.abs(x - load.at_m) / influence_len)

    @staticmethod
    def sine_time(t: np.ndarray, load: SineLoad) -> np.ndarray:
        return load.amplitude_microstrain * np.sin(2 * np.pi * load.frequency_hz * t 
                                                   + np.deg2rad(load.phase_deg))