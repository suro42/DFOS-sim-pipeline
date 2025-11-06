from __future__ import annotations

from dataclasses import dataclass


@dataclass
class RayleighParams:
    df_depsilon_Hz_per_microstrain: float = 1.2

@dataclass
class BrillouinParams:
    df_depsilon_MHz_per_microstrain: float = 0.05

class SensingPhysics:
    """Strain–frequency shift relations."""

    @staticmethod
    def rayleigh_shift(eps_micro: float, p: RayleighParams) -> float:
        return eps_micro * p.df_depsilon_Hz_per_microstrain

    @staticmethod
    def brillouin_shift(eps_micro: float, p: BrillouinParams) -> float:
        return eps_micro * p.df_depsilon_MHz_per_microstrain * 1e6