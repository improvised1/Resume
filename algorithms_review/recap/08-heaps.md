## 8. Heaps & Priority Queues

### Binary Heap / Priority Queue

**What it is**

A complete binary tree where every parent is ordered against both children.

It is not a BST. Siblings are unordered and there is no left-less-than-right rule — the only
guarantee runs from parent to child, so in-order traversal of a heap is meaningless. It is
stored flat in an array with no pointers.

**When to use it**

Repeatedly needing the current minimum or maximum while the set keeps changing. Top-k,
scheduling, merging sorted streams, Dijkstra, running medians. The signal is that you would
otherwise re-sort or re-scan after every insertion.

**How to implement**

With 0-based indexing, node i has children at 2i+1 and 2i+2 and a parent at (i−1)//2, which
means no allocation and good cache behaviour.

Insert appends at the end and sifts up, swapping with the parent while out of order, which
halts within the tree height. Extract-min takes the root, moves the last element into its
place, and sifts down, swapping with the smaller child while out of order.

Heapifying an existing array sifts down from the last internal node backwards. This is O(n)
rather than O(n log n), because most nodes sit near the bottom and barely sift at all.

**Cost**

Peek O(1), push and pop O(log n), build from an array O(n). O(n) space, or O(1) extra if
built in place.

### `heapq`

**What it is**

Python's heap: a plain list maintained under heap invariants by module functions.

**When to use it**

Every time you want a priority queue. There is no separate class to instantiate.

**How to implement**

`heapify(xs)` converts a list in place in O(n), and `heappush` and `heappop` are the
workhorses.

It is min-only. For a max-heap, push negated values and negate again on the way out; for
non-numeric data push a `(-priority, item)` tuple.

Tuples give composite priorities, comparing lexicographically so that ties fall through to
the next element. If that next element is not comparable, add a monotonically increasing
counter as a tiebreaker, giving `(priority, counter, item)`. Without it, a tie raises
`TypeError` partway through the run.

`heappushpop` and `heapreplace` combine both operations in a single sift and are noticeably
faster in a tight loop. `nlargest` and `nsmallest` handle top-k directly.

There is no decrease-key. Textbook Dijkstra assumes one, so Python uses lazy deletion
instead.

**Cost**

Same as the underlying heap: O(log n) push and pop, O(1) peek at the first element.

> **Continues in:** *Interview Staples* — Two Heaps for running median, lazy deletion.
