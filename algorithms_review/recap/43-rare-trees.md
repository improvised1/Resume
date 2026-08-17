## Trees (Rare)

### N-ary Trees

**What it is**

Trees where nodes hold a list of children rather than a fixed left and right.

**When to use it**

File systems, organisational hierarchies, category trees, and the general form of tree
problems where the branching factor is not two.

**How to implement**

Every binary-tree technique carries over with the two recursive calls replaced by a loop over
the children list. Post-order aggregation combines across all children rather than two;
level-order traversal enqueues every child.

In-order traversal has no meaning, since there is no canonical position for the node among
more than two children. Only pre-order and post-order generalise.

Serialisation cannot rely on a fixed child count, so either record each node's number of
children before its subtree, or emit a terminator after the last child.

Encoding a general tree as a binary one uses the left-child right-sibling representation: a
node's left pointer holds its first child and its right pointer holds its next sibling. Useful
to know as a conversion, rarely worth doing.

**Cost**

O(n) traversal, O(height) stack space. The branching factor affects neither.
