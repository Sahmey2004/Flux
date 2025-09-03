from __future__ import annotations
from dataclasses import dataclass
from typing import Dict, Optional
from .book import OrderBook

@dataclass
class Fill:
    ts: float
    side: str   # 'B' (we buy) or 'S' (we sell)
    price: float
    size: int

@dataclass
class Position:
    qty: int = 0
    cash: float = 0.0

class ExecSim:
    def __init__(self, fee_bps: float = 1.0, slippage_bps: float = 2.0):
        self.fee = fee_bps / 1e4
        self.slip = slippage_bps / 1e4

    def take_liquidity(self, ts: float, side: str, size: int, ob: OrderBook) -> Optional[Fill]:
        # Simple taker: cross the spread at top-of-book with slippage and fee
        ba = ob.best_ask()
        bb = ob.best_bid()
        if not ba or not bb:
            return None
        if side == 'B':
            price = ba[0] * (1 + self.slip)
        else:
            price = bb[0] * (1 - self.slip)
        # fees taken as price adjustment for simplicity
        price *= (1 + self.fee) if side == 'B' else (1 - self.fee)
        return Fill(ts, side, price, size)

    def mark_to_market(self, pos: Position, mid: float) -> float:
        return pos.cash + pos.qty * mid
