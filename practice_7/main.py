# Практическая работа 7
k1, m, k2, p2, n2 = map(int, input().split())

p1 = -1
n1 = -1

if n2 <= m:
# Перебираем количество квартир на одном этаже
# При больших значениях обе квартиры уже будут на первом этаже
    for flats in range(1, max(k1, k2) + 1):
        entrance2 = (k2 - 1) // (m * flats) + 1
        floor2 = (k2 - 1) // flats % m + 1

        if entrance2 == p2 and floor2 == n2:
            entrance1 = (k1 - 1) // (m * flats) + 1
            floor1 = (k1 - 1) // flats % m + 1

            if p1 == -1:
                p1 = entrance1
                n1 = floor1
            else:
                if p1 != entrance1:
                    p1 = 0
                if n1 != floor1:
                    n1 = 0

print(p1, n1)
