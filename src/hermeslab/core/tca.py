from __future__ import annotations
from typing import List, Dict

def pnl_from_fills(fills, mid_prices):
    # Very rough P&L calc: realized + unrealized at end
    pnl = 0.0
    qty = 0
    cash = 0.0
    for f in fills:
        sign = +1 if f.side == 'S' else -1  # sell brings cash in, buy uses cash
        cash += sign * f.price * f.size
        qty += +f.size if f.side == 'B' else -f.size
    if mid_prices:
        cash += qty * mid_prices[-1]
    return cash
