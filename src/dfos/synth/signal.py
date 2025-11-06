from __future__ import annotations

import numpy as np

from ..fiber.model import FiberModel
from ..loading.scenarios import Loading
from ..sensing.physics import RayleighParams, SensingPhysics

rng = np.random.default_rng()

def synthesize_trace(cfg: dict) -> dict:
    exp = cfg["experiment"]
    fib = FiberModel(
        length_m=exp["length_m"],
        spatial_resolution_m=exp["spatial_resolution_m"],
        gauge_length_m=exp["gauge_length_m"],
        routing=exp.get("routing", "linear"),
    )
    x = fib.positions()

    # Strain field (simple static or dynamic toy cases)
    loading = cfg.get("loading", {"type": "static"})
    if loading["type"] == "static":
        case = loading.get("cases", [{"name": "point", "at_m": x.mean(), "eps_micro": 100.0}])[0]
        eps = Loading.static_point(x, type("L", (), case))
    else:
        # fallback: zero field for brevity; extend to time domain later
        eps = np.zeros_like(x)

    # Map to optical frequency shift (Rayleigh)
    sens = cfg.get("sensing", {})
    rp = RayleighParams(sens.get("df_depsilon_Hz_per_microstrain", 1.2))
    df = SensingPhysics.rayleigh_shift(eps, rp)

    # Add noise
    noise_cfg = cfg.get("noise", {})
    amp_std = float(noise_cfg.get("amplitude_std", 0.02))
    phase_std = float(noise_cfg.get("phase_std", 0.01))
    df_noisy = df + rng.normal(0.0, amp_std, size=df.shape)
    df_noisy += np.gradient(rng.normal(0.0, phase_std, size=df.shape))

    return {"x": x, "eps_micro": eps, "df": df_noisy}