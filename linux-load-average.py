#!/usr/bin/env python3
"""Normalize Linux load averages by available CPU count"""
import argparse
import math
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('cpus',type=int)
p.add_argument('load',type=float,nargs=3)
a = p.parse_args()
if a.cpus<1 or any(not math.isfinite(x) or x<0 for x in a.load):
    p.error('Expected positive CPU count and nonnegative finite averages')
for n,v in zip([1,5,15],a.load):
    print(f'{n}m {v/a.cpus:.2f} per CPU')
