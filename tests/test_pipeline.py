from dfos.processing.pipeline import process_trace


def test_process_trace_no_crash():
    raw = {"x": [0.0, 0.5, 1.0], "df": [0.0, 1.0, 0.0]}
    cfg = {"processing": {"denoise": "none", "drift_remove": False}}
    out = process_trace(raw, cfg)
    assert set(out.keys()) >= {"x", "df_proc"}