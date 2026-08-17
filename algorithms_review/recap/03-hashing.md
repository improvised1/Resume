## 3. Hashing & Counting

### Hash Map / Hash Set

**What it is**

A structure mapping keys to values with average O(1) insert, lookup, and delete.

Python's `dict` and `set`. The most broadly useful structure in the genre, because it
removes the linear scan from almost any search.

**When to use it**

Any time you would otherwise scan a list to check membership — that scan is the O(n) factor
a hash map eliminates. The signal is a nested loop whose inner loop only searches.

**How to implement**

You use `dict`, `set`, `defaultdict`, or `Counter` rather than implementing one. Keys must
be immutable and hashable, so tuples work and lists do not; freeze a list into a tuple when
you need it as a key. `defaultdict(list)` removes the check-then-initialise boilerplate.

The complement pattern covers pair-finding. For two-sum, store what you have already seen
and look up the complement of the current element, which gives a single pass with no
sorting.

The seen-set pattern covers traversal. Record what you have visited and check membership
before processing. In BFS, mark on enqueue rather than on dequeue — marking late lets the
same node be queued many times before it is ever recorded. For deduplication that preserves
order, iterate and keep first occurrences, since a set alone does not preserve order.

Hash maps degrade to O(n) per operation under adversarial key collisions, which is the
honest worst-case answer even though it rarely occurs in practice.

**Cost**

Average O(1) insert, lookup, and delete, worst case O(n). O(n) space, which is the trade
being made. Iteration order is insertion order in modern Python, which is not the same as
sorted.

### Frequency Counting

**What it is**

Counting occurrences, then answering the question from the counts rather than the data.

**When to use it**

Questions about most common, appears more than k times, or whether two collections can be
rearranged into each other — anything where element identity matters but position does not.

**How to implement**

`Counter(iterable)` builds the map in one pass, and `most_common(k)` often returns the whole
answer directly. Counters compare as multisets, so `Counter(a) == Counter(b)` is an anagram
check.

For a fixed small alphabet, a 26-length list is faster than a dict and can be compared with
a single `==`.

The general shape is count-then-decide: one pass to build the counts, a second pass over
either the data or the counts to produce the answer.

For the k most frequent, do not sort the entire counter. Use a heap of size k, or bucket by
count — counts are bounded by n, so bucketing is O(n).

**Cost**

O(n) to build, O(1) per lookup, O(u) space for u unique elements.

### Bucketing by Canonical Key

**What it is**

Mapping each element to a canonical form, then grouping the elements that share it.

**When to use it**

Grouping anagrams, finding duplicate files, or any "which of these are equivalent" question.
The signal is comparing every element against every other to test some equivalence, which
collapses from O(n²) to O(n) once you can compute a key.

**How to implement**

Choose a key that is identical for equivalent items and different otherwise. That choice is
the actual problem. Anagrams key on the sorted characters or on a 26-length count tuple;
shifted strings key on the sequence of gaps between letters; grid shapes key on coordinates
normalised against the shape's top-left corner.

Accumulate into a `defaultdict(list)` keyed by the canonical form. The count tuple beats
sorting when strings are long, at O(len) against O(len log len).

**Cost**

O(n × k) where k is the cost of computing one key, and O(n) space.
