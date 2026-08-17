## Greedy & Intervals (Rare)

### Sweep Line

**What it is**

Sorting events by coordinate and processing them in order while maintaining a running state.

**When to use it**

Geometry over intervals or rectangles — skyline problems, rectangle area union, counting
overlaps, segment intersection. The generalisation of the interval-scheduling event trick to
problems needing more than a running count.

**How to implement**

Convert each object into events at its boundaries — a start event and an end event — then sort
all events by coordinate.

Process in order, updating an active set. The state needed depends on the question: a counter
suffices for maximum overlap, while a multiset or heap of active heights is needed when the
answer depends on the extreme active value.

Tie-breaking at equal coordinates is where these problems are won or lost. Decide explicitly
whether starts precede ends, since it determines whether touching objects count as
overlapping.

The skyline problem is the canonical case. Buildings become a start event carrying the height
and an end event removing it; a max-heap of active heights is maintained, and whenever the
maximum changes after processing a coordinate, a key point is emitted. Lazy deletion handles
removal, since heaps cannot delete from the middle.

Rectangle area union sweeps one axis while maintaining the total covered length on the other,
usually with a segment tree.

**Cost**

O(n log n), dominated by sorting the events, with O(n) space.
