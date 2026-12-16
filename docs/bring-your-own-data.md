# Bring your own data

> This stood on the [front page](../README.md) until December 2026. It is kept word for word, and only its links were adapted.

One script. Give it any series of measurements over time — a redox reporter, a heart-rate recording, market ticks, queue latency. It returns the local return rate, the distance to the nearest boundary, and an interval on each, computed from fluctuations on the side that can still return.

```sh
pip install -e "toolkit[test]"
pytest toolkit/tests -q
```

The identities are in [`toolkit/`](../toolkit/README.md), with their premises stated at the API: [record operations](../toolkit/RECORDS.md), [hormesis models](../toolkit/HORMESIS.md). *A single-command `probe_window` entry point is in development.*

If it tells you something your field already knows, that is the floor. If it tells you something your field does not, this repository wants to hear which.
