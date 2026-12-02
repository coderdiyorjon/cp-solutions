# Intuition

Because the spherical holes never overlap each other or extend outside the $100 \times 100 \times 100\text{ mm}$ block, the cumulative volume of solid cheese from $z = 0$ up to any horizontal plane $z$ is strictly monotonically increasing. That monotonicity lets us **binary search** for the exact $z$-coordinate of each cut where the accumulated cheese volume reaches $\frac{i + 1}{s} \cdot V_{\text{total}}$.

Working entirely in micrometers ($\mu\text{m}$) matches the input units directly ($100\text{ mm} = 10^5\ \mu\text{m}$, giving a full cube volume of $10^{15}\ \mu\text{m}^3$). Furthermore, because every cut is parallel to the $xy$-plane, a hole's $x$ and $y$ coordinates do not affect its cross-section—only its radius $R$ and center $z_0$ matter. Integrating circular cross-sections from the bottom of a sphere ($z_0 - R$) up to height $h \in [0, 2R]$ gives a single unified **spherical cap** formula:

$$V_{\text{cap}}(h) = \pi h^2 \left(R - \frac{h}{3}\right)$$

which remains exact for the entire sphere ($0 \le h \le 2R$), cleanly returning $0$ at $h = 0$ and $\frac{4}{3}\pi R^3$ at $h = 2R$. [Problem Solution](https://icpc.kattis.com/problems/cheese)

# Approach

1. **Compute Net Cheese Volume:** Start with `total_volume = 1e15` $\mu\text{m}^3$. As each hole `(r, x, y, z)` is read, store its parameters and subtract its full spherical volume $\frac{4}{3}\pi r^3$ from `total_volume`.
2. **Sequential Cuts via Binary Search:** Track the previous cut coordinate `last = 0.0`. For each slice `i` from `0` to `s - 1`:
* Set the target cumulative volume `goal = total_volume * (i + 1) / s`.
* Binary search `mid` on the interval `[last, 100000.0]` until `hi - lo` is at most `EPS` ($10^{-8}$).


3. **Evaluate Volume Below `mid`:** Start with the solid cuboid volume `cur = mid * 1e10` ($10^5 \times 10^5 \times \text{mid}$). For every hole, clamp its submerged height `h = max(0.0, min(2 * R, mid - (center_z - R)))` and subtract its spherical cap volume `PI * h * h * (R - h / 3.0)` from `cur`.
4. **Narrow the Interval & Output Thickness:** If `cur` exceeds `goal`, lower `hi = mid`; otherwise raise `lo = mid`. Once converged, convert the slice thickness `(h - last)` from micrometers to millimeters by dividing by `1000`, print to 9 decimal places, and update `last = h`.

# Complexity

* Time complexity:
$\mathcal{O}\!\left(S \cdot N \cdot \log\left(\frac{L}{\varepsilon}\right)\right)$
Where $S$ is the number of slices, $N$ is the number of holes, $L = 10^5\ \mu\text{m}$ is the block depth, and $\varepsilon = 10^{-8}$. Each binary search takes at most $\lceil \log_2(10^{13}) \rceil \approx 44$ iterations, and each iteration evaluates all $N$ holes in $\mathcal{O}(N)$ time.
* Space complexity:
$\mathcal{O}(N)$
Stores the radius and coordinates for all $N$ spherical holes in parallel lists.

# Code

```python
import math

PI = math.pi
EPS = 1e-8

# Read input
n, s = map(int, input().split())

# Total cheese volume (100x100x100 mm = 1e15 µm³)
total_volume = 1e15

# Holes (radius and coordinates)
vr = []
vx = []
vy = []
vz = []

for _ in range(n):
    r, x, y, z = map(int, input().split())
    vr.append(r)
    vx.append(x)
    vy.append(y)
    vz.append(z)
    # Subtract hole volume from total volume
    total_volume -= (4.0 / 3.0) * PI * r * r * r

last = 0.0  # z-coordinate of the previous cut

# Find each slice boundary
for i in range(s):
    goal = total_volume * (i + 1) / s  # Cumulative volume up to this slice

    lo = last
    hi = 100000.0  # 100 mm = 100000 µm

    # Binary search for the target z-coordinate
    while hi - lo > EPS:
        mid = (hi + lo) / 2
        cur = mid * 1e10  # Cuboid volume up to z=mid (µm³)

        # Subtract the portion of each hole below z=mid
        for j in range(n):
            R = vr[j]
            center_z = vz[j]
            h = mid - (center_z - R)  # Submerged height inside the sphere
            h = max(0.0, min(2 * R, h))
            hole_vol = PI * h * h * (R - h / 3.0)  # Spherical cap volume
            cur -= hole_vol

        if cur > goal:
            hi = mid
        else:
            lo = mid

    h = (hi + lo) / 2
    print(f"{(h - last) / 1000:.9f}")  # Convert µm to mm
    last = h

```
