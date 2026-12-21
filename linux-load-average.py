#!/usr/bin/env python3
"""Normalize Linux load averages by available CPU count"""
import json
import argparse
import math
import sys
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('cpus',type=int)
p.add_argument('load', type=float, nargs='*',
               help='Three averages, or omit to read /proc/loadavg from stdin')
p.add_argument('--jsonl', action='store_true', help='Write one JSON object per result')
a = p.parse_args()
if not a.load:
    try:
        a.load = [float(x) for x in sys.stdin.readline().split()[:3]]
    except ValueError:
        p.error('Invalid /proc/loadavg snapshot')
if len(a.load) != 3:
    p.error('Expected three load averages')
if a.cpus<1 or any(not math.isfinite(x) or x<0 for x in a.load):
    p.error('Expected positive CPU count and nonnegative finite averages')
for n,v in zip([1,5,15],a.load):
    if a.jsonl:
        print(json.dumps({
            'minutes': n,
            'load': v,
            'cpus': a.cpus,
            'per_cpu': v/a.cpus,
        }, allow_nan=False))
    else:
        print(f'{n}m {v/a.cpus:.2f} per CPU')
