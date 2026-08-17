## Backtracking (Rare)

### Meet in the Middle

**What it is**

Splitting the input in half, enumerating each half exhaustively, and combining the results.

Reduces 2ⁿ to roughly 2^(n/2), which is the difference between impossible and fast.

**When to use it**

Subset problems where n sits around 40 — too large for full enumeration at 2⁴⁰, too large for
a value-indexed DP because the numbers involved are huge. Subset sum on large values, and
partitioning into two equal-cost halves.

The constraint band of roughly 30 to 45 is the signal.

**How to implement**

Split the items into two halves and enumerate every subset of each, recording the quantity of
interest — usually a sum. Each list holds 2^(n/2) entries.

Sort the second list, then for each entry in the first, binary search for the complements that
complete a valid answer. Sorting plus binary search is what keeps the combination step from
costing the product of the two list sizes.

Where the problem asks for the closest achievable value rather than an exact match, use the
bounds either side of the search position.

Where a monotonic best-so-far is needed, sweep the sorted second list once building a running
optimum, so each lookup is a single query.

**Cost**

O(2^(n/2) × n/2) time, dominated by the sort, and O(2^(n/2)) space. The space cost is real —
this trades memory for time deliberately.
