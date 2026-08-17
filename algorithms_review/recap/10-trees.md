## 10. Trees

### Tree Representation and Terminology

**What it is**

Nodes with children and no cycles. A binary tree caps children at two.

Three terms worth being exact about: height is the longest downward path from a node, so a
leaf has height 0; depth is the distance from the root; balanced means the two subtrees'
heights differ by at most one at every node.

**When to use it**

When the input is a tree, and also whenever a problem decomposes into independent
sub-problems that combine at a parent — the tree may be implicit.

**How to implement**

A node holds a value and child references. Trees supplied as arrays use heap indexing.

A complete tree is filled left to right with only the last level partial, which is what makes
array storage work.

Balance is what buys O(log n). An unbalanced BST degrades to a linked list, and every "why
is this O(n)" answer in this family traces back to that. Recursion depth equals tree height,
so a degenerate tree can also overflow the Python stack.

**Cost**

O(n) space. Operations are O(height), meaning O(log n) balanced and O(n) worst case.

### Tree Traversals — Pre-order, In-order, Post-order

**What it is**

Visiting every node depth-first, in one of three orders.

Pre-order is node, left, right. In-order is left, node, right. Post-order is left, right,
node. They differ only in when the node itself is processed relative to its children.

**When to use it**

Pre-order for copying or serialising, since the root arrives first and the tree can be
rebuilt top-down. In-order for BSTs, where it emits values in sorted order. Post-order when
a node's answer depends on its children's answers — heights, sums, deletion, most tree DP.

**How to implement**

Recursively, each is three lines, and the order of those lines is the only difference.

Iterative pre-order uses a stack: pop, process, then push right before left so that left
comes off next.

Iterative in-order walks left while pushing nodes; when it can go no further it pops,
processes, and moves to that node's right child. This is the one worth practising, since it
is the standard BST-iterator implementation.

Iterative post-order is easiest as the pre-order variant with children pushed in the opposite
order, then reversing the output — far simpler than the two-stack or visited-flag versions.

**Cost**

O(n) time, O(height) stack space.

### Level-Order Traversal (BFS)

**What it is**

Visiting nodes level by level using a queue.

**When to use it**

Anything phrased per level — level averages, right-side view, minimum depth, zigzag order.
Minimum depth in particular, since BFS finds it without exploring the whole tree.

**How to implement**

Queue the root, then while the queue is non-empty snapshot its length and process exactly
that many nodes, enqueuing their children. Each snapshot is one level.

Zigzag is the same traversal with alternate levels reversed on output; reversing the
traversal itself is the wrong approach. Right-side view is the last node of each level.
Minimum depth is the first level containing a leaf, and can return immediately.

**Cost**

O(n) time. Space is O(w) for the maximum width, which reaches n/2 at the bottom level of a
full tree, so O(n).

### Binary Search Tree (BST)

**What it is**

A binary tree where every left-subtree value is smaller and every right-subtree value is
larger, at every node.

**When to use it**

Ordered data with insertion and deletion. In Python you would normally reach for a
`SortedList` instead, so the value here is in the invariant rather than the implementation.

**How to implement**

Search compares and descends, in O(height). Insert searches until it falls off the tree and
attaches there.

Validation has a classic trap: checking only that a node sits between its immediate children
is wrong, because a node deep in the left subtree can still exceed the root. Pass an allowed
range down and narrow it at each step.

Deletion has three cases. A node with no children is simply removed. A node with one child
is replaced by that child. A node with two children takes the value of its in-order
predecessor, the maximum of the left subtree, or its successor, the minimum of the right
subtree — then that node is deleted, which by construction has at most one child.

Finding a node's successor without deleting: if it has a right child, the successor is the
leftmost node of that subtree; otherwise it is the lowest ancestor whose left subtree
contains the node.

**The in-order-is-sorted property** is the most useful fact about BSTs, and what most BST
problems actually rest on. In-order traversal emits values in ascending order.

For the kth smallest, traverse in-order with a counter and stop at k, giving O(height + k)
rather than traversing everything and indexing into a list. For validation, track the
previously visited value and assert strict increase, which is simpler than range-passing and
harder to get wrong. When two nodes have been swapped by mistake, the in-order sequence
contains either one or two descents, and the first descent's left element and the last
descent's right element are the culprits.

