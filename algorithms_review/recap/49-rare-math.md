## Math & Number Theory (Rare)

### Euclidean Algorithm

**What it is**

Greatest common divisor by repeated remainder.

**When to use it**

Fraction reduction, problems about common periods or cycles, and anything where a value must
be expressed in lowest terms. Also as a building block, since lowest common multiple is the
product divided by the greatest common divisor.

**How to implement**

Repeatedly replace the pair with the smaller value and the remainder of the larger divided by
the smaller, until the remainder is zero. The surviving value is the answer. In Python this is
`math.gcd`.

The lowest common multiple is `a * b // gcd(a, b)`, dividing before multiplying when overflow
is a concern in other languages.

The extended version additionally finds coefficients satisfying `ax + by = gcd(a, b)`, which
is how modular inverses are computed when the modulus is not prime.

For a list, fold the operation across it — the greatest common divisor is associative, and an
intermediate result of 1 permits early exit.

**Cost**

O(log(min(a, b))) time, O(1) space iteratively.

### Sieve of Eratosthenes

**What it is**

Finding every prime below a limit by repeatedly striking out multiples.

**When to use it**

Needing many primes or many primality tests over a bounded range. A single primality test does
not justify a sieve — trial division to the square root is enough.

**How to implement**

A boolean array with every index initially assumed prime. Walk upward, and for each index
still marked prime, strike out its multiples.

Two optimisations matter. Start striking from the square of the current prime, since smaller
multiples already carry a smaller factor. Stop the outer loop at the square root of the limit,
since any composite beyond it was struck out earlier.

Storing the smallest prime factor rather than a boolean at each index turns the same array into
a factorisation table, letting any number below the limit be factorised in logarithmic time by
repeated division.

**Cost**

O(n log log n) time, O(n) space, which is effectively linear.

### Modular Arithmetic and Fast Exponentiation

**What it is**

Arithmetic under a modulus, with exponentiation by repeated squaring.

**When to use it**

Any problem asking for the answer modulo 10⁹+7, which is standard whenever counts would
otherwise overflow. Also combinatorics under a modulus, and hashing.

**How to implement**

Addition, subtraction, and multiplication distribute over the modulus, so reduce at every step
rather than at the end. Subtraction needs a correction when the result would go negative,
though Python's modulo already returns a non-negative value for a positive modulus.

Division does not distribute. Dividing by a value under a modulus means multiplying by its
modular inverse, which for a prime modulus is that value raised to the modulus minus two, by
Fermat's little theorem.

Fast exponentiation squares the base and halves the exponent repeatedly, multiplying the
result in whenever the exponent's current bit is set. That reduces n multiplications to log n.
Python's built-in `pow` takes a third modulus argument and does this natively.

The modulus is prime specifically so that inverses exist for every non-zero value.

**Cost**

O(log n) for exponentiation, O(1) for the other operations.

### Combinatorics

**What it is**

Counting arrangements and selections without enumerating them.

**When to use it**

Path counting on grids, counting valid structures, and probability questions. Recognising a
count as a known formula collapses an exponential enumeration into arithmetic.

**How to implement**

Permutations of n items number n factorial; selecting k in order gives n!/(n−k)!, and
selecting k without order gives the binomial coefficient n!/(k!(n−k)!).

Pascal's triangle computes binomials by addition alone, which avoids both factorial overflow
and division under a modulus. Each entry is the sum of the two above it, and building the
table is the practical approach when many coefficients are needed.

Under a modulus, precompute factorials and their modular inverses once, then answer each
binomial in constant time.

Catalan numbers count balanced structures — valid parenthesisations, distinct binary search
trees over n keys, monotonic lattice paths staying below the diagonal. The nth is the
binomial of 2n choose n divided by n+1.

Stars and bars counts distributions of identical items into distinct bins, which is the
binomial of n+k−1 choose k−1.

Inclusion–exclusion counts unions by alternately adding and subtracting intersections, and is
the standard route when a direct count double-counts.

**Cost**

O(n) with precomputed factorials, or O(n²) to build Pascal's triangle.

### Geometry

**What it is**

Coordinate problems solved with vector arithmetic rather than trigonometry.

**When to use it**

Points, lines, rectangles, and polygons — overlap detection, orientation, convex hull, closest
pair.

