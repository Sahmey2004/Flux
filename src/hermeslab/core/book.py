from __future__ import annotations
from dataclasses import dataclass, field
from typing import Dict, List, Tuple, Optional
import bisect

@dataclass
class OrderBook:
    levels: int = 10
    bids: Dict[float, int] = field(default_factory=dict)  # price -> size
    asks: Dict[float, int] = field(default_factory=dict)

    def update(self, side: str, price: float, size: int):
        book = self.bids if side == 'B' else self.asks
        if size <= 0:
            book.pop(price, None)
        else:
            book[price] = book.get(price, 0) + size
            if book[price] <= 0:
                del book[price]

    def best_bid(self) -> Optional[Tuple[float, int]]:
        if not self.bids: return None
        p = max(self.bids)
        return p, self.bids[p]

    def best_ask(self) -> Optional[Tuple[float, int]]:
        if not self.asks: return None
        p = min(self.asks)
        return p, self.asks[p]

    def snapshot(self):
        bids_sorted = sorted(self.bids.items(), key=lambda x: x[0], reverse=True)[:self.levels]
        asks_sorted = sorted(self.asks.items(), key=lambda x: x[0])[:self.levels]
        return bids_sorted, asks_sorted
