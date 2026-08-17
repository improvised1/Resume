## 17. Math & Number Theory

### Digit Manipulation and Base Conversion

**What it is**

Working with a number's digits arithmetically rather than by converting to a string.

**When to use it**

Reversing an integer, palindrome numbers, digit sums, adding numbers held as arrays, base
conversion, string-to-integer parsing.

**How to implement**

Taking the number modulo ten gives the last digit and integer-dividing by ten removes it, so
a loop over those two walks the digits right to left.

Building a number is the inverse: `result = result * 10 + digit`. That single line is the
core of both integer parsing and reversal.

Any other base works identically with that base in place of ten, with digits above nine
mapping to letters.

Digit count without a loop is the length of the string form, or the base-ten logarithm plus
one for positive values.

Handle negatives and zero explicitly. Zero produces an empty result from a loop that runs
while the value is positive, and negatives break the modulo assumption, so take the absolute
value and reapply the sign.

Overflow does not occur in Python, but a problem specifying a 32-bit range still requires an
explicit bounds check, since Python will not fail on its own.

**Cost**

O(number of digits), which is O(log n).

### Numeric Precision and Integer Division

**What it is**

The arithmetic behaviours that produce wrong answers rather than slow ones.

**When to use it**

Any problem mixing division, negative numbers, or floating point.

**How to implement**

`//` floors rather than truncating, so `-7 // 2` is −4. Most problems expect −3, which is
`int(a / b)` — though that routes through a float and loses precision on very large integers.

The modulo operator follows the sign of the divisor, so `-7 % 3` is 2 rather than −1. That is
convenient for wrapping indices and surprising if you expect C semantics.

Never compare floats with equality. Compare against a tolerance, or reformulate to stay in
integers, since multiplying through by a denominator is usually cleaner than dividing.

Prefer integer arithmetic wherever possible. Many geometry and average problems that appear
to need floats do not.

Python integers never overflow, so large factorials and powers are safe. Where a problem asks
for an answer modulo 10⁹+7, apply the modulus as you go regardless — that is what the problem
wants, not a workaround for overflow.

**Cost**

Not applicable.

> **Continues in:** *Rare* — Euclidean algorithm, sieve of Eratosthenes, modular arithmetic
> and fast exponentiation, combinatorics, geometry, probability and randomisation, game
> theory.