**Cost**

All operations O(height): O(log n) balanced, O(n) degenerate. A full in-order traversal is
O(n) time and O(height) space, often far less with early exit.

### Tree DFS — Post-order Aggregation

**What it is**

Recursing into both children, then combining their returned values into this node's answer.

Post-order by nature, since children must resolve before the parent can.

**When to use it**

Essentially every non-traversal tree question — height, diameter, balance checking, subtree
sums, path sums, LCA, most tree DP.

**How to implement**

Decide what one call returns before writing the body, and state it as a sentence: "returns
the height of this subtree". The base case and the combination step both follow
mechanically. Skipping this step is what makes tree recursion feel hard.

The base case is almost always a null node returning an identity value — 0 for heights and
counts, negative infinity for maxima, true for universal conditions.

When the answer differs from the return value, use two channels: return what the parent
needs, and update a `nonlocal` best separately. Diameter is the canonical case, where each
call returns its height but records the sum of its two child heights against a running best.
Trying to make one value do both jobs is the usual mistake.

Deep trees need the recursion limit raised or an iterative rewrite.

**Cost**

O(n) time, since each node is visited once. O(height) stack space.

### Lowest Common Ancestor (LCA)

**What it is**

The deepest node having both target nodes as descendants.

**When to use it**

Distance between two nodes, path-between-nodes questions, and hierarchy queries.

**How to implement**

In a BST, descend from the root: if both targets are smaller go left, if both are larger go
right, and the moment they split, that node is the LCA. O(height) and no recursion needed.

In a general binary tree, recurse. Return the node itself if it is one of the targets,
otherwise recurse both sides. If both sides return non-null this node is the LCA; if only one
does, propagate it upward. This is concise but assumes both targets exist in the tree.

With parent pointers, walk both nodes to the root collecting ancestors and take the first
shared one, or equalise depths and step upward together.

**Cost**

O(n) in general, O(height) for a BST, O(height) space.

### Serialize / Deserialize a Tree

**What it is**

Converting a tree to a string and back.

**When to use it**

Asked directly, or as a subroutine for comparing or hashing subtrees.

**How to implement**

Pre-order with explicit null markers is the standard answer. Emit the value, then recurse
both children, emitting a sentinel for null. Those null markers are what make the encoding
unambiguous — without them a single traversal cannot be inverted.

Deserialise by consuming tokens in the same order with an iterator, where each call takes one
token: a null sentinel returns null, and anything else builds the node and recurses for its
two children. The consumption order mirrors the emission order, so no index bookkeeping is
needed.

Level-order with nulls also works and is easier to eyeball, but produces longer output.
In-order alone is not invertible, even for a BST, without extra assumptions.

**Cost**

O(n) in both directions, O(n) output size.

### Trie / Prefix Tree

**What it is**

A tree where each edge is a character, so each path from the root spells a prefix.

**When to use it**

Prefix queries — autocomplete, "does any word start with this", word search over a
dictionary. The signal is that you would otherwise scan every word to test a prefix.

**How to implement**

A node holds a dict from character to child node, plus a boolean marking the end of a word.
Insert walks the characters creating missing children, then marks the final node.

Search walks the characters and fails on a missing child. Full-word search additionally
checks the end-of-word flag, and prefix search does not — that flag is the only difference
between the two operations.

A wildcard character that matches anything turns the walk into a DFS branching over all
children at that position.

Pairing a trie with grid DFS solves multi-word search efficiently: walk the grid and the trie
together and prune the moment the current path is not a prefix of any word. That pruning is
the entire reason to build the trie. Storing the complete word on the terminal node saves
rebuilding it from the path.

**Cost**

Insert and search are O(L) for word length L, independent of dictionary size, which is the
payoff. Space is O(total characters), and a dict per node is not cheap.

> **Continues in:** *Rare* — N-ary trees. Range-query trees live in *Arrays & Sequences*.
> Balanced-BST internals are *Dismissed*.
