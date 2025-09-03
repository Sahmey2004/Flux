from __future__ import annotations
try:
    from prometheus_client import Counter, Histogram  # type: ignore
except Exception:
    class _N:
        def __call__(self, *a, **k): return self
        def labels(self, *a, **k): return self
        def observe(self, *a, **k): pass
        def inc(self, *a, **k): pass
    Counter = Histogram = _N()

events_counter = Counter('hermes_events_total', 'Total events replayed')
latency_hist = Histogram('hermes_step_ms', 'Step latency (ms)')
