def gcd(a: int, b: int) -> int:
    """Find the biggest whole number that divides both inputs exactly.

    We call that number the greatest common divisor, or GCD.  For example,
    both 48 and 18 can be divided exactly by 6, and no larger whole number
    does both jobs.

    This uses the Euclidean algorithm: keep replacing the two numbers while
    preserving their GCD.  The replacement is:

        (second number, first number divided by the second number, remainder only)

    The remainder keeps getting smaller, so it has to eventually become zero.
    At that point, the other number is the answer.
    """

    # The labels "a: int" and "b: int" tell other people what kind of values
    # we expect.  Python does not enforce those labels on its own, so we check
    # the values here.  This gives us a clear "not valid" result instead of
    # letting an odd input fail somewhere later.
    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("a and b must be integers")

    # A negative sign does not change which whole numbers divide evenly.
    # For example, -48 and 48 have the same divisors.  Turning both inputs
    # positive keeps the arithmetic simple.
    a = abs(a)
    b = abs(b)

    # As long as b is not zero, there is another replacement to make.
    # The loop stops when b becomes zero, because a has become the answer.
    while b != 0:
        # This line does two assignments as one statement.  First, Python reads
        # the old values.  Then b becomes a, and a % b becomes the remainder.
        # The % operator intentionally returns only what is left over.
        a, b = b, a % b

    # We reached zero in b, so we can stop.  The surviving value in a is the
    # greatest common divisor.
    return a
