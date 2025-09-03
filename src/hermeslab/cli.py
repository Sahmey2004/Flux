from __future__ import annotations
import typer, yaml, time
from pathlib import Path
from rich.console import Console
from .data.synth import generate
from .core.replay import multi_venue_replay
from .core.book import OrderBook
from .core.exec_sim import ExecSim, Position
from .core.tca import pnl_from_fills
from .features.microstructure import mid_spread_imbalance
from .signals.mean_revert import MeanRevertSignal
from .signals.trend_imbalance import TrendImbalanceSignal

app = typer.Typer(no_args_is_help=True)
console = Console()

@app.command()
def synth(minutes: int = typer.Option(5, help="Minutes of synthetic events"),
          out: str = typer.Option("data/synth.csv", help="Output CSV path")):
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    generate(out, minutes=minutes)
    console.print(f"[green]Wrote synthetic dataset[/] -> {out}")

@app.command()
def backtest(dataset: str = "data/synth.csv",
             config: str = "configs/run.yml",
             report: str = "reports/sample_report.md"):
    cfg = yaml.safe_load(Path(config).read_text())
    ob = OrderBook(levels=10)
    sim = ExecSim(fee_bps=cfg.get('fee_bps',1.0), slippage_bps=cfg.get('slippage_bps',2.0))
    lookback = cfg.get('lookback', 50)
    threshold = cfg.get('threshold', 0.7)
    horizon = cfg.get('horizon', 20)
    signal_name = cfg.get('signal', 'mean_revert')

    if signal_name == 'trend_imbalance':
        sig = TrendImbalanceSignal(lookback=lookback)
    else:
        sig = MeanRevertSignal(lookback=lookback)

    fills = []
    mids = []
    prices = []

    events = list(multi_venue_replay(dataset))
    for i, ev in enumerate(events):
        ob.update('B', ev['price']-0.01, 50)
        ob.update('A', ev['price']+0.01, 50)
        mid, spread, imb, micro = mid_spread_imbalance(ob)
        if mid is None:
            continue
        mids.append(mid)
        if signal_name == 'trend_imbalance':
            s = sig.update(imb)
        else:
            s = sig.update(micro)
        if s is None:
            continue
        # Simple policy
        if s > threshold:
            f = sim.take_liquidity(ev['ts'], 'B', 10, ob)
            if f: fills.append(f)
        elif s < -threshold:
            f = sim.take_liquidity(ev['ts'], 'S', 10, ob)
            if f: fills.append(f)

    pnl = pnl_from_fills(fills, mids)
    Path(report).parent.mkdir(parents=True, exist_ok=True)
    Path(report).write_text(f"""# Backtest Report
- Dataset: {dataset}
- Config: {config}
- Fills: {len(fills)}
- Final PnL (approx): {pnl:.2f}
""" )
    console.print(f"[cyan]Report[/] -> {report}  |  Fills: {len(fills)}  |  PnL≈ {pnl:.2f}")

if __name__ == "__main__":
    app()
