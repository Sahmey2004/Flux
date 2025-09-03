from __future__ import annotations
import random, csv, math, time

def generate(path: str, minutes: int = 5, seed: int = 7):
    random.seed(seed)
    ts = 0.0
    dt = 0.05  # 20 events/sec
    price = 100.0
    with open(path, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['ts','venue','side','price','size','type'])
        for _ in range(int(minutes*60/dt)):
            ts += dt
            # simple mean-reverting price with noise
            price += 0.02*(100 - price) + random.gauss(0, 0.05)
            side = 'B' if random.random() < 0.5 else 'A'
            size = int(max(1, random.gauss(50, 10)))
            etype = 'add'
            w.writerow([round(ts,3),'XNAS', 'B', round(price-0.01,3), size, 'add'])
            w.writerow([round(ts,3),'XNAS', 'A', round(price+0.01,3), size, 'add'])
