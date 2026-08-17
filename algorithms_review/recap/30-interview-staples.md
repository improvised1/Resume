# PART 3 — INTERVIEW STAPLES

Rare across problem sets generally, disproportionately common in interviews. Same template
and same depth as Core.

## Arrays & Sequences (Staples)

### Dutch National Flag

**What it is**

Partitioning an array into three regions in a single pass.

Named for the three-coloured flag, and the general form of the partition step behind
quicksort.

**When to use it**

Sorting an array with exactly three distinct values, as in the sort-colours problem, or any
three-way partition around a pivot. Also the fix when a quicksort degrades on inputs with
many duplicates.

**How to implement**

Three pointers define four regions. Everything before the low pointer is the first value,
everything between low and the current position is the second, everything after the high
pointer is the third, and the span between the current position and high is unexamined.

Examine the element at the current position. If it belongs in the first region, swap it with
the low pointer and advance both. If it belongs in the last, swap it with the high pointer and
decrement high **without advancing the current position**, because the element swapped in from
the end has not been examined yet. If it belongs in the middle, advance the current position
alone.

That asymmetry — advancing after a low swap but not after a high swap — is the whole
algorithm, and reversing it is the standard bug. The loop runs while the current position has
not passed the high pointer.

**Cost**

O(n) time, O(1) space, one pass.

### Boyer–Moore Majority Vote

**What it is**

Finding the element appearing more than half the time, in constant space.

**When to use it**

Majority element problems, and the generalisation to elements appearing more than n/k times.

**How to implement**

Keep a candidate and a counter, both starting empty. For each element: if the counter is
zero, adopt the element as the candidate; then increment the counter when the element matches
the candidate and decrement it otherwise.

It works because each decrement pairs off one occurrence of the majority element against one
non-majority element, and a true majority cannot be exhausted by that pairing. Whatever
survives is the only possible answer.

The algorithm does not verify. If a majority element is not guaranteed to exist, a second
pass counting the candidate's occurrences is required — the survivor of the first pass is
meaningless otherwise.

For elements appearing more than n/3 times there can be at most two, and the same algorithm
runs with two candidates and two counters. The generalisation to n/k keeps k−1 candidates.

**Cost**

O(n) time, O(1) space. Two passes when verification is needed.

### Cyclic Sort

**What it is**

Placing each value at the index matching it, when values are constrained to a known range.

**When to use it**

Arrays holding some permutation of 1..n, possibly with duplicates or gaps — find the missing
number, find all duplicates, find the first missing positive, find the corrupt pair.

The constraint is the signal. When values are bounded by the array's own length, the array can
substitute for a hash table and the problem drops to constant space.

**How to implement**

Walk the array. At each position, while the current value is in range and not already sitting
at its correct index, swap it there. Only advance once the position holds either its correct
value or a value that cannot be placed.

The inner loop is a `while`, not an `if`. A single swap may bring in another misplaced value
that also needs relocating, and using an `if` leaves elements stranded.

After the pass, a second sweep finds the answer: any index whose value does not match it
indicates a missing or duplicated number, depending on which the problem asks for.

The alternative encoding avoids swaps entirely by marking presence in place — negate the
entry at the index a value points to, and treat an already-negative entry as a duplicate. This
requires taking absolute values on every read, and it fails if zero or negatives can appear in
the input.

First missing positive is the same technique with values outside 1..n ignored, and the answer
is the first index whose value is wrong.

**Cost**

O(n) time, since each swap places at least one element permanently, and O(1) space.

## Sorting & Selection (Staples)

### Quickselect

**What it is**

Finding the kth smallest element without fully sorting.

Quicksort that recurses into only one side, because only one side can contain the answer.

**When to use it**

The kth largest or smallest element, or the top k when their order does not matter. Chosen
over a heap when k is large relative to n, and over sorting when only one rank is needed.

**How to implement**

Partition the array around a pivot so that smaller elements precede it and larger ones follow.
The pivot then sits at its final sorted index. Compare that index against k: if it matches,
the pivot is the answer; otherwise recurse into whichever side contains rank k, discarding the
other entirely.

Discarding one side is what turns O(n log n) into O(n). The work halves at each level, giving
n + n/2 + n/4 and so on, which sums to 2n.

