# Intuition

This problem is a classic trap in statically typed languages like C or C++ because inputs reach up to $10^{15}$, which overflows a standard 32-bit signed integer (requiring `long long`). In Python, integers have arbitrary precision by default, so overflow is never an issue. The only remaining requirement is reading an unknown number of test cases cleanly until EOF and printing the absolute difference $\vert{}a - b\vert{}$ for each pair. [Problem Solution](https://icpc.kattis.com/problems/different)

# Approach

1. **Stream Until EOF:** Iterate directly over `sys.stdin` inside `main()` to process each line without knowing the number of test cases in advance.
2. **Guard Against Noise:** Skip blank lines with `if not line.strip(): continue`, and wrap `map(int, line.strip().split())` in a `try ... except ValueError` block so malformed lines cannot crash the program.
3. **Compute Difference:** Unpack the two integers `a, b` and print `abs(a - b)`.

# Complexity

* Time complexity:
$\mathcal{O}(T)$
Where $T$ is the number of input lines. Each line contains two integers bounded by $10^{15}$, so parsing, subtracting, and printing take $\mathcal{O}(1)$ time per line.
* Space complexity:
$\mathcal{O}(1)$
Processes one line at a time using only two integer variables, without storing past inputs.

# Code

```python
import sys


def main():
    for line in sys.stdin:
        if not line.strip():
            continue  # Skip empty lines
        try:
            a, b = map(int, line.strip().split())
            print(abs(a - b))
        except ValueError:
            continue  # Skip lines that do not contain exactly two integers


if __name__ == "__main__":
    main()

```