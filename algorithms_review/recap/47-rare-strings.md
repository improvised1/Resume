## Strings (Rare)

### Knuth–Morris–Pratt (KMP)

**What it is**

Substring search in linear time, by never re-examining characters already matched.

**When to use it**

Finding a pattern in text when the naive O(n × m) scan is too slow, and as the engine behind
problems about a string's repeated structure.

The prefix function it builds is more broadly useful than the search itself — it answers
questions about periodicity and shortest repeating units.

**How to implement**

Precompute a failure table over the pattern, where each entry holds the length of the longest
proper prefix of the pattern that is also a suffix ending at that position.

Build it by matching the pattern against itself: track a candidate length, extend it on a
match, and on a mismatch fall back to the table entry for the candidate's previous position
rather than resetting to zero.

Then scan the text with a single pointer into the pattern. On a match, advance both. On a
mismatch, fall back through the table instead of rewinding the text pointer. The text pointer
never moves backward, which is the source of the linear bound.

The prefix function alone answers structural questions. For a string of length n whose final
table entry is k, the shortest repeating unit has length n − k, and the string is fully
periodic exactly when n − k divides n.

**Cost**

O(n + m) time, O(m) space for the table.

### Z-Algorithm

**What it is**

For each position, the length of the longest substring starting there that is also a prefix of
the whole string.

**When to use it**

The same problems as KMP, usually with a shorter implementation. Pattern matching is done by
running it over pattern, a separator, then text, and looking for values equal to the pattern's
length.

**How to implement**

Maintain a window covering the rightmost match against the prefix found so far.

For a position inside that window, the answer is already partly known — copy it from the
corresponding position in the prefix, capped by the window's remaining length. Only when that
cap is reached must characters be compared directly.

Positions outside the window are computed by direct comparison, and the window is updated
whenever a match extends further right than before.

The separator character must not occur in either string, or matches can straddle the join and
report false positives.

The window never moves backward and each comparison either extends it or terminates a
position, which gives the linear bound.

**Cost**

O(n) time, O(n) space.

### Rabin–Karp and Rolling Hash

**What it is**

Substring search by hashing, where the hash of a window updates in constant time as it slides.

**When to use it**

Searching for many patterns at once, since all can be checked against one window hash.
Detecting duplicate substrings, and the longest-duplicate-substring problem when combined with
binary search on the length.

Chosen over KMP for its simplicity and multi-pattern capability, not its worst case.

**How to implement**

Treat the window as a number in some base, modulo a large prime. Sliding subtracts the leaving
character's contribution, multiplies by the base, and adds the entering character.

Precompute the base raised to the window length, since removing the leading character needs it
on every step.

A hash match must be verified by comparing the actual characters, because collisions are
possible. Skipping that check is the standard error, though a large prime modulus makes
collisions rare enough that the expected cost stays linear.

Use two different moduli when collision risk must be negligible, as in duplicate detection
where no verification is possible.

Combining this with binary search on the length solves longest-duplicate-substring: check
whether any duplicate of a given length exists by hashing every window into a set.

**Cost**

O(n + m) expected, O(n × m) worst case on adversarial input. O(1) space beyond the hashes.

### Suffix Array

**What it is**

The sorted order of all suffixes of a string, stored as their starting indices.

**When to use it**

Repeated substring queries against one fixed text, longest repeated substring, and longest
common substring between two strings.

Almost always beaten by a simpler technique on interview-scale inputs.

**How to implement**

Naively, generate every suffix and sort them, which is O(n² log n) because each comparison
costs O(n). Acceptable for small inputs and usually all that is needed.

Efficient construction sorts by doubling: rank suffixes by their first character, then use
those ranks to sort by the first two characters, then four, and so on. Each round reuses the
previous ranks so comparisons are O(1), giving O(n log n) overall.

The companion structure is the LCP array, holding the longest common prefix between each
adjacent pair in sorted order. Kasai's algorithm builds it in linear time given the suffix
array.

Most applications live in the LCP array rather than the suffix array. The longest repeated
substring is the maximum LCP value; counting distinct substrings is the total number of
substrings minus the sum of the LCP array.

**Cost**

O(n log n) construction with doubling, O(n) for the LCP array, O(n) space.
