## 16. Design

### Design Problems — How to Approach Them

**What it is**

Problems that ask you to build a class with a specified API and complexity guarantees, rather
than to compute an answer.

**When to use it**

The prompt says implement or design, or hands you a class skeleton with methods.

**How to approach it**

The complexity requirement is the problem. "Get and put in O(1)" is not a footnote — it tells
you exactly which structures are permitted, so read it first and work backwards.

Almost every answer is a composition of two structures, each covering the other's weakness. A
hash map gives O(1) lookup but no ordering; a linked list gives O(1) reordering but no
lookup; together they give both.

Decide what each operation must touch before writing any of them, since these problems punish
incremental discovery.

Handle capacity, empty state, and duplicate keys explicitly.

**Cost**

Stated per problem, and meeting the stated bound is the pass condition.

### LRU Cache

**What it is**

A fixed-capacity key-value store that evicts the least recently used entry when full.

**When to use it**

Asked directly, or as a component in a larger caching design.

**How to implement**

A hash map plus a doubly linked list. The map gives O(1) lookup from key to node, and the
list maintains recency order with O(1) removal and reinsertion.

The list runs most-recently-used at the head to least-recently-used at the tail. A read moves
its node to the head. A write inserts at the head and, if the cache is over capacity, removes
the tail node and deletes its key from the map.

Use sentinel head and tail nodes. Every unlink and insert then has neighbours on both sides,
which removes all the null checks and is what makes the code manageable under time pressure.

The list must be doubly linked: eviction needs the tail's predecessor and moving a node to
the front needs its neighbours, neither of which a singly linked list provides in constant
time.

In Python, `OrderedDict` does this directly — `move_to_end` and `popitem(last=False)` are
exactly the two operations. A plain dict also preserves insertion order but has no O(1) move.

**Cost**

O(1) for both read and write, O(capacity) space.

### Design a Hash Map

**What it is**

Implementing key-value storage without using the language's built-in map.

**When to use it**

Asked directly, as a test of whether you understand what a hash map does underneath.

**How to implement**

An array of buckets, with each key hashed to an index by taking the hash modulo the bucket
count.

Collisions need a strategy. Chaining gives each bucket a list of key-value pairs that is
scanned on lookup — simple, and the one to write under time pressure. Open addressing probes
to the next free slot instead, saving memory but requiring tombstones on deletion, which is
more than you want to write live.

Every operation is the same two steps: hash to the bucket, then scan that bucket for the key,
updating in place if found and appending if not.

Resizing matters. When the load factor grows past roughly one entry per bucket, double the
bucket count and rehash everything; skipping this degrades lookups to O(n). Choose a bucket
count that is prime, or large relative to the expected key count, to spread hashes.

**Cost**

O(1) average per operation, O(n) worst case when everything collides. O(n + buckets) space.
Resizing is O(n) but amortizes to O(1) per insert.

### Iterator Design

**What it is**

Wrapping a traversal in an object exposing next and has-next, so the caller drives it one
element at a time.

**When to use it**

BST iterators, flattening nested lists, peeking iterators, zigzag iterators. The recurring
constraint is doing it in O(height) or O(1) space rather than materialising everything up
front.

**How to implement**

The general move is converting recursion into an explicit stack, so the traversal can pause
between calls. A recursive traversal cannot yield control; a stack can.

A BST iterator holds a stack seeded by walking left from the root. Each call pops a node,
then walks left from that node's right child pushing as it goes, and has-next is simply
whether the stack is non-empty. That gives O(height) space and amortized O(1) per call.

Flattening a nested list uses a stack of iterators, or pushes elements in reverse and unpacks
nested ones lazily as they surface. Do not flatten eagerly in the constructor when the input
may be large.

A peeking iterator caches one element ahead, returning the cached value while refilling it.

Decide whether has-next may advance the underlying source; usually it must not.

**Cost**

O(height) or O(depth) space rather than O(n), which is the point of the exercise. Amortized
O(1) per step.

> **Continues in:** *Interview Staples* — LFU Cache, rate limiter, data stream problems.
