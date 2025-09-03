from __future__ import annotations
import hashlib, json, pathlib

def fingerprint(paths):
    h = hashlib.sha256()
    for p in sorted(map(str, paths)):
        pth = pathlib.Path(p)
        if pth.is_file():
            h.update(pth.read_bytes())
        else:
            h.update(p.encode())
    return h.hexdigest()[:16]
