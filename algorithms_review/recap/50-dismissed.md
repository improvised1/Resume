# PART 5 — DISMISSED

Named with the reason a better option always exists. Not study material — a decision aid, so
that a half-remembered name resolves in seconds rather than costing thought mid-problem.

## Balanced Binary Search Trees (Dismissed)

**AVL tree** — a BST rebalanced by rotations after every insertion, keeping the subtree heights
within one. Superseded because you call an ordered-map library rather than implementing one,
and Python has no such implementation to reason about. Know the invariant, not the rotations.

**Red-black tree** — a BST kept balanced by colour rules rather than explicit heights. What
`std::map` and `TreeMap` actually are, and therefore exactly what you never write. The five
insertion cases have no application in a Python interview.

**Splay tree** — a BST that moves each accessed node to the root, giving O(log n) amortized but
O(n) worst case. Superseded by a plain hash map when the point is caching recently used items,
and by an ordered map when the point is ordering.

**Treap** — a BST kept balanced by assigning random priorities and maintaining a heap property
on them. Simpler to implement than a red-black tree, which matters only if you were going to
implement one.

**B-tree** — a multi-way search tree minimising disk seeks by packing many keys per node. A
database and filesystem structure, where the cost model is block reads. That cost model does
not apply in an interview.

For all of these, the operative fact is that Python's standard library has no balanced tree at
all. The practical substitutes are `SortedList` where available, a heap when only the extreme
matters, or a sorted list with `bisect` when insertions are rare.

## Sorting (Dismissed)

**Bubble, selection, and insertion sort** — the O(n²) comparison sorts. You call `sorted()`.
Insertion sort is the only one with a genuine niche, being fast on nearly-sorted input, and
Timsort already uses it internally for exactly that reason.

**Heapsort** — sorts by building a heap and repeatedly extracting the minimum. O(n log n) with
O(1) space, but unstable and with poor cache behaviour, so it loses to Timsort in practice. The
heap itself is Core; sorting with it is not.

**Quicksort** — partition-based sorting, O(n log n) expected and O(n²) worst case. You call
`sorted()`. Its partition step remains useful in two places that are not dismissed: quickselect
and Dutch national flag.

## Compression (Dismissed)

**Huffman coding** — builds an optimal prefix code by repeatedly merging the two least frequent
symbols using a min-heap. A genuinely elegant algorithm and a standard data-structures exercise,
with essentially no presence in coding interviews. The min-heap technique it teaches is covered
by the heap entries.

## Graphs (Dismissed)

**Fibonacci-heap Dijkstra** — improves the bound to O(V log V + E) by supporting decrease-key in
constant amortized time. Nobody implements a Fibonacci heap; the constants are bad enough that a
binary heap usually wins in practice. Quote the binary-heap bound, and use lazy deletion.

**Min-cost max-flow, and network flow generally** — Ford–Fulkerson, Edmonds–Karp, Dinic's. A
substantial and genuinely useful body of theory that essentially never appears in coding
interviews. The problems that reduce to flow are not recognisable as such under time pressure.

**Heavy-light decomposition and link-cut trees** — structures for path queries on trees.
Competitive programming only.

**A\*** — Dijkstra guided by a heuristic estimate of the remaining distance. Genuinely useful in
pathfinding, but interview grids rarely have a heuristic worth the added complexity, and plain
BFS or Dijkstra is the expected answer.

## Strings (Dismissed)

**Manacher's algorithm** — finds all palindromic substrings in O(n) by reusing symmetry around a
running centre. The O(n²) expand-around-centre approach is short, easy to get right, and fast
enough for interview constraints. The complexity gap is real and almost never binding.

**Suffix automaton and suffix tree** — structures encoding every substring, supporting powerful
queries in linear time. Both are long to implement and hard to get right under pressure. A
suffix array is the accessible version, and even that is Rare.

**Aho–Corasick** — matches many patterns at once by building a trie augmented with failure
links, essentially KMP generalised. The interview version of multi-pattern matching is a trie
plus DFS with pruning, which is covered in the Trie entry.
