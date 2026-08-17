## 7. Stacks & Queues

### Stack — Matching and Nesting

**What it is**

Last in, first out. A Python list with `append` and `pop` is a stack.

The right structure whenever the most recent unresolved thing is the one you need next.

**When to use it**

Balanced brackets, expression parsing, undo semantics, and nested structures. Also for
converting recursion to iteration, where the stack replaces the call stack. The signal is
nesting, or a question about the most recent unmatched item.

**How to implement**

The matching pattern pushes opening symbols, and on a closing symbol checks that the stack
is non-empty and that its top is the matching partner before popping. Valid input leaves the
stack empty at the end, so both failure modes matter — a mismatched pop and a non-empty
finish. Keep a map from closer to opener rather than writing an if-chain.

Nested decoding, as in `3[a2[c]]`, pushes the accumulated string and the repeat count on
each opening bracket, resets the accumulators, and on the closing bracket pops and expands.

Iterative DFS pushes the start node then loops: pop, process, push unvisited neighbours.
This yields a different visit order than recursive DFS unless neighbours are pushed in
reverse.

Always check for emptiness before peeking or popping.

**Cost**

O(1) push and pop, O(n) space.

### Monotonic Stack

**What it is**

A stack kept in sorted order by popping everything that would violate the order before
pushing.

Each element is pushed once and popped once, so a loop that looks quadratic is linear.

**When to use it**

Next greater element, previous smaller element, and everything built on them — largest
rectangle in a histogram, trapping rain water, daily temperatures, stock spans.

The signal is wanting, for each element, the nearest element on one side satisfying a
comparison. That is precisely what this computes for every index in one pass.

**How to implement**

Decide the direction first. For next greater, keep a decreasing stack: while the new element
exceeds the top, pop, and the new element is the answer for each popped index. Then push the
new index.

Store indices rather than values. You almost always need the distance between positions, and
the value can always be looked up.

Elements still on the stack at the end have no answer, so initialise them to a sentinel.

Iterating right to left with the opposite comparison gives the previous-element variants.
Pick one direction and derive the rest rather than memorising four templates.

Largest rectangle in a histogram works because each bar's rectangle extends until a strictly
shorter bar on each side, and a monotonic increasing stack finds both boundaries in one pass.
Push a sentinel zero at the end so the stack fully drains.

**Cost**

O(n) time by the amortized argument above, O(n) space.

### Queue and Deque

**What it is**

First in, first out. `collections.deque` gives O(1) append and pop at both ends.

**When to use it**

BFS, level-order traversal, and anything processing items in arrival order. Also a sliding
window over a sequence, where you add on the right and drop on the left.

**How to implement**

Use `deque`, never a plain list. `list.pop(0)` is O(n) because it shifts every element,
which silently turns an O(V+E) BFS into O(V²). `popleft` and `appendleft` are the constant-
time front operations.

For level-by-level processing, capture the queue's length before the inner loop and iterate
exactly that many times. That snapshot is what separates one level from the next, and it is
how you answer questions about how many levels there are or what sits on each.

A deque doubles as a stack, so you rarely need both structures in one solution.

**Cost**

O(1) at both ends, O(n) space.

> **Continues in:** *Interview Staples* — monotonic queue for sliding window maximum.
