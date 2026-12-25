#!/usr/bin/env python3
"""hydral: litres of water to drink in a day."""
import sys
from math import ceil


def calc(a, b):
    """Arguments: weight_kg, exercise_minutes."""
    return round(a*0.033+b/30*0.35,1)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: hydral.py weight_kg exercise_minutes")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "litres")
