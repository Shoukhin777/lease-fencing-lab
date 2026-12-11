# lease-fencing-lab

Created and owned by Shoukhin.

Deterministic single-process laboratory for lease expiry, ownership transfer and fencing-token validation.

## Usage (Python 3.10+)

```sh
python -m unittest -v
python tool.py
```

This is an educational in-memory state machine, not a distributed consensus system or production command authorization service. Time is an explicit nondecreasing integer tick supplied by the test harness. A grant expires at its deadline; acquisition by a new owner increments the fencing epoch. Renewal and release require the exact live lease. The simulated receiver validates ownership and expiry at the moment of each write. There is no persistence, networking, thread safety or real clock. Do not use this as a production distributed lock.

Run tests: `python -m unittest -v`.

## License
MIT. See LICENSE.
