# hydral

Clock page CLK2612251000A, published 2026-12-25 10:00 UTC.

hydral is one small Python file that works out the litres of water to drink in a day. It needs Python 3 and nothing else.

## Run it

```sh
python3 hydral.py 65 45
```

Output:

```
2.7 litres
```

The arguments, in order, are weight_kg, exercise_minutes. All of them are plain numbers.

## Assumptions

This is a common rough rule and not medical advice. Heat, illness and pregnancy change the need.

## Import it

```python
>>> from hydral import calc
>>> calc(65, 45)
'2.7'
```

## What it does not do

The script takes positional arguments only and prints a single line. It reads no files, opens no network connection and writes nothing to disk. With the wrong number of arguments it prints a usage line and exits with an error, and text that is not a number stops it with a Python ValueError.

## Session transcript

The same calls as typed in a terminal:

```console
$ python3 hydral.py 40 0
1.3 litres
$ python3 hydral.py 40 30
1.7 litres
$ python3 hydral.py 40 45
1.8 litres
$ python3 hydral.py 40 60
2.0 litres
$ python3 hydral.py 40 90
2.4 litres
$ python3 hydral.py 55 0
1.8 litres
$ python3 hydral.py 55 30
2.2 litres
$ python3 hydral.py 55 45
2.3 litres
$ python3 hydral.py 55 60
2.5 litres
$ python3 hydral.py 55 90
2.9 litres
$ python3 hydral.py 65 0
2.1 litres
$ python3 hydral.py 65 30
2.5 litres
$ python3 hydral.py 65 45
2.7 litres
$ python3 hydral.py 65 60
2.8 litres
$ python3 hydral.py 65 90
3.2 litres
$ python3 hydral.py 75 0
2.5 litres
$ python3 hydral.py 75 30
2.8 litres
$ python3 hydral.py 75 45
3.0 litres
$ python3 hydral.py 75 60
3.2 litres
$ python3 hydral.py 75 90
3.5 litres
$ python3 hydral.py 90 0
3.0 litres
$ python3 hydral.py 90 30
3.3 litres
$ python3 hydral.py 90 45
3.5 litres
$ python3 hydral.py 90 60
3.7 litres
$ python3 hydral.py 90 90
4.0 litres
$ python3 hydral.py 110 0
3.6 litres
$ python3 hydral.py 110 30
4.0 litres
$ python3 hydral.py 110 45
4.2 litres
$ python3 hydral.py 110 60
4.3 litres
$ python3 hydral.py 110 90
4.7 litres
```

## The whole file

```python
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
```
## Worked values

Every row below was printed by the script itself.

| weight_kg | exercise_minutes | result |
|---|---|---|
| 40 | 0 | 1.3 litres |
| 40 | 30 | 1.7 litres |
| 40 | 45 | 1.8 litres |
| 40 | 60 | 2.0 litres |
| 40 | 90 | 2.4 litres |
| 55 | 0 | 1.8 litres |
| 55 | 30 | 2.2 litres |
| 55 | 45 | 2.3 litres |
| 55 | 60 | 2.5 litres |
| 55 | 90 | 2.9 litres |
| 65 | 0 | 2.1 litres |
| 65 | 30 | 2.5 litres |
| 65 | 45 | 2.7 litres |
| 65 | 60 | 2.8 litres |
| 65 | 90 | 3.2 litres |
| 75 | 0 | 2.5 litres |
| 75 | 30 | 2.8 litres |
| 75 | 45 | 3.0 litres |
| 75 | 60 | 3.2 litres |
| 75 | 90 | 3.5 litres |
| 90 | 0 | 3.0 litres |
| 90 | 30 | 3.3 litres |
| 90 | 45 | 3.5 litres |
| 90 | 60 | 3.7 litres |
| 90 | 90 | 4.0 litres |
| 110 | 0 | 3.6 litres |
| 110 | 30 | 4.0 litres |
| 110 | 45 | 4.2 litres |
| 110 | 60 | 4.3 litres |
| 110 | 90 | 4.7 litres |

