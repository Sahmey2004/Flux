from __future__ import annotations
from typing import Deque, Optional
from collections import deque

class MeanRevertSignal:
    def __init__(self, lookback: int = 50):
        self.q: Deque[float] = deque(maxlen=lookback)

    def update(self, value: float) -> Optional[float]:
        self.q.append(value)
        if len(self.q) < self.q.maxlen:
            return None
        avg = sum(self.q) / len(self.q)
        return -(value - avg)  # negative deviation -> buy, positive -> sell
