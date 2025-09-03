from __future__ import annotations
import csv
from typing import Dict, Iterator, Tuple

def read_events_csv(path: str) -> Iterator[Dict]:
    with open(path, 'r', newline='') as f:
        r = csv.DictReader(f)
        for row in r:
            row['ts'] = float(row['ts'])
            row['price'] = float(row['price'])
            row['size'] = int(row['size'])
            yield row

def multi_venue_replay(path: str):
    # For CSV demo we assume it's already time-sorted.
    yield from read_events_csv(path)
