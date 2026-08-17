## 5. Sorting & Selection

### Sorting — Timsort, Keys, and Stability

**What it is**

Using the library sort as a preprocessing step that makes a hard problem easy.

You will not implement a sort. The decision is what to sort by.

**When to use it**

Whenever order creates structure — intervals, scheduling, pairing, deduplication,
two-pointer preconditions, greedy arguments. Accept the O(n log n) cost when it turns an
O(n²) scan into an O(n) sweep, which it almost always does.

**How to implement**

`sorted(xs)` returns a new list and `xs.sort()` sorts in place; both are Timsort.

The `key` argument does the real work. Sorting intervals by start is `key=lambda x: x[0]`.
Mixing directions in one key is done by negating a numeric field, so
`key=lambda x: (-count[x], x)` sorts by descending count and breaks ties alphabetically.
Tuples compare element by element, which gives multi-level sorting for free.

Timsort is stable, meaning equal elements keep their original relative order. That lets you
sort by a secondary key first and a primary key second, and have both respected.

The pattern to recognise is sort-then-scan: sort, then take a single linear pass in which
adjacency now carries meaning. Duplicates become neighbours, overlapping intervals become
neighbours, closest pairs become neighbours.

**Cost**

O(n log n) time, O(n) space for `sorted` and effectively in-place for `.sort()`. Timsort
runs in O(n) on already-sorted or reverse-sorted input, which is a real practical win.

### Top-K Elements

**What it is**

Finding the k largest or smallest elements without sorting everything.

**When to use it**

Top k frequent, k closest points, kth largest element — especially when k is much smaller
than n, or when the data arrives as a stream and cannot be sorted at all.

**How to implement**

Maintain a min-heap of size k while scanning for the k largest. That inversion is the part
people get wrong: the heap root is the weakest of your current winners, so it is the one to
evict. Push each element, and pop the root whenever the heap exceeds size k; what remains is
the answer. For the k smallest, use a max-heap, which in Python means pushing negated values.

`heapq.nlargest(k, xs, key=...)` does this directly and is the right call unless the
mechanism is what is being asked for.

The real question is usually which of three approaches to choose. Sorting everything is
O(n log n) and simplest, and fine when n is small. A heap of size k is O(n log k), best when
k is much smaller than n or the input streams. Quickselect is O(n) average, best when you
need the kth element itself and can accept an O(n²) worst case.

For the k most frequent, count first and then apply one of the three to the counts.

**Cost**

O(n log k) time, O(k) space.

### Merge Sort and the Merge Step

**What it is**

Combining two already-sorted sequences into one sorted sequence in linear time.

Merge sort itself is not worth implementing, but the merge step is reusable machinery.

**When to use it**

Merging sorted lists or intervals, counting inversions or any "how many pairs are out of
order" question, and recombining the halves in any divide-and-conquer solution.

**How to implement**

Two read cursors, one per input. Repeatedly take the smaller head and advance that cursor,
then drain whatever remains once one side empties. A dummy head node removes every special
case when the inputs are linked lists.

Counting inversions runs merge sort and, each time an element is taken from the right half,
adds the number of elements still unconsumed in the left half. That gives O(n log n) instead
of the O(n²) double loop.

Merging k lists at once should not be done pairwise from left to right — see k-way merge.

**Cost**

One merge is O(n + m) time and O(n + m) space. Full merge sort is O(n log n) time, O(n)
space, and stable.

> **Continues in:** *Interview Staples* — Quickselect, K-Way Merge. *Rare* — counting,
> bucket, and radix sort.
