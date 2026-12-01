def solve():
    import sys
    input = sys.stdin.read
    data = input().splitlines()

    m, n = map(int, data[0].split())
    translations = data[1:m+1]
    word_pairs = data[m+1:]

    # 26 ta harf: a - z
    ALPHABET_SIZE = 26
    can_translate = [[False] * ALPHABET_SIZE for _ in range(ALPHABET_SIZE)]

    # Har bir harf o‘ziga tarjima bo‘lishi mumkin
    for i in range(ALPHABET_SIZE):
        can_translate[i][i] = True

    # Berilgan tarjimalarni o‘rnatish
    for line in translations:
        a, b = line.split()
        ai = ord(a) - ord('a')
        bi = ord(b) - ord('a')
        can_translate[ai][bi] = True

    # Floyd-Warshall algoritmi bilan barcha mumkin bo‘lgan tarjimalarni topamiz
    for k in range(ALPHABET_SIZE):
        for i in range(ALPHABET_SIZE):
            for j in range(ALPHABET_SIZE):
                if can_translate[i][k] and can_translate[k][j]:
                    can_translate[i][j] = True

    # Har bir so‘z juftligini tekshiramiz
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

    # Natijalarni chiqarish
    for res in results:
        print(res)

solve()
