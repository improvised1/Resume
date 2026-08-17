## Graphs (Rare)

### Bellman-Ford

**What it is**

Single-source shortest paths that tolerate negative edge weights.

**When to use it**

Weighted shortest path where edges may be negative, which breaks Dijkstra's greedy
finalisation. Also detecting negative cycles, which is often the actual question — currency
arbitrage being the standard dressing.

**How to implement**

Initialise distances to infinity except the source. Then relax **every** edge, V−1 times over.

The bound is the justification: any shortest path uses at most V−1 edges, and each full pass
guarantees that paths one edge longer are correct. Correctness comes from repetition rather
than from ordering, which is why negative weights cause no trouble.

Run one additional pass afterwards. If any distance still improves, a negative cycle is
reachable, since no genuine shortest path can improve after V−1 passes. Tracing predecessors
from an improved node identifies the cycle.

Stop early when a pass changes nothing, which is common in practice.

**Cost**

O(V × E) time, O(V) space. Substantially slower than Dijkstra, and used only when negative
edges demand it.

### Floyd–Warshall

**What it is**

Shortest paths between every pair of vertices, in three nested loops.

**When to use it**

All-pairs shortest path on small dense graphs, transitive closure, or repeated distance
queries where precomputation pays. Also tolerates negative edges, though not negative cycles.

**How to implement**

A V×V distance matrix initialised with edge weights, zero on the diagonal, and infinity
elsewhere.

Three nested loops over an intermediate vertex k, a source i, and a destination j, taking the
better of the current distance and the path through k.

**The intermediate vertex must be the outermost loop.** That ordering is what makes the
recurrence valid — after iteration k, the matrix holds shortest paths using only the first k
vertices as intermediates. Putting k innermost produces a plausible matrix that is wrong.

A negative value on the diagonal afterwards means a negative cycle through that vertex.

Substituting logical or for minimum, and and for addition, computes transitive closure — the
reachability matrix — with the same three loops.

**Cost**

O(V³) time, O(V²) space. Practical to a few hundred vertices, which is why constraints for
these problems sit near n = 500.

### Minimum Spanning Tree — Kruskal and Prim

**What it is**

The cheapest set of edges connecting every vertex, with no cycles.

**When to use it**

Minimising total connection cost — networks, road building, clustering. Both algorithms
produce a valid minimum spanning tree; they differ in how they grow it.

**How to implement**

**Kruskal's** sorts all edges by weight and accepts each in turn if it joins two
currently-disconnected components, using Union-Find for that test. Stop after V−1 edges.
Rejecting an edge whose endpoints already share a root is exactly cycle detection.

**Prim's** grows a single connected tree from an arbitrary start. Push the start's edges onto
a min-heap, then repeatedly pop the cheapest edge and, if it reaches an unvisited vertex, add
that vertex and push its edges. Popping an edge to an already-visited vertex is discarded.

Kruskal's is usually the better answer, since Union-Find is worth knowing regardless and the
implementation is shorter. Prim's suits dense graphs, where sorting every edge is wasteful.

Both are greedy, and both are correct by the cut property: the lightest edge crossing any
partition of the vertices belongs to some minimum spanning tree.

The tree is unique only when all edge weights are distinct.

**Cost**

Kruskal's is O(E log E), dominated by the sort. Prim's is O(E log V) with a heap. Both use
O(V + E) space.

### Strongly Connected Components

**What it is**

Maximal groups of vertices in a directed graph where every vertex reaches every other.

**When to use it**

Detecting mutual dependency cycles, condensing a cyclic graph into a DAG of components, and
2-satisfiability.

**How to implement**

**Kosaraju's** runs two passes. First, DFS the graph pushing each vertex onto a stack as it
finishes. Then reverse every edge and DFS again, popping start vertices from that stack — each
traversal in the second pass yields exactly one component.

The finish-order stack is what makes it work: it ensures the second pass begins in a component
with no outgoing edges in the reversed graph, so the traversal cannot escape.

**Tarjan's** does it in a single pass, tracking each vertex's discovery index and the lowest
index reachable from its subtree, with a stack of vertices not yet assigned. A vertex whose
low-link equals its own index is a component root, and everything above it on the stack forms
that component.

Kosaraju's is easier to reconstruct from memory; Tarjan's is faster by a constant factor.

Contracting each component to a single node yields the condensation, which is always a DAG and
can then be topologically sorted.

**Cost**

O(V + E) time and O(V) space for both.

### Eulerian Circuit — Hierholzer's Algorithm

**What it is**

A trail using every edge exactly once, returning to its start.

Distinct from a Hamiltonian circuit, which visits every *vertex* once and is NP-hard.

**When to use it**

Reconstructing an itinerary from tickets, sequence assembly, and puzzles about drawing a
figure without lifting the pen.

**How to implement**

Check existence first. An undirected graph has a circuit when it is connected and every vertex
has even degree. A directed graph needs every vertex's in-degree to equal its out-degree. An
Eulerian *path* rather than a circuit permits exactly two odd-degree vertices, which are its
endpoints.

Hierholzer's walks from a start vertex, consuming edges as it goes, until stuck. That stuck
vertex must be the start. If unused edges remain, restart from a vertex on the current trail
that still has them, and splice the new loop into the existing one.

Implemented iteratively with a stack: push the start, and repeatedly follow and remove any
unused edge from the top vertex; when the top vertex has none left, pop it onto the output.
Reversing the output gives the circuit.

Nodes are emitted only once fully exhausted, which is what makes the splicing implicit rather
than requiring explicit list surgery.

**Cost**

O(E) time, O(E) space.
