## 11. Graphs

### Graph Representation — Adjacency List and Matrix

**What it is**

Vertices connected by edges, which may be directed or undirected and weighted or unweighted.

A DAG is a directed graph with no cycles, which is the precondition for topological sort.

**When to use it**

Given explicitly as edges or an adjacency structure — but more valuably, recognised
implicitly. A grid is a graph where cells are nodes and adjacency is edges. A word ladder is
a graph where words are nodes and one-letter changes are edges. A dependency list is a graph.
Most graph problems arrive disguised this way.

**How to implement**

An adjacency list, a `defaultdict(list)` mapping node to neighbours, is the default choice.
It costs O(V + E) space, and iterating a node's neighbours is proportional to its degree.

An adjacency matrix is a V×V grid costing O(V²) space with O(1) edge lookup, worth it only
for dense graphs or when constant-time edge queries are needed.

An implicit representation has no structure at all — a function generates neighbours on
demand. This is what grids and state-space searches use, and it avoids materialising a graph
that may be enormous.

Build undirected graphs by adding both directions; forgetting the reverse edge is the most
common setup bug. Edge-list input almost always wants converting to an adjacency list first.

**Cost**

Adjacency list O(V + E) space. Matrix O(V²) space with O(1) lookup.

### Depth-First Search (DFS)

**What it is**

Depth-first traversal with a visited set to prevent revisiting.

The visited set is the only real difference from tree DFS — trees cannot revisit, graphs can.

**When to use it**

Connectivity, connected components, cycle detection, path existence, flood fill — any
exhaustive exploration where shortest path is not required.

**How to implement**

Recursively, mark visited then recurse into each unvisited neighbour. Iteratively, use an
explicit stack and push unvisited neighbours, which is necessary in Python whenever the graph
might be deep.

Mark visited when you push or enter, not when you pop, or a node can be queued many times
before it is ever marked.

Counting components loops over all nodes and runs a full DFS from each unvisited one,
incrementing a counter. That outer loop is what catches disconnected pieces.

Passing state down — the current path, depth, or accumulated sum — is how most variants work.

**Cost**

O(V + E) time. O(V) space for the visited set, plus O(V) worst-case stack.

### Breadth-First Search (BFS)

**What it is**

Level-by-level traversal with a queue.

On an unweighted graph, the first time you reach a node is via a shortest path.

**When to use it**

Shortest path on unweighted graphs, minimum number of steps, minimum transformations. The
distinction that matters is BFS for shortest and DFS for existence — using DFS for a
shortest-path question is a correctness error, not a performance one.

**How to implement**

Queue the start and mark it visited, then loop: dequeue, process, enqueue unvisited
neighbours and mark them visited on enqueue.

Track distance either by storing it alongside each node in the queue, or by processing a
whole level at a time using the queue-length snapshot.

Multi-source BFS seeds the queue with every starting node at distance 0, then runs normally.
This computes the distance to the nearest source for all nodes in a single pass, and it is
the trick behind rotting oranges, walls-and-gates, and nearest-zero problems. It is strictly
better than running BFS once per source.

Bidirectional BFS searches from both ends and meets in the middle, roughly halving the
explored depth on word-ladder-style problems.

**Cost**

O(V + E) time, O(V) space.

### Flood Fill / Grid Traversal

**What it is**

Treating a 2D grid as an implicit graph and running DFS or BFS over it.

**When to use it**

Counting regions, flood fill, shortest path through a maze, and spreading or infection
simulations.

**How to implement**

Neighbours are the four or eight adjacent cells, bounds-checked before every access.

Counting islands iterates every cell, and on finding an unvisited land cell increments the
count and flood-fills the entire region so it is never counted again. The fill can be DFS or
BFS with no difference to correctness.

Mark visited either with a separate set or by mutating the grid in place, overwriting land
with water. Mutating is O(1) space but destroys the input.

Shortest path through a maze must be BFS. Region counting can be either. Spreading problems
are multi-source BFS where the answer is the number of levels processed.

**Cost**

O(rows × cols) time, and the same for space unless you mutate in place.

### Cycle Detection

**What it is**

Determining whether a graph contains a cycle.

The method differs between directed and undirected graphs, and conflating them is a common
error.

**When to use it**

Validating a dependency graph, checking whether a graph is a tree, course-schedule
feasibility.

**How to implement**

In an undirected graph, DFS while tracking each node's parent. Reaching a visited node that
is not the node you came from means a cycle. The parent check is essential, or every edge
looks like a two-cycle.

In a directed graph the parent trick does not work. Use three colours — unvisited, in the
current recursion stack, and fully finished. Reaching a node that is in the current stack is
a back edge and therefore a cycle, while reaching a finished node is a cross edge and is
fine.

