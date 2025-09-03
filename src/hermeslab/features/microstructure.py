from __future__ import annotations
from typing import Dict, Tuple, List
from ..core.book import OrderBook

def mid_spread_imbalance(ob: OrderBook, depth: int = 5):
    bids, asks = ob.snapshot()
    if not bids or not asks:
        return None, None, None, None
    best_bid, best_ask = bids[0][0], asks[0][0]
    mid = 0.5 * (best_bid + best_ask)
    spread = best_ask - best_bid
    bd = sum(s for _, s in bids[:depth])
    ad = sum(s for _, s in asks[:depth])
    imb = (bd - ad) / (bd + ad) if (bd + ad) > 0 else 0.0
    microprice = (best_ask * bd + best_bid * ad) / (bd + ad) if (bd + ad) > 0 else mid
    return mid, spread, imb, microprice
