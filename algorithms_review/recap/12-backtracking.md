## 12. Backtracking

### Backtracking

**What it is**

Building a candidate solution incrementally and abandoning a branch as soon as it cannot work.

DFS over a decision tree, with the defining feature that each choice is undone before the
next is tried.

**When to use it**

Problems asking you to find all, generate every, or count the ways where the ways must
actually be constructed. Also constraint satisfaction — sudoku, N-Queens, word search.

Check the constraints first, since this is exponential and needs n of roughly 20 or less. If
the problem asks only for a count or an optimum, dynamic programming is usually the better
tool.

**How to implement**

The skeleton never changes:

- If the current partial solution is complete, record a copy of it and return.
- Otherwise, for each candidate choice at this position: skip it if it violates a constraint,
  apply it, recurse, then undo it.

Copy when recording. Appending the working list itself stores a reference that later
mutations will corrupt, which is the most common bug in this family.

The undo must exactly mirror the apply — append and pop, add and remove, mark and unmark.
Passing an immutable extended value instead avoids undo entirely at the cost of allocation,
which is fine for small inputs and easier to get right under pressure.

**Cost**

Time is the number of nodes in the decision tree times the work per node, typically
O(n · 2ⁿ) or O(n · n!). Space is O(depth) for recursion plus the output, which usually
dominates.

### Subsets, Permutations, Combinations

**What it is**

The three canonical shapes, differing only in what the loop at each level iterates over.

**When to use it**

Power sets, arrangements, k-selections, and combination-sum problems.

**How to implement**

For subsets, each index is a choice to include the element or not. Every node in the tree is
a valid answer, so record at every node rather than only at leaves, giving 2ⁿ results.

For permutations, each position tries every element not already used, tracked with a boolean
array or by swapping elements into place, giving n! results.

For combinations, the loop starts at the current index rather than at zero, which prevents
reusing earlier elements and eliminates orderings already seen. That start index is the
entire mechanism. Allowing reuse, as in combination sum, means recursing with the same index
instead of the next one.

Duplicates in the input need sorting first, then skipping a candidate within a loop when it
equals the previous one and the previous one was not used at this level. This is fiddly and
worth rehearsing.

**Cost**

Subsets O(n · 2ⁿ), permutations O(n · n!), combinations O(k · C(n,k)).

### Grid Backtracking — Word Search

**What it is**

Backtracking where the decision tree is movement through a 2D grid.

**When to use it**

Word search, path enumeration, and puzzle filling. It differs from grid BFS/DFS in that cells
must be un-marked, because a cell excluded from one path may belong to another.

**How to implement**

From each starting cell, DFS in all four directions matching one character per step.

Mark the current cell as used before recursing and restore it afterwards. Overwriting the
cell with a sentinel and restoring it is the standard trick and needs no extra structure.

Fail fast by returning as soon as the current cell does not match, before recursing.

For many target words, build a trie and walk it alongside the grid, pruning whenever the
current path is not a prefix of any word. Without that pruning, searching k words costs k
independent traversals.

**Cost**

O(rows × cols × 4^L) for word length L before pruning, and pruning is what makes it viable.

### Pruning and Constraint Satisfaction — N-Queens

**What it is**

Cutting branches that cannot lead to a solution.

The difference between a backtracking solution that passes and one that times out.

**When to use it**

Always, once the brute-force shape is correct. Get correctness first, then prune.

**How to implement**

Feasibility pruning abandons a branch as soon as a constraint is violated rather than at the
leaf, and checking early is the whole point. Bound pruning stops when the best possible
completion of a branch cannot beat the current best.

Ordering matters: trying the most constrained choice first collapses the tree fastest. In
sudoku, that means filling the cell with the fewest candidates.

Symmetry breaking fixes an arbitrary choice among equivalent ones — restricting N-Queens'
first row to half the columns halves the work.

N-Queens specifically tracks attacked columns and both diagonals in three sets rather than
rescanning the board. A cell's diagonals are identified by `r + c` and `r - c`, so the
conflict check becomes three set lookups.

**Cost**

Pruning does not change the worst-case bound, but changes practical runtime by orders of
magnitude.

> **Continues in:** *Rare* — meet in the middle.
