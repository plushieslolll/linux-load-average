# linux-load-average

Normalize Linux load averages by available CPU count.

Pass the logical CPU count followed by the first three numbers in /proc/loadavg. Linux load includes tasks in uninterruptible sleep. It is not CPU usage.

## Try it

Requires Python 3.10+ with no third-party packages. Run from the downloaded repository.

```sh
python3 linux-load-average.py 4 2.8 4.0 5.2
```

```text
1m 0.70 per CPU
5m 1.00 per CPU
15m 1.30 per CPU
```

## JSON Lines

Write load by time window as newline-delimited JSON for use in scripts. The default text output stays unchanged.

```sh
python3 linux-load-average.py --jsonl 4 2.8 4.0 5.2
```

First output record

```json
{"minutes": 1, "load": 2.8, "cpus": 4, "per_cpu": 0.7}
```

## Test

Run `python3 test_cli.py` to check the command line examples.
