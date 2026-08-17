# PART 2 — DYNAMIC PROGRAMMING

## 18. Dynamic Programming

### DP Fundamentals

**What it is**

Solving a problem by solving smaller overlapping sub-problems once and reusing the answers.

Two conditions must hold. **Optimal substructure** means the answer to a problem can be
built from answers to smaller instances of the same problem. **Overlapping sub-problems**
means the same smaller instances recur many times — which is what separates DP from plain
divide and conquer, where the sub-problems are disjoint and there is nothing to reuse.

**When to use it**

Counting the number of ways, finding a minimum or maximum over choices, or asking whether
something is achievable — where a greedy choice is not provably safe and brute force
recomputes the same work.

The signal is a recursive brute force whose call tree repeats arguments. If it does not
repeat, memoizing gains nothing and the problem is not DP.

**How to implement**

Every DP has three pieces: the **state**, which is the set of parameters identifying a
sub-problem; the **transition**, which expresses one state's answer in terms of smaller
states; and the **base case**, which is the smallest state answered directly.

There are two ways to execute the same recurrence.

**Top-down (memoization)** writes the recursion naturally and caches results. In Python this
is `@cache` on the recursive function, and it is usually the faster route to a correct
solution because the recursion mirrors how you reasoned about the problem. It only computes
states it actually needs, which matters when the state space is sparse. It costs stack depth.

**Bottom-up (tabulation)** fills a table in an order guaranteeing that every state's
dependencies are already computed. No recursion, so no stack limit, and it is the only form
that supports the space optimisations below. The cost is having to work out the correct fill
order.

Write top-down first to get the recurrence right, then convert to bottom-up if you need the
space or the depth. The recurrence does not change between them.

**Cost**

Time is the number of states times the work per transition. Space is the size of the table,
before optimisation. Both follow mechanically once the state is chosen, which is why choosing
the state is the whole problem.

### Finding the State

**What it is**

Deciding what parameters identify a sub-problem.

This is the hard part of dynamic programming. The transition usually falls out once the state
is right, and no amount of implementation skill rescues a wrong state.

**When to use it**

Before writing anything, on every DP problem.

**How to implement**

Start from brute force. Write the recursive function that tries every choice, ignoring
efficiency. Its **parameters are the state** — that is the mechanical way to find it rather
than guessing. If the brute force needs `solve(i, remaining_capacity)`, the state is index
plus capacity, and the table is two-dimensional.

Ask what the function must know to make the next decision. Everything it needs is state;
everything else is not. A common error is carrying the whole path when only its length or sum
matters — the path has exponentially many values while the sum has few, and collapsing that
is exactly what makes the table small enough to be worth building.

State parameters are almost always drawn from a short list: a position or index in the input,
a resource remaining, the last choice made, a count of something used so far, a subset of
items already taken, or a small mode flag such as holding-versus-not-holding.

Define the meaning precisely as a sentence before writing the transition. "The maximum value
obtainable considering the first i items with capacity c" is a definition you can test the
transition against. "Something about the first i items" is not, and vague definitions produce
off-by-one errors that look like transition bugs.

Two guards worth applying. If a state parameter can take unbounded values, the table cannot
be built, so either bound it or find a different formulation. If two different paths reaching
the same state would want different answers, the state is missing a parameter.

Then check the size. States times transition cost must fit the constraints. If it does not,
the state has a parameter too many, and the fix is usually recognising that one of them is
derivable from the others.

**Cost**

Free, and it determines every other cost in the problem.

### 1D DP

**What it is**

A one-dimensional table indexed by position, where each entry depends on a fixed number of
earlier entries.

**When to use it**

Sequences where the decision at each position depends only on recent positions — climbing
stairs, house robber, decode ways, coin change on a single axis.

**How to implement**

The state is an index and the transition looks a fixed distance back.

Climbing stairs is `dp[i] = dp[i-1] + dp[i-2]`, since the last move was one step or two.
House robber is `dp[i] = max(dp[i-1], dp[i-2] + a[i])`, the choice between skipping the
current house and taking it plus the best from two back. Decode ways is the same shape with
validity conditions on the one- and two-digit slices.

