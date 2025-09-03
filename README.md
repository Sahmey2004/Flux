# Hermes — Reproducible Market Replay & Execution Lab

A research lab for **replayable**, **execution-aware** strategy experiments on (synthetic or public) limit order book data.

## Goals
- Reproducible runs via config + dataset fingerprinting
- Event-driven replay + latency/fees/slippage-aware backtests
- Microstructure features (spread, imbalance, microprice)
- Simple signals (mean-reversion, trend-imbalance)
- Observability via optional Prometheus metrics
- Optional C++ acceleration via pybind11 (stub provided)

## Tech Stack
Python 3.11 • NumPy • Pandas • PyArrow/Parquet • Typer (CLI) • pytest • Prometheus (optional) • Docker (optional) • C++17 (pybind11, optional)

## Quickstart
```bash
python -m venv .venv && source .venv/bin/activate
pip install -e .
python -m hermeslab.cli synth --minutes 10 --out data/synth.csv
python -m hermeslab.cli backtest --dataset data/synth.csv --config configs/run.yml --report reports/sample_report.md
```

## Structure
```
hermes-lab/
  src/hermeslab/
    core/        # replay, order book, execution sim, TCA
    features/    # microstructure features
    signals/     # toy strategies
    infra/       # metrics + provenance
    data/        # synthetic generator
    cpp/         # (optional) pybind11 accelerators (stub)
  configs/       # dataset + run configs
  reports/       # generated reports
  tests/         # unit tests
```

## Notes
- The C++ extension is optional; pure-Python path works.
- Prometheus is optional; metrics fall back to no-ops if not installed.
- Use this as a **resume project** and expand as you learn.
