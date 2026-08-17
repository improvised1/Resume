## 6. Binary Search

### Binary Search

**What it is**

Repeatedly halving a sorted search space until the target is found or the space is empty.

**When to use it**

Sorted input with an exact-match lookup, and as the substrate for the variants below, which
is where most of the value actually lies.

**How to implement**

This is the one place where code is shorter than the explanation, because every bug here is
an off-by-one.

```python
# Exact match. Returns index or -1.
lo, hi = 0, len(a) - 1          # inclusive both ends
while lo <= hi:                  # <= because lo == hi is a live candidate
    mid = (lo + hi) // 2
    if a[mid] == target: return mid
    if a[mid] < target: lo = mid + 1
    else:               hi = mid - 1
return -1
```

```python
# Leftmost position where the predicate becomes true. The form you actually want.
lo, hi = 0, len(a)               # hi is exclusive
while lo < hi:                   # < because hi is not a candidate
    mid = (lo + hi) // 2
    if predicate(a[mid]): hi = mid       # mid might be the answer, keep it
    else:                 lo = mid + 1   # mid is not, discard it
return lo
```

The two forms differ in three linked places: the initial `hi`, the loop condition, and
whether the else branch writes `hi = mid` or `hi = mid - 1`. Mixing them causes infinite
loops. Learn one properly rather than both badly.

Prefer the second. It generalises to every variant, and it cannot loop forever because
either `lo` advances or `hi` strictly decreases on each iteration.

**Cost**

O(log n) time, O(1) space.

### Lower Bound / Upper Bound

**What it is**

Finding where a value belongs in a sorted list rather than finding the value itself.

**When to use it**

Counting occurrences, locating the first element at or above a threshold, or maintaining a
sorted list under insertion.

**How to implement**

`bisect_left(a, x)` returns the first index where x could be inserted, which is the position
of the first element greater than or equal to x. `bisect_right(a, x)` returns the last such
index, which is the first element strictly greater than x.

The count of x is therefore `bisect_right(a, x) - bisect_left(a, x)`, and the largest
element below x sits at `bisect_left(a, x) - 1`, which needs a guard against −1.

`insort` inserts while preserving order, but the insertion itself is O(n) because the list
must shift. That is acceptable for small n and not for a hot loop.

**Cost**

O(log n) to locate, O(n) to actually insert into a Python list.

### Binary Search on the Answer

**What it is**

Binary searching over the space of possible answers rather than over an input array.

Also called parametric search. The form most people forget exists.

**When to use it**

The answer is a number in a known range and there is a monotonic feasibility predicate,
meaning that if an answer of x works then everything above it works too, or everything below.

The phrasing gives it away: minimum capacity such that, minimum days to, maximum minimum
distance, split into k parts minimising the largest part. The underlying signal is that
checking a candidate answer is easy while constructing the optimal one directly is hard.

**How to implement**

Identify the answer range, where the low bound is the smallest conceivable answer and the
high bound is the largest — usually something crude like the maximum element and the total
sum.

Write the feasibility check as a plain greedy or linear scan. This is the real work, and if
it turns out to be complicated then the framing is wrong.

Then binary search for the boundary using the predicate form above.

Confirm monotonicity before writing anything. If feasibility is not monotonic, binary search
is incorrect here, and that is the trap the technique sets.

Shipping packages within D days is the standard worked case: feasibility for a given
capacity walks the weights greedily filling ships and reports whether the count stayed
within D. A larger capacity is always at least as feasible, so the predicate is monotonic
and the search is valid.

**Cost**

O(n log R) where R is the size of the answer range. The log factor is cheap and the O(n)
feasibility check dominates.

### Modified Binary Search — Rotated Arrays and Matrices

**What it is**

Binary search where the input is sorted, but not in plain left-to-right order.

**When to use it**

Rotated sorted arrays, or a 2D matrix with sorted rows and columns.

**How to implement**

In a rotated array, at least one half is always properly sorted. Compare the low element
against the middle one to find which half that is, then check whether the target lies inside
that half's range — search it if so, and the other half otherwise. Duplicates break the
comparison and force an O(n) fallback, which matters when the constraints allow them.

To find the minimum in a rotated array, compare the middle element against the high element:
if it is greater the pivot lies to the right, and otherwise the pivot is at the middle or to
its left.

A fully sorted matrix, where each row begins after the previous row ends, can be treated as
one flat sorted array of length rows × cols, mapping the index back with `divmod(i, cols)`.

A matrix that is only row- and column-sorted gives a weaker guarantee, and the answer is not
a binary search at all. Start at the top-right corner, move left to decrease and down to
increase, for O(rows + cols).

**Cost**

O(log n) for rotated arrays and fully sorted matrices. O(rows + cols) for the staircase walk.