Two decisions cause most bugs. The table length should usually be n+1 with `dp[0]` as the
empty-prefix base case, which removes the special handling of the first element. And the
meaning must be fixed as either "answer for the prefix ending exactly at i" or "answer for
the whole prefix up to i" — both work, they need different transitions, and mixing them
mid-solution is the usual failure.

Where the transition only reaches a fixed distance back, the table collapses to that many
variables.

**Cost**

O(n) time, O(n) space, or O(1) after collapsing.

### Grid DP

**What it is**

A two-dimensional table over a grid, where each cell depends on its neighbours above and to
the left.

**When to use it**

Counting paths through a grid, minimum-cost paths, maximal squares or rectangles, and any
problem where movement is restricted to two directions.

**How to implement**

The state is a cell, and the transition combines the cells that can reach it. Unique paths is
`dp[r][c] = dp[r-1][c] + dp[r][c-1]`; minimum path sum is the same with `min` and the cell's
own cost added.

The restriction to down-and-right moves is what makes this DP rather than a graph search. It
guarantees an acyclic dependency order, so a simple row-by-row fill is valid. If movement is
unrestricted, dependencies become cyclic and the problem is BFS or Dijkstra instead.

Initialise the first row and column explicitly, or pad the table with a border of zeros or
infinities so the transition needs no bounds checks. Obstacles are handled by forcing the
cell to zero or infinity rather than by branching.

Maximal square is worth remembering as a distinct shape: `dp[r][c]` holds the side length of
the largest square with its bottom-right corner at that cell, and equals one plus the minimum
of the three neighbours above, left, and diagonal.

Because each row depends only on the row above, the table reduces to two rows, or to one row
updated in place when the traversal order permits.

**Cost**

O(rows × cols) time and space, reducible to O(cols) space.

### Knapsack

**What it is**

Choosing a subset of items to maximise value under a capacity constraint.

The archetype for the entire family of problems where a resource is consumed by choices.

**When to use it**

Subset sum, partition into equal halves, coin change, target sum, and any problem phrased as
picking items against a budget.

**How to implement**

The state is index plus remaining capacity, and at each item the transition takes the better
of skipping it or taking it: `dp[i][c] = max(dp[i-1][c], value[i] + dp[i-1][c - weight[i]])`,
with the second branch only when the item fits.

**0/1 knapsack** allows each item once. Iterating capacity **downward** in the
one-dimensional form is what enforces this, because it ensures each item's update reads
values not yet touched by that same item.

**Unbounded knapsack** allows unlimited copies. The only change is iterating capacity
**upward**, which deliberately lets an item's update read its own earlier result in the same
pass. That single loop-direction difference is the whole distinction, and it is worth
memorising as such.

**Subset sum** is knapsack with value equal to weight and a boolean table. **Partition into
equal halves** is subset sum targeting half the total, and is immediately impossible when the
total is odd. **Coin change** for the minimum number of coins is unbounded knapsack with
`min` and an infinity base; counting the number of ways requires looping coins in the outer
loop and amounts inner, since the reverse order counts permutations rather than combinations.

**Cost**

O(n × capacity) time, O(capacity) space in the one-dimensional form. Note this is
pseudo-polynomial — it scales with the capacity's magnitude, not its digit count.

### Longest Increasing Subsequence

**What it is**

The longest subsequence whose values strictly increase, not necessarily contiguous.

Worth knowing in both formulations, because they teach different things and are correct for
different constraints.

**When to use it**

Directly, and as the hidden shape behind problems about chaining, nesting, or stacking —
Russian doll envelopes, maximum chain length, minimum removals to make a sequence increasing.

**How to implement**

The DP formulation defines `dp[i]` as the length of the longest increasing subsequence ending
exactly at index i. The transition scans every earlier index with a smaller value and takes
the best, plus one. Every entry starts at 1, and the answer is the maximum over the table,
not the last entry — the sequence need not end at the final element.

