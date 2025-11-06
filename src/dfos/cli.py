from pathlib import Path

import typer
import yaml

from .outputs.export import save_csv
from .outputs.viz import save_plot
from .processing.pipeline import process_trace
from .synth.signal import synthesize_trace

app = typer.Typer(add_completion=False)

@app.command()
def simulate(
    config: Path = typer.Option(..., exists=True, help="YAML config file"),
    out: Path = typer.Option(Path("data/processed/output.csv"), help="Output CSV path"),
):
    """Run end-to-end synthetic DFOS simulation."""
    cfg = yaml.safe_load(config.read_text())
    raw = synthesize_trace(cfg)
    proc = process_trace(raw, cfg)
    save_csv(proc, out)
    if cfg.get("output", {}).get("save_plot", False):
        save_plot(proc, out.with_suffix(".png"))

@app.command()
def demo(out: Path = typer.Option(Path("data/processed/demo.csv"))):
    """Minimal working demo without YAML config."""
    cfg = {
        "experiment": {
            "seed": 1,
            "length_m": 10.0,
            "spatial_resolution_m": 0.02,
            "gauge_length_m": 0.5,
            "routing": "linear",
        },
        "sensing": {"principle": "rayleigh", "df_depsilon_Hz_per_microstrain": 1.2},
        "loading": {"type": "static", "cases": [{"name": "point", "at_m": 5.0, 
                                                 "eps_micro": 100.0}]},
        "thermal": {"delta_T_C": 0.0},
        "noise": {"amplitude_std": 0.02, "phase_std": 0.01, "spatial_decorr_m": 0.2},
        "processing": {"denoise": "median", "median_kernel_pts": 3, "drift_remove": True},
        "output": {"save_csv": True, "save_plot": True},
    }
    raw = synthesize_trace(cfg)
    proc = process_trace(raw, cfg)
    save_csv(proc, out)
    save_plot(proc, out.with_suffix(".png"))

if __name__ == "__main__":
    app()