Pivot choice determines the worst case. A fixed pivot degrades to O(n²) on sorted input, so
choose randomly, which makes adversarial input a matter of luck rather than construction. Say
that the worst case remains O(n²) and that the expected case is O(n).

Iterating rather than recursing is easy here, since the recursion is tail-shaped — narrow the
bounds in a loop instead.

For the top k as an unordered group, partition until the pivot lands at index k and return the
prefix without recursing further.

**Cost**

O(n) expected time, O(n²) worst case, O(1) space iteratively. It reorders the input, which
matters when the caller still needs the original.

### K-Way Merge

**What it is**

Merging k sorted sequences into one, using a heap to track the current head of each.

**When to use it**

Merging k sorted lists or arrays, finding the kth smallest element in a sorted matrix, or the
smallest range covering an element from each of k lists.

**How to implement**

Seed a min-heap with the first element of each sequence, tagged with which sequence it came
from and its position within it. Repeatedly pop the smallest, append it to the output, and
push the next element from that same sequence.

The heap holds at most k entries — one per sequence — rather than every element, which is what
keeps the space bounded and the comparisons cheap.

Push tuples of value, sequence index, and element index. The sequence index doubles as a
tiebreaker so that equal values never force a comparison of the underlying objects, which
would otherwise raise a type error for linked-list nodes.

The alternative is divide and conquer: merge pairs of sequences repeatedly, halving their
count each round. It reaches the same complexity without a heap, and is simpler when the
inputs are linked lists. Merging sequentially instead — folding each list into a growing
accumulator — is O(k) passes over an ever-longer list and is the approach to avoid.

**Cost**

O(N log k) where N is the total element count, with O(k) space for the heap.

## Stacks & Queues (Staples)

### Monotonic Queue

**What it is**

A deque kept in sorted order, giving the maximum or minimum of a sliding window in constant
amortized time.

**When to use it**

Sliding window maximum or minimum, and the DP transitions where a state's answer is the best
value within a moving range.

It exists because the fixed-size sliding window has no incremental update for maxima —
removing an element can change the maximum arbitrarily, unlike a sum.

**How to implement**

Maintain a deque of indices whose values are decreasing, for a maximum.

Before appending a new index, pop from the back while the value there is less than or equal to
the new value. Those elements can never be the maximum again, because the new element is both
larger and stays in the window longer.

Then pop from the front if the index there has fallen outside the window.

The front of the deque is the window's maximum at every step.

Store indices, not values, since the expiry check needs positions.

Each index is appended once and removed once, so the nested loop is linear overall — the same
amortized argument as the monotonic stack. For a minimum, reverse the comparison.

**Cost**

O(n) time overall, O(k) space for the window.

## Heaps & Priority Queues (Staples)

### Two Heaps

**What it is**

Splitting a set across a max-heap and a min-heap so that the median sits at the boundary.

**When to use it**

Running median from a data stream, and problems needing the middle element or a balanced split
of a growing set — sliding window median, IPO-style scheduling.

**How to implement**

A max-heap holds the lower half and a min-heap holds the upper half. In Python the max-heap is
a min-heap of negated values.

On insertion, push onto one heap by convention, then move its extreme element across to the
other, then rebalance if the sizes have diverged by more than one. Pushing and immediately
transferring is what guarantees the value lands in the correct half without comparing against
both roots.

Keep the sizes equal, or let the lower half hold one extra. The median is then the lower
half's root when the total is odd, or the average of the two roots when even. Fixing which
half may be larger removes an entire class of parity bugs.

For a sliding window median, elements must also be removed, which heaps do not support at
arbitrary positions. Use lazy deletion with a map of pending removals, purging only when the
stale element surfaces at a root, and track the effective sizes separately from the raw heap
lengths.

**Cost**

O(log n) per insertion, O(1) to read the median, O(n) space.

### Lazy Deletion

**What it is**

Leaving stale entries in a heap and discarding them when they surface, rather than removing
them in place.

The standard workaround for a priority queue with no decrease-key, which Python's `heapq`
lacks.

**When to use it**

Dijkstra, A*, and any algorithm that would otherwise update an element's priority in place.
Also any heap where elements can be invalidated by later events.