Alternatively, run Kahn's topological sort and check whether it emitted every node; any
remaining nodes are in a cycle. This is often the shortest correct answer for directed
graphs.

Checking whether an undirected graph is a tree requires both that it is connected and that it
has exactly V−1 edges. Either condition alone is insufficient.

**Cost**

O(V + E) time, O(V) space.

### Topological Sort — Kahn's Algorithm

**What it is**

A linear ordering of a DAG's vertices where every edge points forward.

It exists only if the graph is acyclic, so it doubles as a cycle test.

**When to use it**

Dependency resolution, build order, course scheduling, task ordering. The signal is
prerequisites or "must happen before" constraints.

**How to implement**

Kahn's algorithm computes every node's in-degree and queues all nodes with in-degree zero.
It then repeatedly dequeues, appends to the output, and decrements each neighbour's
in-degree, enqueuing any that reach zero. If the output is shorter than the vertex count, a
cycle exists. A plain queue suffices; a heap is needed only when the lexicographically
smallest valid order is required.

The DFS alternative traverses the whole graph and pushes each node onto a list as it
finishes, then reverses that list. Detecting cycles then requires the three-colour scheme.

Kahn's is usually the better answer, since cycle detection comes free and the in-degree
bookkeeping is easier to explain than the reversal.

The ordering is generally not unique.

**Cost**

O(V + E) time, O(V) space.

### Union-Find / Disjoint Set

**What it is**

A structure tracking a partition of elements into disjoint sets.

Two operations: find which set an element belongs to, and union two sets into one. Optimised,
both are effectively O(1).

**When to use it**

Dynamic connectivity, where edges arrive over time with connectivity queries in between. DFS
would have to re-run after every edge; union-find does not.

Also counting connected components, detecting cycles in an undirected graph, Kruskal's MST,
and grouping equivalent items such as merging accounts. The signal is merging groups and
then asking about membership.

**How to implement**

One array of parents, where each element starts as its own parent.

Find follows parent pointers until reaching an element that is its own parent, and that root
is the set's identity. Union finds both roots and points one at the other if they differ; if
they are already equal the edge is redundant, which is exactly how cycles are detected.

Two optimisations matter, and you want both. Union by rank or size always attaches the
smaller tree under the larger, keeping depth logarithmic — attaching arbitrarily degrades to
O(n). Path compression repoints every node on the path directly at the root during find,
flattening the tree as a side effect of querying it.

Counting components starts at n and decrements on every successful union.

**Cost**

Near O(1) amortized per operation with both optimisations — formally inverse Ackermann, which
stays below 5 for any realistic input. O(n) space.

### Dijkstra's Algorithm

**What it is**

Shortest path from one source to all nodes, for graphs with non-negative edge weights.

Greedy: it repeatedly finalises the closest node not yet finalised.

**When to use it**

Weighted shortest path. If all weights are equal, BFS is simpler and faster.

Negative weights break it, because the greedy finalisation assumes distances can only grow
and a negative edge can improve an already-finalised node. Bellman-Ford handles that case.

**How to implement**

Distances start at infinity except the source at zero, and the source is pushed onto a
min-heap.

Each iteration pops the smallest distance-node pair. If the popped distance exceeds the
recorded distance for that node, skip it — this lazy-deletion check is what replaces the
decrease-key operation Python lacks. Otherwise relax each neighbour: if going through this
node improves the neighbour's recorded distance, update it and push the new pair. Stale
entries remain in the heap and are skipped when popped.

Popping a node for the first time finalises it, so you can return early when only one target
matters. Reconstruct the path by storing a predecessor per node and walking backwards from
the destination.

**Cost**

O((V + E) log V) with a binary heap. O(V) space, plus a heap holding up to E entries under
lazy deletion.

### Bipartite Check / Graph 2-Colouring

**What it is**

Testing whether a graph's vertices split into two groups with no edge inside a group.

Equivalent to being 2-colourable, and to containing no odd-length cycle.

**When to use it**

Dividing into two teams, conflict-free grouping, possible-bipartition problems.

**How to implement**

BFS or DFS while assigning each newly discovered node the opposite colour to the node you
arrived from. Reaching an already-coloured node that has the same colour as its neighbour
means the graph is not bipartite.

Loop over all nodes so that disconnected components are each coloured independently. A dict
from node to colour doubles as the visited set.

**Cost**

O(V + E) time, O(V) space.

> **Continues in:** *Rare* — Bellman-Ford, Floyd–Warshall, minimum spanning tree, strongly
> connected components, Eulerian circuit.
