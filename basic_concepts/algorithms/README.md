# 1.1 Algorithms

## Learning goal

By the end of this lesson, you should be able to:

- state what an algorithm is;
- identify input, output, steps, termination, and correctness;
- distinguish an algorithm from a particular program;
- trace a Euclidean algorithm by hand;
- explain why tracing and testing are different kinds of evidence.

## Vocabulary

- **Algorithm**: a finite, well-defined sequence of operations that solves a
  class of problems.
- **Input**: the data supplied before the algorithm begins.
- **Output**: the result produced after the algorithm terminates.
- **Effectively computable step**: an operation a processor can carry out in
  a finite and unambiguous way.
- **Termination**: a guarantee that the algorithm reaches a stop state.
- **Correctness**: a proof or demonstration that output is appropriate for
  every valid input.

## The main idea

An algorithm is not tied to Python, C, or a specific machine.  It is a precise
method.  A Python function is one implementation of an algorithm.

Three properties make a useful description:

1. It handles the stated inputs.
2. It produces a result after a finite number of steps.
3. Each step has a clear meaning.

## Euclid's algorithm as an example

Problem: find the greatest common divisor of two positive integers.

The rule is:

```text
If b is 0, the answer is a.
Otherwise, replace (a, b) with (b, a mod b).
Repeat.
```

Trace `gcd(48, 18)`:

| Step | `a` | `b` | Next operation |
|---:|---:|---:|---|
| Before | 48 | 18 | `b != 0` |
| 1 | 18 | `48 % 18 = 12` | replace `(48, 18)` |
| 2 | 12 | `18 % 12 = 6` | replace `(18, 12)` |
| 3 | 6 | `12 % 6 = 0` | replace `(12, 6)` |
| 4 | 6 | 0 | stop and return `a` |

The implementation is in
[`euclid.py`](../../../arithmetic/rational_arithmetic/greatest_common_divisor/euclid.py).

## Why the method terminates

At every step after a remainder operation, the new value of `b` is between
zero and the old value of `b - 1` (for positive integers).  The value therefore
becomes smaller in a well-ordered sequence of non-negative integers.  It cannot
decrease forever, so it eventually reaches zero.

## Why the method is intended to be correct

Euclid's rule preserves the GCD:

```text
gcd(a, b) = gcd(b, a % b)
```

For this reason, every replacement keeps the answer unchanged.  When `b`
becomes zero, `gcd(a, 0)` is `a`, so the remaining value is the GCD.

## Program versus algorithm

The algorithm is the sequence of replacements.  The Python function:

- accepts and validates data;
- converts negative inputs to magnitudes;
- updates variables;
- stops and returns a value.

Those are implementation decisions.  An implementation should preserve the
algorithm's input, termination, and correctness properties.

## Recall questions

Answer without looking back:

1. What are the four central properties of an algorithm described in this
   lesson?
2. Does `gcd(48, 18)` require 48 or 18 to remain unchanged during the first
   replacement?
3. Why does the Euclidean algorithm terminate?
4. Why does `gcd(a, b) = gcd(b, a % b)` matter?
5. What is the difference between tracing and testing?
