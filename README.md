# DFOS Simulation & Signal‑Processing Pipeline

### Install
```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
pip install -e .[dev]
```

### Quick start
```bash
dfos demo --out data/processed/demo.csv
# or
 dfos simulate --config configs/demo_rayleigh.yaml --out data/processed/run1.csv
```

### Branch Mapping
- Sensing Physics → `src/dfos/sensing/physics.py`
- Fiber Model → `src/dfos/fiber/model.py`
- Loading Scenarios → `src/dfos/loading/scenarios.py`
- Signal Synthesis → `src/dfos/synth/signal.py`
- Noise Model → `src/dfos/noise/model.py`
- Processing Pipeline → `src/dfos/processing/pipeline.py`
- Outputs → `src/dfos/outputs/*`
- Extensions → `src/dfos/extensions/*`