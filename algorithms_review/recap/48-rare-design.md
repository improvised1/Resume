## Design (Rare)

### Randomised Set

**What it is**

A collection supporting insert, delete, and uniform random selection, all in constant time.

**When to use it**

Asked directly. The interest is that the obvious structures each fail one operation — a hash
set has no indexable element for random choice, and a list has no O(1) delete.

**How to implement**

A list holding the elements, plus a map from element to its index in that list.

Insert appends to the list and records the index. Random selection indexes the list with a
random integer.

Delete is the trick: swap the target with the **last** element, update the moved element's
recorded index, then pop from the end. Removing from the middle of a list is O(n), while
removing from the end is O(1), so the swap converts one into the other.

Update the moved element's index before popping, and handle the case where the target already
is the last element, since swapping it with itself then deleting a stale index is the usual
bug.

Allowing duplicates changes the map's values to a set of indices per element, and the delete
must remove whichever index it used from that set.

**Cost**

O(1) for all three operations, O(n) space.
