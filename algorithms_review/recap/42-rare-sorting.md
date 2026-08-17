## Sorting & Selection (Rare)

### Counting, Bucket, and Radix Sort

**What it is**

Sorts that beat the O(n log n) comparison bound by not comparing elements.

**When to use it**

Integers or fixed-length strings drawn from a bounded range. The bound of n log n applies only
to comparison sorts, and these escape it by using values as indices.

Rarely the intended answer on their own, but the bucketing idea appears constantly — most
usefully for top-k-frequent, where counts are bounded by n.

**How to implement**

**Counting sort** tallies occurrences of each value into an array indexed by value, then walks
that array emitting each value the recorded number of times. A prefix sum over the counts
gives each value's output position, which is what makes it stable.

**Bucket sort** distributes elements into buckets by range, sorts each bucket, then
concatenates. It is efficient only when the input is roughly uniform, since a skewed
distribution puts everything in one bucket.

**Radix sort** applies a stable counting sort to one digit at a time, least significant first.
Stability is essential — it is what preserves the ordering established by previous digits.

The reusable idea is bucketing by a bounded key. Grouping words by frequency into an array
indexed by count, then reading it downward, gives top-k-frequent in O(n) with no heap.

**Cost**

Counting sort is O(n + k) for value range k, and is only worthwhile when k is comparable to n.
Radix sort is O(d × (n + k)) for d digits. All need O(n + k) space.
