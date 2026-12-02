import math

PI = math.pi
EPS = 1e-8

# Inputni o‘qish
n, s = map(int, input().split())

# Umumiy pishloq hajmi (100x100x100 mm = 1e15 µm³)
total_volume = 1e15

# Teshiklar (radius va koordinatalar)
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
    # Teshik hajmini umumiy hajmdan ayirish
    total_volume -= (4.0 / 3.0) * PI * r * r * r

last = 0.0  # avvalgi kesish z koordinatasi

# Har bir bo‘lak uchun
for i in range(s):
    goal = total_volume * (i + 1) / s  # shu bo‘lakka qadar umumiy hajm

    lo = last
    hi = 100000.0  # 100 mm = 100000 µm

    # Binary search orqali kerakli z koordinatasini topish
    while hi - lo > EPS:
        mid = (hi + lo) / 2
        cur = mid * 1e10  # z=mid gacha bo‘lgan kub hajmi (µm³)

        # Har bir teshikdan shu qismdagi hajmni ayirish
        for j in range(n):
            # teshik markazi va radiusi
            R = vr[j]
            center_z = vz[j]
            h = mid - (center_z - R)  # sfera ichidagi balandlik
            h = max(0.0, min(2 * R, h))
            hole_vol = PI * h * h * (R - h / 3.0)  # sfera segment hajmi
            cur -= hole_vol

        if cur > goal:
            hi = mid
        else:
            lo = mid

    h = (hi + lo) / 2
    print(f"{(h - last) / 1000:.9f}")  # mm ga o'tkazish
    last = h