**How to implement**

The cross product is the central tool. Its sign tells you the orientation of three points:
positive for counter-clockwise, negative for clockwise, zero for collinear. Segment
intersection, convex hull, and point-in-polygon all reduce to orientation tests, and all avoid
floating point entirely when the inputs are integers.

Compare squared distances rather than distances, which keeps the arithmetic exact and avoids a
square root.

Rectangle overlap is easier stated negatively: two axis-aligned rectangles overlap unless one
is entirely left, right, above, or below the other.

Convex hull by Andrew's monotone chain sorts the points, then builds the lower and upper hulls
by pushing points and popping whenever the last three make a non-left turn. It is the same
monotonic-stack discipline applied to orientation.

Avoid floating point wherever the problem permits, since equality comparisons on floats are
the usual source of wrong answers here.

**Cost**

Orientation tests are O(1). Convex hull is O(n log n), dominated by the sort.

### Probability and Randomisation

**What it is**

Algorithms that use randomness for uniform sampling or shuffling.

**When to use it**

Shuffling a deck, sampling from a stream of unknown length, sampling by weight, and generating
random points within a region.

**How to implement**

**Fisher–Yates** shuffles in place: walk from the last index downward, swapping each element
with one chosen uniformly from the positions at or before it. Choosing from the *whole* array
rather than the remaining prefix is the classic bug — it produces a biased distribution that
looks random.

**Reservoir sampling** takes k items uniformly from a stream of unknown length. Keep the first
k, then for the nth item replace a random reservoir slot with probability k/n. Every item ends
equally likely without knowing the length in advance.

**Weighted selection** builds a prefix-sum array of the weights, then binary searches for a
uniform random value within the total. Selection is then logarithmic.

**Rejection sampling** generates uniformly within a simple region and discards samples outside
the target region — a point in a circle from a point in its bounding square. Correct and
simple, with expected cost inversely proportional to the acceptance ratio.

**Cost**

Fisher–Yates and reservoir sampling are O(n) time and O(1) or O(k) space. Weighted selection is
O(n) to build and O(log n) per draw.

### Game Theory and Minimax

**What it is**

Determining the outcome of a two-player game where both play optimally.

**When to use it**

Turn-based games with perfect information — stone-taking games, the coin-row game, tic-tac-toe.
The phrasing "both players play optimally" is the signal.

**How to implement**

The recursive formulation defines a position as winning if any move leads to a position that is
losing for the opponent. Because the players alternate, the same function serves both by
negating perspective at each level — evaluate from the current player's view and take the
maximum, then let the parent negate it.

For scoring games rather than win-or-lose games, the state usually holds the range still in
play, and the value is the current player's best achievable difference. Positive means the
current player wins by that margin.

Memoize on the position. Without it the game tree is exponential; with it the cost is the
number of distinct positions.

Some games collapse to arithmetic once the pattern is seen. Nim's outcome is decided by the
XOR of the pile sizes, which is losing for the player to move exactly when it is zero.
Recognising such a rule replaces the search entirely.

**Alpha-beta pruning** cuts branches that cannot influence the result, by tracking the best
already guaranteed to each player and abandoning a branch once it cannot beat it. It changes
nothing about the answer.

**Cost**

O(states × moves) with memoization, and exponential without.

### Matrix Exponentiation

**What it is**

Computing the nth term of a linear recurrence in logarithmic time, by raising a matrix to a
power.

**When to use it**

Linear recurrences where n is enormous — the 10¹⁸th Fibonacci number modulo a prime, or path
counts of a given length in a small graph.

The signal is a linear recurrence combined with a value of n far too large to iterate.

**How to implement**

Express one step of the recurrence as a matrix multiplying the vector of recent terms. For
Fibonacci that matrix is the two-by-two `[[1,1],[1,0]]`, whose nth power's entries are
consecutive Fibonacci numbers.

Raise it by the same repeated squaring used for integer exponentiation, substituting matrix
multiplication for scalar multiplication.

Apply the modulus after every multiplication, since these entries grow explosively.

The adjacency matrix raised to the kth power counts walks of exactly k edges between each
pair, which is the same technique applied to graphs.

**Cost**

O(k³ log n) for a k×k matrix, which is logarithmic in n rather than linear — the entire point.
