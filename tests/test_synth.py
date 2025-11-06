from dfos.synth.signal import synthesize_trace


def test_synthesize_trace_basic():
    cfg = {
        "experiment": {"length_m": 1.0, "spatial_resolution_m": 0.5, "gauge_length_m": 0.5},
        "sensing": {"df_depsilon_Hz_per_microstrain": 1.0},
        "loading": {"type": "static", "cases": [{"name": "point", "at_m": 0.5,
                                                  "eps_micro": 100.0}]},
        "noise": {},
        "processing": {},
    }
    raw = synthesize_trace(cfg)
    assert set(raw.keys()) == {"x", "eps_micro", "df"}