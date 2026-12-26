#!/usr/bin/env python3
"""chlorg: grams of chlorine granules to dose a pool."""
import sys


def calc(pool_m3, rise_ppm, strength_percent):
    """chlorg takes pool_m3, rise_ppm, strength_percent."""
    return round(pool_m3*rise_ppm/(strength_percent/100), 1)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("usage: chlorg.py pool_m3 rise_ppm strength_percent")
    chlorg_in = [float(x) for x in sys.argv[1:]]
    print(calc(*chlorg_in), "grams of granules")