The patience formulation maintains a list where the entry at position k is the smallest value
that can end an increasing subsequence of length k+1. For each element, binary search for the
first entry greater than or equal to it and overwrite that entry, appending instead if the
element exceeds everything. The list's length is the answer.

That list is **not** a valid subsequence — only its length is meaningful. Reconstructing the
actual sequence requires storing predecessor indices separately.

Strict versus non-strict increase is the difference between `bisect_left` and `bisect_right`,
and getting it wrong is the standard bug.

Problems in two dimensions, such as envelope nesting, sort by the first dimension and run LIS
on the second. Sorting the first dimension ascending and the second **descending** within
ties prevents equal first-dimension items from chaining with each other.

**Cost**

The DP formulation is O(n²) time and O(n) space. The patience formulation is O(n log n) time
and O(n) space, and is the one required when n reaches 10⁵.

### String DP

**What it is**

A two-dimensional table indexed by positions in two strings, or by a range within one string.

**When to use it**

Edit distance, longest common subsequence, string interleaving, wildcard and regular
expression matching, and palindromic subsequences.

**How to implement**

For two strings, the state is a pair of prefix lengths and the transition splits on whether
the current characters match.

Longest common subsequence takes `dp[i-1][j-1] + 1` on a match, and otherwise the better of
dropping one character from either string. Edit distance takes `dp[i-1][j-1]` unchanged on a
match, and otherwise one plus the minimum of the three neighbours, which correspond to
replace, delete, and insert respectively.

Base cases are the empty-prefix row and column: comparing against an empty string costs that
many deletions or insertions, so they hold 0 for LCS and the index value for edit distance.

Indexing is the reliable source of bugs. Use a table of size (n+1) × (m+1) where index i
means the first i characters, so `dp[i][j]` compares `s[i-1]` against `t[j-1]`. That
off-by-one is deliberate and consistent.

Single-string problems on ranges belong to interval DP below, with longest palindromic
subsequence being LCS between the string and its reverse.

Because each row depends only on the previous row, the table reduces to two rows.

**Cost**

O(n × m) time and space, reducible to O(min(n, m)) space.

### Interval DP

**What it is**

A table indexed by a range within a sequence, where the transition splits the range at every
possible point.

**When to use it**

Problems where a range's answer depends on combining two sub-ranges and the split point is
itself the choice — burst balloons, matrix chain multiplication, minimum cost to merge stones,
optimal binary search trees.

**How to implement**

The state is a pair of endpoints, and the transition tries every split point between them,
combining the two sub-range answers plus a cost that depends on the split.

The fill order is the part that distinguishes this from other 2D DP. Iterate by **increasing
range length**, not by row, because a range depends on strictly shorter ranges inside it.
Filling row by row reads uncomputed entries.

Burst balloons is the canonical case and inverts the natural reading. Rather than asking
which balloon to burst first, define the state as the last balloon burst in a range — that
choice makes the two sides independent, since the boundaries are then fixed. Reasoning
forward leaves the sub-ranges coupled and the recurrence does not close. Padding both ends
with a virtual balloon of value 1 removes the boundary cases.

**Cost**

O(n³) time, since there are O(n²) ranges and each tries O(n) splits, with O(n²) space. The
cubic cost is why constraints for these problems sit around n = 500.

### Bitmask DP

**What it is**

DP where one state parameter is a subset, encoded as the bits of an integer.

**When to use it**

Small n, at most around twenty, with state that must record *which* items have been used
rather than merely how many. Travelling salesperson, assignment problems, covering problems,
and partitioning into groups.

The constraint is the giveaway — n ≤ 20 alongside a subset-flavoured question almost always
means this.

**How to implement**

The state is typically a mask plus a small amount of extra information, most often the
current position.

Travelling salesperson is the standard shape: `dp[mask][i]` is the minimum cost to have
visited exactly the cities in the mask and be standing at city i. The transition extends to
each unvisited city, setting its bit and adding the edge cost. The answer closes the tour back
to the start.

Iterate masks in increasing numeric order, which guarantees that any submask is processed
before the masks containing it — the same fill-order discipline as interval DP, and it works
because adding an element strictly increases the integer.

