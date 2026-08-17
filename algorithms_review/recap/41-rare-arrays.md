## Arrays & Sequences (Rare)

### Binary Indexed Tree (Fenwick Tree)

**What it is**

An array structure giving prefix sums in logarithmic time while still allowing updates.

**When to use it**

Range-sum queries over an array that changes. Prefix sums answer queries in O(1) but must be
rebuilt entirely after any update; this is the escalation when updates and queries interleave.

Also counting inversions online, and any running-rank query.

**How to implement**

Each index of the tree stores the sum of a range of the original array whose length is the
lowest set bit of that index. That encoding is why the structure is compact and why both
operations are bit manipulation rather than tree navigation.

Use one-based indexing, or the lowest-set-bit arithmetic breaks at zero.

To query a prefix, start at the index and repeatedly add the stored value then strip the
lowest set bit with `i -= i & -i`, until reaching zero. To update, start at the index and
repeatedly add the delta then advance with `i += i & -i`, until passing the array length.

Both loops run once per set bit, hence the logarithmic bound.

A range sum is the difference of two prefix queries. Range *updates* with point queries invert
the roles by storing a difference array; supporting both range update and range query needs
two trees.

Only invertible operations work, since queries subtract. Range minimum has no inverse and
needs a segment tree.

**Cost**

O(log n) per query and per update, O(n) space, O(n log n) to build naively or O(n) with a
direct construction.

### Segment Tree

**What it is**

A binary tree over array ranges, where each node holds the aggregate of its range.

**When to use it**

Range queries with updates where the aggregate is not invertible — minimum, maximum, greatest
common divisor — which a Binary Indexed Tree cannot handle. Also range assignment or range
addition, using lazy propagation.

Prefer a Binary Indexed Tree when the operation is a sum, since it is shorter to write and
has smaller constants.

**How to implement**

The root covers the whole array and each node splits its range in half, so the leaves are
individual elements. A node's value is its two children's values combined by the aggregate
function.

Stored in a flat array of size 4n, with node i having children at 2i and 2i+1. The 4n
allocation avoids computing the exact bound.

Querying a range recurses from the root. A node whose range lies entirely inside the query
returns its stored value; a node entirely outside returns the aggregate's identity; a node
partially overlapping recurses into both children and combines. Those three cases are the
whole query.

A point update walks to the leaf and recomputes each node on the way back up.

Range updates need **lazy propagation**: store a pending modification on a node rather than
descending, and push it down to the children only when a later query forces a visit. Without
it a range update is O(n).

**Cost**

O(log n) per query and update, O(n) build, O(n) space. Constants are noticeably larger than a
Binary Indexed Tree's.
