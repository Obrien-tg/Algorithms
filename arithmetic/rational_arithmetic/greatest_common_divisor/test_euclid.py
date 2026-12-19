import unittest

# Because this test belongs to the Euclids package, we import gcd from the
# euclid.py file next to it.  The dot means "start in this package."
from .euclid import gcd


class GcdTests(unittest.TestCase):
    """Small examples that check what gcd should do."""

    def test_common_divisor(self) -> None:
        """Check an everyday pair: 6 divides both 48 and 18 evenly."""
        self.assertEqual(gcd(48, 18), 6)

    def test_coprime_numbers(self) -> None:
        """These numbers have no common divisor greater than 1."""
        self.assertEqual(gcd(35, 64), 1)

    def test_one_argument_is_zero(self) -> None:
        """With zero and n, n is the biggest divisor; order should not matter."""
        self.assertEqual(gcd(0, 17), 17)
        self.assertEqual(gcd(17, 0), 17)

    def test_negative_arguments(self) -> None:
        """Changing only the sign should not change the answer."""
        self.assertEqual(gcd(-48, 18), 6)

    def test_both_arguments_are_zero(self) -> None:
        """Both zero inputs naturally stop with 0, the remaining value."""
        self.assertEqual(gcd(0, 0), 0)

    def test_argument_order_is_irrelevant(self) -> None:
        """Swapping inputs must produce the same GCD."""
        self.assertEqual(gcd(18, 48), 6)

    def test_rejects_non_integers(self) -> None:
        """This function is for whole numbers, so decimal input is rejected."""
        with self.assertRaises(TypeError):
            gcd(3.5, 7)


if __name__ == "__main__":
    # This starts the test runner when we execute this file directly.
    # It runs the test methods here and prints a useful result at the end.
    unittest.main()
