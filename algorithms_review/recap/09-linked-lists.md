## 9. Linked Lists

### Linked List Traversal and Dummy Heads

**What it is**

A chain of nodes each pointing to the next, with no indexing, no length, and no way back.

**When to use it**

When the problem hands you one. You would rarely choose the structure otherwise — the O(1)
insertion is real, but the O(n) access usually costs more than it saves.

**How to implement**

The dummy head is the highest-value habit here. Allocate a throwaway node before the real
head, build from there, and return its `next` at the end. This removes every "what if we
modify the first node" special case.

Two-pass solutions walk once to measure the length and again to act. They are simple and
usually acceptable.

The one-pass alternative uses a gap. To find the nth node from the end, advance a lead
pointer n steps, then move both pointers until the lead falls off; the trailing pointer is
then in position. Combined with a dummy head, removing the actual head needs no special case.

Draw the pointers before writing. Every bug in this family is a lost reference — reassign
`next` before saving what it pointed at and the rest of the list is gone.

**Cost**

O(n) traversal, O(1) space for the pointer techniques.

### In-Place Linked List Reversal

**What it is**

Reversing the direction of every `next` pointer without allocating new nodes.

**When to use it**

Explicit reversal, reversing a sub-range, reversing in groups of k, palindrome checks on a
list, and reordering.

**How to implement**

Three pointers: a previous pointer starting at null, a current pointer at the head, and a
temporary. Each step saves the current node's successor, points the current node's `next`
back at the previous node, then advances both the previous and current pointers. When the
current pointer falls off the end, the previous pointer is the new head.

The saved successor is the whole trick — without it there is no way to advance after
rewiring.

Reversing a sub-range reverses that segment, then reconnects: the node before the range
points at the new segment head, and the old segment head points at the remainder. Keeping a
reference to the node before the range is where the dummy head earns its place again.

The recursive version recurses to the end and rewires on the way back up. It is elegant but
costs O(n) stack and will hit the recursion limit on a long list.

**Cost**

O(n) time, O(1) space iteratively.

### Merge Two Sorted Lists

**What it is**

The merge step applied to nodes rather than array slots.

**When to use it**

Merging two sorted lists, and as the base case for merging k of them.

**How to implement**

A dummy head plus a tail cursor. Compare the two heads, splice the smaller onto the tail,
then advance that input and the tail.

When one input empties, attach the remaining chain wholesale rather than walking it.

Relinking existing nodes is O(1) space, while building new nodes costs O(n) and is usually
unnecessary.

**Cost**

O(n + m) time, O(1) extra space.

> Cycle detection and finding the middle live in *Two Pointers & Sliding Window*. LRU Cache,
> which pairs a doubly linked list with a hash map, lives in *Design*.
