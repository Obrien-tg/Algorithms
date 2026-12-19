# Euclid's Algorithm

Practice implementation for finding the greatest common divisor (GCD).
Think of this as a short, reliable way to find the biggest shared factor.

## What problem does this solve?

A divisor is a number that fits into another number exactly, with nothing left
over.  The GCD is the largest divisor that both numbers share.

For example:

- Divisors of 48: 1, 2, 3, 4, 6, 8, 12, 16, 24, 48
- Divisors of 18: 1, 2, 3, 6, 9, 18
- Shared divisors: 1, 2, 3, 6
- The greatest shared divisor is 6

## Example execution

Calling `gcd(48, 18)` produces these replacements:

| `a` | `b` | Calculation | Meaning |
|---:|---:|---|---|
| 48 | 18 | `48 % 18 = 12` | Replace with `(18, 12)` |
| 18 | 12 | `18 % 12 = 6` | Replace with `(12, 6)` |
| 12 | 6 | `12 % 6 = 0` | Replace with `(6, 0)` |
| 6 | 0 | Stop | `b` is zero; `a` is the GCD |

## Why this works

Euclid's rule can be read like this:

```text
gcd(a, b) = gcd(b, a % b)
```

If `b` divides `a` exactly, there is nothing left over, so `a % b` is zero.
Then `b` is the answer.  If there is a remainder, replacing `a` and `b`
preserves the GCD and makes the remainder smaller.  Eventually this process
has to reach zero.

## Complexity

The loop removes at least one digit or significant part of the second number
on average.  For typical binary integer arithmetic, the Euclidean algorithm
runs in logarithmic time relative to the input size.  At a level suitable for
this study, the important idea is that it is much faster than checking every
possible divisor.

## Files

- `euclid.py`: implementation
- `test_euclid.py`: examples that verify behavior
- `README.md`: explanation of the algorithm
