## 2. Arrays & Sequences

### Prefix Sum

**What it is**

A precomputed array where each entry holds the sum of everything before it.

Any range sum then becomes one subtraction: `sum(i..j) = pre[j+1] - pre[i]`.

**When to use it**

Repeated range queries on a static array, or any question about subarray sums. The signal
is that you are about to write a nested loop which re-adds the same elements.

**How to implement**

Build in one pass with `pre[0] = 0` and `pre[i+1] = pre[i] + a[i]`. Use the n+1 length
version with a leading zero — it removes every edge case at index 0.

The 2D variant stores the sum of the rectangle from the origin to each cell. A submatrix sum
is then inclusion–exclusion: the bottom-right total, minus the strip above, minus the strip
to the left, plus the corner that was subtracted twice.

The difference array is the inverse. To add a value across a range many times, record the
increment at the range start and its negation just past the range end, then prefix-sum once
at the end. This turns m range-updates from O(m·n) into O(m + n).

The highest-value variant pairs a prefix sum with a hash map. To count subarrays summing to
K, walk the array keeping a running sum and a map from running sum to how many times it has
been seen; at each step add the count of `running - K` to the answer. It works because any
subarray sum is the difference of two prefix sums.

**Cost**

Build O(n), query O(1), space O(n). The hash-map variant is a single O(n) pass in both time
and space. If the array mutates, prefix sums stop working and you escalate to a Binary
Indexed Tree.

### Kadane's Algorithm

**What it is**

Finds the contiguous subarray with the largest sum in one pass.

**When to use it**

Maximum or minimum sum of a contiguous run. Variants include maximum product, the
buy-and-sell-stock family, and circular arrays.

**How to implement**

Walk the array keeping two values: the best sum ending at the current index, and the best
sum seen anywhere. At each element, the best-ending-here is either the element alone or the
element plus the previous best-ending-here, whichever is larger. That single choice is the
whole algorithm. Update the global best from the running best on each step.

Initialise both to the first element rather than to zero, or all-negative input returns 0
instead of the largest negative element.

It is one-dimensional dynamic programming with the table collapsed to a single variable —
the state is "best subarray ending here" and the transition is the maximum above. For the
maximum-product variant, track both the running maximum and the running minimum, since a
negative times a negative flips to a large positive.

**Cost**

O(n) time, O(1) space.

### Matrix Traversal

**What it is**

The index manipulations that recur whenever the input is a grid.

**When to use it**

2D input where the question concerns the geometry of traversal rather than pathfinding.

**How to implement**

Keep a direction list of the four offsets and loop over it rather than writing four branches,
adding the diagonals when eight-connectivity is needed. Bounds-check before every access.

Spiral traversal maintains four boundaries — top, bottom, left, right. Walk one edge, shrink
that boundary inward, and repeat until the boundaries cross. Check for crossing between
edges rather than only at the top of the loop, or the middle row gets visited twice.

Rotating 90° in place is a transpose followed by reversing each row. Counter-clockwise is a
transpose followed by reversing each column.

Cells on the same diagonal share `r + c` for anti-diagonals or `r - c` for main diagonals,
so grouping by that key is usually simpler than walking them.

You can often mark visited cells by overwriting them rather than allocating a separate
visited set, at the cost of mutating the input.

**Cost**

All are O(rows × cols) time. In-place variants use O(1) extra space.

### In-Place Array Manipulation

**What it is**

Rearranging an array with a few moving indices and no extra allocation.

**When to use it**

The problem specifies in-place or O(1) extra space, or asks you to remove, partition, or
compact elements.

**How to implement**

The general pattern is a pair of cursors. One index scans every element while a second,
slower index marks where the next kept element goes; copy forward only when an element
passes the filter, then advance the write cursor. Everything past the write cursor at the
end is stale, and the cursor's final value is the new length.

Where order does not matter, removal is cheaper: swap the unwanted element with the last
live element and shrink the live region, which is O(1) per removal.

Reversal is a useful primitive in its own right. Rotating an array by k is three reversals —
reverse the whole array, then the first k, then the rest.

When values are constrained to roughly 1..n, the array can act as its own hash table. Mark
presence by negating the entry at the value's index, or place each value at its own index.
This gives O(1) space where a set would cost O(n).

**Cost**

O(n) time and O(1) space, which is the entire point.

> **Continues in:** *Interview Staples* — Dutch National Flag, Boyer–Moore Majority Vote,
> Cyclic Sort. *Rare* — Binary Indexed Tree, segment tree.