Where the transition must consider all ways of splitting a set, enumerate submasks with the
`(sub - 1) & mask` idiom. Iterating every mask against every submask is O(3ⁿ), not O(4ⁿ),
which is what makes set-partitioning problems tractable at n = 20.

**Cost**

For travelling salesperson, O(2ⁿ × n²) time and O(2ⁿ × n) space. Submask enumeration is
O(3ⁿ). Both are practical only to about n = 20.

### Tree DP

**What it is**

DP where the sub-problems are subtrees rather than prefixes.

**When to use it**

Trees or forests with a choice at each node — house robber on a tree, maximum path sum, tree
diameter, minimum vertex cover, counting subtrees with a property.

**How to implement**

There is no table and no fill order to design. Post-order recursion supplies both, because a
node's children are resolved before the node itself. This is the tree recursion pattern with
a richer return value.

The usual state is the node plus a small mode flag, most often whether the node itself is
taken. House robber on a tree returns a pair from each call — the best total for this subtree
with the node robbed, and the best with it skipped. The parent combines them, choosing the
skipped variant for its children when it robs itself.

Returning a tuple is what keeps this linear. Making separate recursive calls for the taken and
skipped cases recomputes each subtree twice and turns an O(n) traversal exponential.

The maximum-path-sum family needs the two-channel discipline: return the best downward path
through this node, which is what a parent can extend, while separately recording the best path
that turns at this node, which a parent cannot use. Negative contributions are clamped to zero
so that a harmful branch is simply not taken.

Deep or degenerate trees need the recursion limit raised.

**Cost**

O(n) time, since each node is visited once, and O(height) stack space.

### State Machine DP

**What it is**

DP where the state includes which of a few discrete modes you are currently in.

**When to use it**

Problems with a small set of conditions governing what is legal next — the stock-trading
family, problems with cooldowns, and anything with a limited number of transactions or
switches.

**How to implement**

Enumerate the modes and the legal transitions between them, then keep one running value per
mode.

Buying and selling stock with unlimited transactions has two modes, holding and not holding.
Holding is the better of having already held or having just bought from the not-holding value;
not holding is the better of having already been out or having just sold. Each transition
applies the price at the current day.

A cooldown adds a third mode. A cap of k transactions adds a dimension of size k rather than a
mode, making the state a day, a transaction count, and a holding flag.

Order the updates carefully within a day, or use the previous day's values on the right-hand
side of every assignment. Updating in place lets a same-day buy and sell chain illegally,
which is the characteristic bug in this family.

Initialise the holding modes to negative infinity rather than zero, so that a sale cannot be
recorded before any purchase has occurred.

**Cost**

O(n × modes) time, and O(modes) space, since only the previous day matters. The k-transaction
variant is O(n × k) in both.

### Space Optimisation

**What it is**

Reducing a DP table to only the rows or entries the transition actually reads.

**When to use it**

When the table would not fit in memory, or when the interviewer asks for better space after a
correct solution. Not before the solution is correct — the optimised form is much harder to
debug.

**How to implement**

Look at what the transition reads. If it only reads the previous row, keep two rows and swap
them, or keep one row and update in place where the traversal order allows. If it only reads
a fixed number of earlier entries in one dimension, keep that many variables.

The direction of the in-place loop is what determines correctness, and it is the same
mechanism as knapsack. Iterating forward lets an entry read values already updated in this
pass; iterating backward lets it read values from the previous pass. Choose the one matching
the recurrence, and be explicit about which because the wrong direction produces a plausible
but incorrect answer rather than a crash.

Only bottom-up DP can be optimised this way. Memoization holds arbitrary states in a
dictionary and has no fill order to exploit.

Space optimisation destroys the ability to reconstruct the solution path, since the discarded
rows are what a traceback would walk. Where the problem asks for the actual sequence rather
than its value, keep the full table, or store parent pointers alongside.

**Cost**

Time is unchanged. Space drops from O(n × m) to O(m), or from O(n) to O(1).
