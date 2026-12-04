# Intuition

We want the smallest index $i$ where the character at position $i$ matches its mirrored counterpart at position $n - i - 1$. Scanning from left to right starting at `l = 0` guarantees that the very first index satisfying `s[l] == s[n - l - 1]` is the minimum possible answer.

# Approach

1. **Initialize Pointers & Result:** Store the string length `n = len(s)`, set `l = 0`, `r = n - 1`, and initialize `idx = -1` to handle the case where no mirrored pair matches.
2. **Symmetric Check Loop:** While `l <= r`, compare `s[l]` with its mirrored character `s[n - l - 1]`:
* **Match found:** Record `idx = l` and decrement `r` (keeping `l` fixed until the loop terminates so the first matching index is preserved).
* **Mismatch:** Advance `l += 1` to test the next index from the left.


3. **Return Result:** Return `idx`, which holds the first matching index or `-1` if none exists.

> **Quick optimization note:** Once `s[l] == s[n - l - 1]` triggers, you can `return l` immediately instead of decrementing `r` down to `l - 1`, and you only need to check up to `n // 2` (since indices past the midpoint just re-check the same pairs in reverse).

# Complexity

* Time complexity:
$\mathcal{O}(N)$
In each iteration of the `while` loop, either `l` increments by 1 or `r` decrements by 1, so the loop executes at most $N$ times with $\mathcal{O}(1)$ work per step.
* Space complexity:
$\mathcal{O}(1)$
Uses only four integer variables (`n`, `l`, `r`, `idx`) with no extra data structures.

# Code

```python3 []
class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n: int = len(s)
        l: int = 0
        r: int = n - 1
        idx: int = -1
        while l <= r:
            if s[l] == s[n - l - 1]:
                idx = l
                r -= 1
            else:
                l += 1
        return idx

```
