## 15. Strings

### String Handling in Python

**What it is**

Strings are immutable sequences of characters, so every modification builds a new string.

**When to use it**

Constantly — strings are the second most common input type after arrays, and most string
problems are array problems with a smaller alphabet.

**How to implement**

Immutability has a real cost. Building a result with repeated concatenation in a loop is
O(n²), because each concatenation copies everything so far. Accumulate into a list and join
once at the end for O(n). This is the one Python string fact that changes complexity rather
than constants.

Slicing copies, so a slice is O(length of the slice) rather than O(1), and a loop that slices
repeatedly is quietly quadratic. Use indices instead.

A fixed alphabet lets you swap a hash map for a 26-length list indexed by the character's
offset from `a`.

Comparing strings is O(length) rather than O(1), which matters when strings are hash keys or
sort keys.

**Cost**

Concatenation O(n) per operation, joining O(total). Slicing O(slice length). Comparison and
hashing O(length).

### Palindromes — Expand Around Center

**What it is**

Finding palindromic substrings by growing outward from each possible centre.

**When to use it**

Longest palindromic substring, counting palindromic substrings, palindrome partitioning. It
beats the DP formulation at the same O(n²) time while using O(1) space instead of O(n²), with
far less code.

**How to implement**

Checking a single palindrome is two pointers moving inward from both ends, usually with
non-alphanumerics skipped and case folded.

Expansion takes each index, expands outward while the characters match and the bounds hold,
and treats every stopping point as a maximal palindrome for that centre.

There are 2n − 1 centres, not n. Each character is a centre for odd-length palindromes, and
each gap between characters is a centre for even-length ones. Running only the odd case
silently misses every even-length palindrome, which is the classic bug.

Counting palindromic substrings is the same loop, incrementing on every successful expansion
rather than tracking a maximum.

Checking validity after deleting one character runs two pointers until a mismatch, then tries
skipping the left character or the right one and checks whether either remainder is a
palindrome.

**Cost**

O(n²) time, O(1) space. Manacher's algorithm achieves O(n) but is not worth the complexity
here.

### Anagrams — Character Counting

**What it is**

Deciding whether strings contain the same multiset of characters, ignoring order.

**When to use it**

Anagram checks, grouping anagrams, and finding all anagrams of a pattern inside a string.

**How to implement**

For two strings, compare their counters directly, or compare their sorted forms. Counting is
O(n) while sorting is O(n log n).

Grouping buckets by a canonical key, either the sorted string or the count tuple.

Finding every anagram of a pattern inside a string is a fixed-size sliding window of the
pattern's length, maintaining a count of the window's characters and comparing it against the
pattern's counts. Do not rebuild the counter each step — add the entering character and
remove the leaving one.

Comparing two counters on every step costs O(alphabet). Tracking a scalar count of how many
characters currently match reduces the check to O(1).

**Cost**

O(n) with counting, O(n log n) if sorting, O(alphabet) space.

### Expression Parsing and Tokenising

**What it is**

Turning a flat string into structure — numbers, operators, nesting — and evaluating it.

Almost always a stack problem underneath.

**When to use it**

Calculators, expression evaluation, decoding nested formats, path simplification.

**How to implement**

Scan with an index rather than by slicing. Keep a cursor and advance it, consuming
multi-digit numbers with an inner loop that accumulates `num = num * 10 + digit`.

For a calculator with the four basic operators and no parentheses, keep a stack of terms and
a pending operator. On plus, push the number; on minus, push its negation; on multiply or
divide, pop the top and push the combined result. The answer is the sum of the stack.
Precedence is handled by when you push rather than by a separate pass.

With parentheses, push the current running state on an opening bracket and reset, then on the
closing bracket evaluate the inner result and combine it with the popped state.
Alternatively, recurse and treat the parenthesised span as a sub-expression.

Integer division truncating toward zero versus flooring is a real difference: Python's `//`
floors, so `-7 // 2` is −4 where most problems want −3. Use `int(a / b)`.

Decide up front how whitespace and unary minus are handled.

**Cost**

O(n) time for a single pass, O(n) stack space.

> **Continues in:** *Rare* — KMP, Z-Algorithm, Rabin–Karp and rolling hash, suffix array.
