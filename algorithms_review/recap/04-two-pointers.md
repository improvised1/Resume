## 4. Two Pointers & Sliding Window

### Two Pointers — Converging

**What it is**

Two indices starting at opposite ends of a sorted sequence and moving toward each other.

Each step discards one candidate permanently, so the whole scan is linear.

**When to use it**

Sorted input, or input you may sort, plus a target relationship between pairs. Covers
two-sum on a sorted array, three-sum, container with most water, trapping rain water, and
palindrome checks.

**How to implement**

Start one index at 0 and the other at the last position, looping while they have not met.
Compare the current pair against the target and move whichever pointer can improve the
situation — if the sum is too small, advance the low pointer, since that is the only way to
increase it; if too large, retreat the high pointer.

Correctness rests on the discarded element being unable to pair with anything better, which
is exactly why the input must be sorted.

Three-sum sorts, fixes the first element in an outer loop, and runs two pointers over the
remainder for O(n²). Skip duplicate values at both the fixed index and the pointers, or the
output contains duplicate triples.

Trapping rain water moves whichever side has the smaller wall while tracking the maximum
seen on each side, because water above a bar is bounded by the smaller of the two maxima.

**Cost**

O(n) for the scan, O(n log n) overall if a sort was needed, O(1) space.

### Two Pointers — Read/Write Cursor

**What it is**

Two indices moving the same direction at different speeds — a fast reader and a slow writer.

**When to use it**

In-place filtering, compaction, or deduplication. Unlike the converging form this needs no
sorting, and the pointers never meet.

**How to implement**

The write cursor starts at 0 while the read cursor scans every element. When an element
should be kept, assign it to the write position and advance the writer; always advance the
reader. The final write position is the new length, and everything past it is stale.

To keep at most k duplicates, compare against the element k positions back from the writer
rather than against the immediately preceding element. That handles the general case in one
line.

**Cost**

O(n) time, O(1) space.

### Sliding Window — Fixed Size

**What it is**

A window of constant width slid across the sequence, with its aggregate updated
incrementally rather than recomputed.

**When to use it**

Anything phrased as every subarray of length k. The signal is a nested loop whose inner loop
always runs exactly k times.

**How to implement**

Build the aggregate for the first k elements, then for each subsequent position add the
entering element and remove the leaving one. That O(1) update in place of an O(k)
recomputation is the entire optimisation.

Sums are trivial this way; maxima are not, because removing an element can change the
maximum arbitrarily. That is why the window-maximum problem needs a monotonic queue.

For character counts, maintain a `Counter` and delete keys when they reach zero so that
comparing counter sizes stays meaningful.

**Cost**

O(n) time, O(k) space for the window state.

### Sliding Window — Variable Size

**What it is**

A window whose ends move independently: the right expands, and the left contracts whenever
the window becomes invalid.

**When to use it**

Longest or shortest subarray satisfying a condition, where the condition gets worse as the
window grows and better as it shrinks. That monotonicity is a precondition — without it the
technique is simply incorrect.

Longest substring without repeats, minimum window substring, and longest substring with at
most k distinct characters all fit.

**How to implement**

The skeleton never varies. Expand the right edge by one and update the window state to
include the new element. While the window is invalid, shrink from the left, updating state
to remove that element. After the shrink loop the window is valid, so record the answer
there.

For longest, record after shrinking. For shortest, record inside the shrink loop, since
every valid window you are about to leave is a candidate.

The window state is usually a `Counter` plus a scalar summarising validity — a running count
of how many required characters are still missing, for instance. Maintaining that scalar
incrementally keeps the validity check O(1) instead of O(alphabet).

Each index enters and leaves the window at most once, so the nested loop is still linear.

**Cost**

O(n) time, O(k) space for the window state.

### Floyd's Tortoise and Hare

**What it is**

Two pointers advancing at different rates, so that a cycle makes the fast one lap the slow
one.

Not restricted to linked lists — it applies to any implicit next-state function.

**When to use it**

Detecting a cycle in a linked list or a state sequence, finding a list's middle in one pass,
or finding a duplicate number by treating each value as a pointer to an index.

**How to implement**

For cycle detection, advance the slow pointer one step and the fast pointer two. If the fast
pointer or its successor becomes null there is no cycle; if the two ever refer to the same
node, there is.

To find the cycle's start, reset one pointer to the head after they meet and advance both
one step at a time — they meet at the entry point. The proof is modular arithmetic on the
lap distance, which is worth knowing is provable without reconstructing it.

For the middle of a list, the slow pointer is at the midpoint when the fast pointer reaches
the end. With even lengths the loop condition decides which of the two middles you land on,
so check it against what the problem expects.

**Cost**

O(n) time, O(1) space. The constant space is the reason to prefer it over a seen-set.

> **Continues in:** *Interview Staples* — monotonic queue for sliding window maximum.
> Palindrome expansion lives in *Strings*.
