# chlorg

Clock page CLK2612260830A, published 2026-12-26 08:30 UTC.

Small inflatable pools are the easiest to overdose because a spoonful is already plenty.

`chlorg` answers one question from the command line: the grams of chlorine granules to dose a pool. Python 3 is the only requirement.

## Errors

Run offline, run anywhere: `chlorg` keeps no state. Only the count of arguments is checked before conversion, so odd values give odd answers.

## Worked values

Common cases, all generated with `chlorg`, holding strength_percent at 65.

| pool_m3 | rise_ppm | chlorg says |
|---|---|---|
| 5 | 0.5 | 3.8 grams of granules |
| 5 | 1 | 7.7 grams of granules |
| 5 | 2 | 15.4 grams of granules |
| 5 | 3 | 23.1 grams of granules |
| 5 | 5 | 38.5 grams of granules |
| 12 | 0.5 | 9.2 grams of granules |
| 12 | 1 | 18.5 grams of granules |
| 12 | 2 | 36.9 grams of granules |
| 12 | 3 | 55.4 grams of granules |
| 12 | 5 | 92.3 grams of granules |
| 30 | 0.5 | 23.1 grams of granules |
| 30 | 1 | 46.2 grams of granules |
| 30 | 2 | 92.3 grams of granules |
| 30 | 3 | 138.5 grams of granules |
| 30 | 5 | 230.8 grams of granules |
| 45 | 0.5 | 34.6 grams of granules |
| 45 | 1 | 69.2 grams of granules |
| 45 | 2 | 138.5 grams of granules |
| 45 | 3 | 207.7 grams of granules |
| 45 | 5 | 346.2 grams of granules |
| 60 | 0.5 | 46.2 grams of granules |
| 60 | 1 | 92.3 grams of granules |
| 60 | 2 | 184.6 grams of granules |
| 60 | 3 | 276.9 grams of granules |
| 60 | 5 | 461.5 grams of granules |

## Run it

For example, `chlorg` can be called so:

```sh
python3 chlorg.py 30 2 65
```

`chlorg` prints:

```
92.3 grams of granules
```

Supply pool_m3, rise_ppm, strength_percent as bare numbers, units left off.

## Source

All of `chlorg.py`, ready to copy:

```python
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
```
## From Python

`calc` in `chlorg.py` returns the bare number, so other code can use it:

```python
>>> from chlorg import calc
>>> calc(30.0, 2.0, 65.0)
92.3
```

## About the numbers

One part per million is one gram in a cubic metre. Test the water first, add in stages and obey the label on the tub.

## Terminal session

Raw command line history for `chlorg`.

```console
$ python3 chlorg.py 5 0.5 65
3.8 grams of granules
$ python3 chlorg.py 5 1 65
7.7 grams of granules
$ python3 chlorg.py 5 2 65
15.4 grams of granules
$ python3 chlorg.py 5 3 65
23.1 grams of granules
$ python3 chlorg.py 5 5 65
38.5 grams of granules
$ python3 chlorg.py 12 0.5 65
9.2 grams of granules
$ python3 chlorg.py 12 1 65
18.5 grams of granules
$ python3 chlorg.py 12 2 65
36.9 grams of granules
$ python3 chlorg.py 12 3 65
55.4 grams of granules
$ python3 chlorg.py 12 5 65
92.3 grams of granules
$ python3 chlorg.py 30 0.5 65
23.1 grams of granules
$ python3 chlorg.py 30 1 65
46.2 grams of granules
$ python3 chlorg.py 30 2 65
92.3 grams of granules
$ python3 chlorg.py 30 3 65
138.5 grams of granules
$ python3 chlorg.py 30 5 65
230.8 grams of granules
$ python3 chlorg.py 45 0.5 65
34.6 grams of granules
$ python3 chlorg.py 45 1 65
69.2 grams of granules
$ python3 chlorg.py 45 2 65
138.5 grams of granules
$ python3 chlorg.py 45 3 65
207.7 grams of granules
$ python3 chlorg.py 45 5 65
346.2 grams of granules
$ python3 chlorg.py 60 0.5 65
46.2 grams of granules
$ python3 chlorg.py 60 1 65
92.3 grams of granules
$ python3 chlorg.py 60 2 65
184.6 grams of granules
$ python3 chlorg.py 60 3 65
276.9 grams of granules
$ python3 chlorg.py 60 5 65
461.5 grams of granules
```