**How to implement**

When a value improves, push the new entry rather than locating and updating the old one. Both
now sit in the heap.

On popping, check whether the entry is current — for Dijkstra, whether the popped distance
matches the best recorded distance for that node — and skip it if not. Stale entries are
always worse than the current one, so they surface after it and are discarded harmlessly.

Where staleness cannot be checked from the entry itself, keep a counter of pending deletions
per value and discard while the root is marked for removal.

The heap can grow to hold one entry per edge rather than per node, so the space bound is O(E)
rather than O(V). This is why the binary-heap Dijkstra bound is O((V + E) log V).

**Cost**

O(log E) per operation, O(E) space. Asymptotically no worse than decrease-key for sparse
graphs, and far simpler to write.

## Design (Staples)

### LFU Cache

**What it is**

A fixed-capacity cache evicting the least *frequently* used entry, breaking ties by least
recently used.

**When to use it**

Asked directly, usually as the harder follow-up to LRU.

**How to implement**

Three structures. A map from key to value and frequency. A map from frequency to an ordered
collection of the keys at that frequency. A running minimum frequency.

A read increments the key's frequency, moving it from its current frequency bucket to the next
one. If the vacated bucket was the minimum and is now empty, the minimum increases by exactly
one — never more, which is what makes tracking it O(1) rather than requiring a search.

A write on a full cache evicts the oldest key in the minimum-frequency bucket, then inserts
the new key at frequency one and resets the minimum to one.

Each bucket must be ordered by recency to break ties, so an `OrderedDict` per frequency gives
both O(1) membership and O(1) oldest-item eviction.

The reset of the minimum to one on every insertion is easy to omit and produces evictions from
the wrong bucket.

**Cost**

O(1) for both read and write, O(capacity) space.

### Rate Limiter

**What it is**

Deciding whether a request is allowed, given a limit over a time window.

**When to use it**

Asked directly, and as a component in larger design questions.

**How to implement**

Several algorithms trade accuracy against memory.

The **fixed window** counts requests per discrete interval and resets at each boundary. It is
trivial and allows up to twice the limit across a boundary, which is its known flaw.

The **sliding window log** keeps a deque of timestamps, discarding those older than the window
before each check and admitting the request when the remaining count is under the limit.
Exact, at O(limit) memory per key.

The **token bucket** holds tokens that refill at a fixed rate up to a cap. A request consumes
one if available. Rather than refilling on a timer, compute tokens lazily on each request from
the elapsed time since the last one, which needs only two numbers per key. This permits short
bursts up to the bucket size while bounding the long-run rate, which is usually the desired
behaviour.

The **leaky bucket** drains at a fixed rate instead, smoothing bursts entirely rather than
permitting them.

Token bucket is the usual answer, being O(1) in both time and space per key while still
handling bursts sensibly. State is per key, so an eviction policy is needed to stop the key
map growing without bound.

**Cost**

Token bucket is O(1) time and O(1) space per key. The sliding window log is O(limit) space per
key.

### Data Stream Problems

**What it is**

Answering queries over a sequence that arrives incrementally and cannot be revisited.

**When to use it**

Any problem where the input is described as a stream, or where the API exposes an add method
alongside a query method.

**How to implement**

The constraint is that you cannot store everything and cannot re-read. The question is what
summary suffices.

Running aggregates such as count, sum, minimum, maximum, and mean need a fixed number of
variables. Variance needs a running mean and sum of squared deviations rather than the raw
values.

Running median needs two heaps. Moving averages over a fixed window need a deque plus a
running sum, adding the entering value and subtracting the leaving one.

Sampling uniformly from a stream of unknown length is reservoir sampling: keep the first k
elements, then for the nth element replace a random reservoir slot with probability k/n. Every
element ends equally likely, using O(k) space with no advance knowledge of the length.

Membership over a very large stream where a small false-positive rate is acceptable is a Bloom
filter — a bit array with several hash functions, which can report a false positive but never a
false negative.

Where an exact answer needs unbounded memory, say so and name the approximate alternative.
That trade is usually what the question is testing.

**Cost**

Varies by summary. The point is that all of them are O(1) or O(k) space rather than O(n).
