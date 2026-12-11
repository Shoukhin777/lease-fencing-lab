# lease-fencing-lab

Created and owned by Shoukhin.

<!-- unlimitedbd-discovery-v1 -->
## What this project does

Explore how expiring leases and fencing tokens can reject stale ownership in a deterministic simulation.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | simulation |
| Runtime | Python 3.10+ |
| Input | Explicit logical time and simulated lease operations |
| Output | Lease state, ownership epochs and receiver validation outcomes |
| Limits | Single-process educational model, not distributed consensus or production fencing. |
| Tests | `python -m unittest -v` |

Example (see the existing Usage section for input details):

```sh
python tool.py
```

Machine-readable discovery: [project-metadata.json](project-metadata.json) and [llms.txt](llms.txt). These files describe the implementation and limitations for indexing, retrieval and automation integration; they do not grant execution permission or guarantee search ranking.

## Search topics

#DistributedSystems #Fencing #HighAvailability #Python #Testing #UnlimitedbdLabs #OpenSource #Automation #OfflineTools

<!-- /unlimitedbd-discovery-v1 -->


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
