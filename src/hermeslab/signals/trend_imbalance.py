from __future__ import annotations
from typing import Deque, Optional
from collections import deque

class TrendImbalanceSignal:
    def __init__(self, lookback: int = 50):
        self.q: Deque[float] = deque(maxlen=lookback)

    def update(self, imb: float) -> Optional[float]:
        self.q.append(imb)
        if len(self.q) < self.q.maxlen:
            return None
        avg = sum(self.q) / len(self.q)
        return avg  # positive -> buy bias, negative -> sell bias
