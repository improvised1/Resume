## 1. Foundations

### Big-O Notation

**What it is**

A bound on how work grows as the input grows.

Constants and lower-order terms are dropped, so you are describing the shape of the growth
curve rather than the runtime.

**When to use it**

Constantly, and stated for both time and space on anything you write.

**How to reason about it**

Count the nested loops over the input — two nested loops over n is O(n²). Halving the
search space each step is log n. Recursing on both halves and doing linear work per level
is n log n. A recursive algorithm's cost is the work per call times the number of calls, so
tree recursion visiting each node once is O(n).

Sum sequential blocks and take the maximum; multiply nested blocks. Drop constants, so O(3n)
is O(n), and keep only the dominant term, so O(n² + n) is O(n²).

The input constraints tell you the target complexity, which narrows the approach before you
write anything:

| Constraint | Target | Typical approach |
|---|---|---|
| n ≤ 20 | O(2ⁿ), O(n!) | bitmask, backtracking |
| n ≤ 500 | O(n³) | interval DP, Floyd–Warshall |
| n ≤ 5,000 | O(n²) | 2D DP |
| n ≤ 10⁵ | O(n log n) | sort, heap, binary search |
| n ≤ 10⁷ | O(n) | single pass, counting |

**Cost**

Free, and it eliminates whole families of approach before you commit to one.

### Amortized Analysis

**What it is**

The average cost per operation across a whole sequence of operations.

An occasional expensive step is paid for by many cheap ones. This differs from average-case
analysis: amortized is a worst-case guarantee over the sequence, not a probabilistic claim.

**When to use it**

Explaining why an operation that sometimes does O(n) work is still O(1) to call.

**How to reason about it**

The canonical example is the dynamic array. Appending is O(1) until the array is full, at
which point it reallocates and copies everything, which is O(n). But doubling the capacity
means resizes happen ever more rarely — after 1, 2, 4, 8 appends and so on. Total copy work
across n appends is n + n/2 + n/4 + … which is under 2n, giving O(1) per append amortized.

The same argument covers Union-Find with path compression, and the monotonic stack, where
each element is pushed and popped at most once so a loop that looks quadratic is linear.

**Cost**

Not applicable — this is an analysis technique rather than an algorithm.

### Recursion

**What it is**

A function that calls itself on a smaller version of the same problem.

Three parts: a base case that returns without recursing, a recursive case that shrinks the
input, and a combination step that builds the answer from the sub-answers.

**When to use it**

Anything with self-similar structure — trees, graphs, subsets, divide and conquer — or any
problem that decomposes into the same problem on less input.

**How to implement**

Write the base case first, since most recursion bugs are a missing or wrong base case. Then
trust the recursive call: assume it returns the correct answer for the smaller input and
write only the combination step. Tracing the whole stack in your head is what makes
recursion feel hard, and it is unnecessary.

Decide what the function returns before writing the body. For trees this is the single most
useful discipline — stating "this returns the height of the subtree" makes both the base
case and the body obvious.

Two styles are worth distinguishing. Returning values up the stack, where each call computes
and returns a result, is the default and the easier one to reason about. Mutating shared
state, where each call appends to an outer list or updates a `nonlocal`, is needed for
backtracking and path collection.

**Cost**

Time is the number of calls times the work per call. Space is O(depth) for the call stack,
which is easy to forget — recursion over a 10⁵-element structure is O(n) space and will
overflow.

### Python Pitfalls

**What it is**

Language behaviours that break otherwise-correct algorithms.

**How to handle them**

- **Recursion limit ≈ 1000.** A correct DFS on a 10⁵-node graph raises `RecursionError`.
  Either raise it with `sys.setrecursionlimit(10**6)` or rewrite iteratively with an
  explicit stack.
- **`heapq` is min-only with no decrease-key.** For a max-heap, push negated values. For
  Dijkstra, use lazy deletion.
- **No ordered map in the standard library.** No `TreeMap` equivalent exists. Use
  `sortedcontainers` where available, otherwise a sorted list plus `bisect`, or a heap.
- **Mutable default arguments are evaluated once.** `def f(acc=[])` shares `acc` across
  every call.
- **`//` floors rather than truncating.** `-7 // 2` is −4, not −3. Use `int(a / b)` for
  truncation toward zero.
- **Slicing copies.** `s[i:j]` is O(j − i), so a loop that slices repeatedly is quietly
  quadratic.
