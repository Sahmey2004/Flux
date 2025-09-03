# Flux— Reproducible Market Replay & Execution Lab

A research lab for **replayable**, **execution-aware** strategy experiments on (synthetic or public) limit order book data.

## Goals
- Reproducible runs via config + dataset fingerprinting
- Event-driven replay + latency/fees/slippage-aware backtests
- Microstructure features (spread, imbalance, microprice)
- Simple signals (mean-reversion, trend-imbalance)
- Observability via optional Prometheus metrics
- Optional C++ acceleration via pybind11 (stub provided)

## Tech Stack
Python • NumPy • Pandas • PyArrow • pytest • Docker • C++17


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
