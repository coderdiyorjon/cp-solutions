# Intuition

Each letter translation rule $a \to b$ defines a directed edge in a graph of 26 vertices (the lowercase English alphabet). Because translations can be chained arbitrarily many times, letter $c_1$ can become letter $c_2$ if and only if there is a directed path from $c_1$ to $c_2$ (including a path of length 0 when $c_1 = c_2$).

With only 26 nodes, computing the full transitive closure up front via **Floyd-Warshall** takes just $26^3 = 17{,}576$ operations. Once the reachability matrix is built, every character comparison across all word pairs becomes an $\mathcal{O}(1)$ lookup.

# Approach

1. **Read Input:** Load all lines at once with `sys.stdin.read().splitlines()`, unpacking `m` (translation rules) and `n` (word pairs).
2. **Initialize Adjacency Matrix:** Create a $26 \times 26$ boolean matrix `can_translate` initialized to `False`. Set `can_translate[i][i] = True` for every letter since any character can stay unchanged, then mark `can_translate[ai][bi] = True` for each directed rule.
3. **Compute Transitive Closure (Floyd-Warshall):** Iterate over every intermediate letter `k`, source `i`, and destination `j`. If `i` can reach `k` and `k` can reach `j`, mark `can_translate[i][j] = True`.
4. **Validate Word Pairs:** For each pair `(w1, w2)`:
* If `len(w1) != len(w2)`, immediately record `"no"` (translations only substitute single characters and never change word length).
* Otherwise, pair up characters with `zip(w1, w2)` and verify `can_translate[i1][i2]` for every position. Output `"yes"` if all characters match, else `"no"`.



# Complexity

* Time complexity:
$\mathcal{O}(M + \Sigma^3 + L)$
Where $M$ is the number of translation rules, $\Sigma = 26$ is the alphabet size, and $L$ is the total number of characters across all $N$ word pairs. Because $\Sigma^3 = 17{,}576$ is constant, this simplifies to $\mathcal{O}(M + L)$.
* Space complexity:
$\mathcal{O}(M + L + \Sigma^2)$
The reachability matrix uses $\mathcal{O}(\Sigma^2) = \mathcal{O}(1)$ space, while reading the full input into `data` and buffering `results` uses space linear in the input size.

# Code

```python
def solve():
    import sys
    input = sys.stdin.read
    data = input().splitlines()

    m, n = map(int, data[0].split())
    translations = data[1:m + 1]
    word_pairs = data[m + 1:]

    # 26 letters: a - z
    ALPHABET_SIZE = 26
    can_translate = [[False] * ALPHABET_SIZE for _ in range(ALPHABET_SIZE)]

    # Every letter can translate to itself
    for i in range(ALPHABET_SIZE):
        can_translate[i][i] = True

    # Populate direct translations
    for line in translations:
        a, b = line.split()
        ai = ord(a) - ord('a')
        bi = ord(b) - ord('a')
        can_translate[ai][bi] = True

    # Find all reachable translations using Floyd-Warshall
    for k in range(ALPHABET_SIZE):
        for i in range(ALPHABET_SIZE):
            for j in range(ALPHABET_SIZE):
                if can_translate[i][k] and can_translate[k][j]:
                    can_translate[i][j] = True

    # Check each word pair
    results = []
    for pair in word_pairs:
        w1, w2 = pair.split()
        if len(w1) != len(w2):
            results.append("no")
            continue

        match = True
        for c1, c2 in zip(w1, w2):
            i1 = ord(c1) - ord('a')
            i2 = ord(c2) - ord('a')
            if not can_translate[i1][i2]:
                match = False
                break

        results.append("yes" if match else "no")

    # Output results
    for res in results:
        print(res)


solve()

```
