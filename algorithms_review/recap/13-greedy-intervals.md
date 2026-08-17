## 13. Greedy & Intervals

### Greedy and the Exchange Argument

**What it is**

Building a solution by always taking the locally best option and never reconsidering.

Fast and simple when it works, and silently wrong when it does not, which is why the
justification matters more here than anywhere else.

**When to use it**

When a local choice is provably safe, meaning there is always an optimal solution containing
it. Scheduling, interval selection, coin systems, assignment problems. The signal is that
sorting the input by some key makes the answer obvious in one pass.

**How to establish it works**

The exchange argument. Assume an optimal solution that differs from your greedy choice, then
show you can swap the greedy choice in without making the solution worse. Some optimal
solution therefore contains it, and induction carries the rest.

Concretely: if greedy takes the interval ending earliest and the optimum takes a different
first interval, swapping in the earlier-ending one leaves at least as much room, so greedy is
safe.

If that argument cannot be made, greedy is probably wrong. The standard counterexample is
coin change with denominations 1, 3, and 4 targeting 6 — greedy takes 4+1+1 while the optimum
is 3+3. That is why coin change is a DP problem.

**How to implement**

Sort by the right key, then take a single pass maintaining minimal state. Choosing that key
is the problem.

**Cost**

Usually O(n log n) dominated by the sort, then O(n) for the sweep, with O(1) extra space.

### Merge Intervals

**What it is**

A family of problems over start-end pairs, solved by sorting and then sweeping.

**When to use it**

The input is a list of ranges — meetings, bookings, time windows, numeric spans. Recognising
the shape is most of the work, since the technique is always the same.

**How to implement**

To merge overlapping intervals, sort by start and walk the list holding a current interval.
If the next interval begins at or before the current end, extend the current end to the
maximum of the two ends; otherwise push the current interval and start a new one. Push the
last interval after the loop, since forgetting it is the standard bug.

Use the maximum when extending. The next interval can be entirely contained within the
current one, and taking its end blindly shrinks the range.

Inserting into a sorted, non-overlapping list is three phases in one pass: emit everything
ending before the new interval starts, merge everything that overlaps it by taking the
minimum of starts and maximum of ends, then emit the rest. No sort is needed, so it is O(n).

Whether two intervals sharing an endpoint count as overlapping is a decision, not a given.
For meeting rooms they do not, since one ends as the other begins; for merging ranges they
usually do.

**Cost**

O(n log n) for merging, dominated by the sort. O(n) for inserting into an already-sorted list.

### Interval Scheduling / Activity Selection

**What it is**

The optimisation problems over intervals — how many fit, how many must go, how many resources
are needed.

**When to use it**

Meeting rooms, non-overlapping selection, resource allocation, calendar conflicts.

**How to implement**

For the maximum number of non-overlapping intervals, sort by end time and greedily take any
interval starting at or after the last taken end. Sorting by end is what makes greedy
correct, since finishing earliest leaves the most room. Sorting by start is the classic wrong
answer.

The minimum number of removals needed to make intervals non-overlapping is the complement:
the total minus that maximum.

Maximum concurrent intervals, equivalently the minimum number of meeting rooms, has three
equivalent solutions:

- **Sweep line** — turn each interval into a `+1` event at its start and a `-1` at its end,
  sort the events, and track a running sum whose peak is the answer. Process ends before
  starts at equal times when touching intervals do not conflict.
- **Two sorted arrays** — sort starts and ends separately, then walk both with two pointers,
  incrementing on a start and decrementing on an end.
- **Min-heap of end times** — sort by start, and for each interval pop every meeting that has
  already ended before pushing this one. The heap size is the number of rooms in use.

Intersecting two interval lists that are both already sorted is a two-pointer walk. The
overlap is the maximum of the starts to the minimum of the ends, valid only when that start
does not exceed that end, and you advance whichever interval ends first.

**Cost**

O(n log n) throughout, dominated by sorting, with O(n) space for the event and heap variants.

> **Continues in:** *Rare* — sweep line as a general technique.
