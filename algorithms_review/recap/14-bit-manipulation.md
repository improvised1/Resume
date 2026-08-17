## 14. Bit Manipulation

### Bit Manipulation — Operators and Tricks

**What it is**

Treating integers as arrays of bits and operating on them directly.

**When to use it**

Explicit bit problems, space-constrained state, and as a fast substitute for small sets. Also
whenever a problem demands no extra space over a bounded value range.

**How to implement**

The operators are `&` and, `|` or, `^` xor, `~` not, and `<<` and `>>` for shifts.

The tricks worth memorising:

| Expression | Effect |
|---|---|
| `n & 1` | is n odd |
| `n >> 1` | halve n |
| `n & (n - 1)` | clear the lowest set bit |
| `n & (n - 1) == 0` | n is a power of two |
| `n & -n` | isolate the lowest set bit |
| `n \| (1 << i)` | set bit i |
| `n & ~(1 << i)` | clear bit i |
| `n ^ (1 << i)` | flip bit i |
| `(n >> i) & 1` | read bit i |

Looping `n & (n - 1)` counts set bits in as many iterations as there are bits set, rather
than in as many as there are bit positions.

XOR properties drive most XOR puzzles. A value XORed with itself is zero and with zero is
itself, and the operation is commutative and associative so order never matters. XORing every
element of a list where all but one appear twice therefore leaves exactly the unpaired
element, solving the single-number problem in constant space. XORing two values gives the
bits where they differ, which is how two unpaired numbers get separated into groups.

Python integers are arbitrary precision, so there is no overflow, but negative numbers behave
as if infinitely sign-extended. Mask with `& 0xFFFFFFFF` when emulating fixed-width behaviour.

**Cost**

O(1) per operation. Counting bits is O(number of bits), or O(set bits) with the clear-lowest
loop.

### Bitmask — Subset Enumeration

**What it is**

Representing a subset of up to roughly twenty items as the bits of a single integer.

Compact, hashable, and comparable in O(1), which is what makes it viable as a DP state.

**When to use it**

Small n with subset-shaped state — which items are taken, which cities are visited, which
characters are present. Also for enumerating all subsets, and as the gateway to bitmask DP.

**How to implement**

Bit i being set means item i is in the set. The empty set is 0 and the full set is
`(1 << n) - 1`.

Enumerating all subsets loops a mask from 0 to `2**n - 1`, where each value is itself a
subset. Membership is `mask & (1 << i)`, adding is `mask | (1 << i)`, and removing is
`mask & ~(1 << i)`.

Set size is `mask.bit_count()`, or `bin(mask).count('1')` on older versions.

Enumerating the submasks of a mask uses `sub = (sub - 1) & mask`, starting from the mask and
stopping after zero. This iterates exactly the subsets of the set bits, and looping over all
masks and their submasks is O(3ⁿ) rather than O(4ⁿ).

Because a mask is just an integer, it drops straight into a dict key or a DP array index.

**Cost**

O(2ⁿ) to enumerate subsets, O(1) per set operation. Practical to about n = 20, since 2²⁰ is
a million and 2³⁰ is a billion.
