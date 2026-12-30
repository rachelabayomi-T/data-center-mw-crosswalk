"""Step 1. Download every source document and log where it came from.

Plain-language note: running this again gives you your own copy of each public
document, with a fingerprint (SHA-256) so anyone can tell if a file has changed.
EIA's website does not permit automated downloads; save its two files by hand.
"""
import datetime, hashlib, pathlib, sys, urllib.request
from sources import SOURCES, MANUAL
RAW = pathlib.Path(__file__).resolve().parent.parent / "data/raw"
RAW.mkdir(parents=True, exist_ok=True)
force = "--force" in sys.argv
lines, failed = [], []
for key, (fn, url, _) in SOURCES.items():
    if not fn: continue
    p = RAW / fn
    if key in MANUAL:
        if not p.exists(): print(f"SAVE BY HAND: open {url} in a browser and save it as data/raw/{fn}"); continue
    elif force or not p.exists():
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "data-center-mw-crosswalk/0.1 (research)"})
            p.write_bytes(urllib.request.urlopen(req, timeout=180).read())
        except Exception as e:
            failed.append((fn, str(e))); continue
    b = p.read_bytes()
    lines.append(f"{datetime.date.today()} | {fn} | {len(b)} bytes | sha256:{hashlib.sha256(b).hexdigest()} | {url}")
(RAW / "PROVENANCE.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"{len(lines)} files logged, {len(failed)} failed")
for f in failed: print("FAILED", *f)
