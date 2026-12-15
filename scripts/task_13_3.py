# ПР 13, задание 3: игра 3x3 — чистые NE, доминирование и смешанные равновесия

A = [
    [5, 0, 4],
    [3, 4, 1],
    [2, 5, 3]
]
B = [
    [5, 3, 2],
    [0, 4, 5],
    [4, 1, 3]
]
ryady = ["Top", "Middle", "Bottom"]
stolb = ["Left", "Center", "Right"]

# 1. Ищем чистые равновесия Нэша перебором 9 клеток
print("Чистые равновесия Нэша в игре 3x3:")
for i in range(3):
    for j in range(3):
        ok_a = True
        for k in range(3):
            if A[k][j] > A[i][j]:
                ok_a = False
        ok_b = True
        for k in range(3):
            if B[i][k] > B[i][j]:
                ok_b = False
        if ok_a and ok_b:
            print(" ", (ryady[i], stolb[j]), "с выигрышами", (A[i][j], B[i][j]))

# 2. Проверяем, есть ли строго доминируемые стратегии
dom_a = False
for i in range(3):
    for j in range(3):
        if i != j:
            if A[i][0] > A[j][0] and A[i][1] > A[j][1] and A[i][2] > A[j][2]:
                dom_a = True
                print("Игрок A:", ryady[i], "доминирует", ryady[j])

dom_b = False
for i in range(3):
    for j in range(3):
        if i != j:
            if B[0][i] > B[0][j] and B[1][i] > B[1][j] and B[2][i] > B[2][j]:
                dom_b = True
                print("Игрок B:", stolb[i], "доминирует", stolb[j])

if not dom_a and not dom_b:
    print("Строго доминируемых чистых стратегий у игроков нет.")

# 3. Смешанное NE на подматрице 2x2 {Top, Middle} x {Left, Center}
a, b = A[0][0], A[0][1]
c, d = A[1][0], A[1][1]
q1 = (b - d) / ((b - d) + (c - a))
q2 = 1 - q1
p1 = q1
p2 = q2
u_mix = a * q1 + b * q2
u_bot = A[2][0] * q1 + A[2][1] * q2

print("Смешанное NE на подматрице 2x2 (Top, Middle x Left, Center):")
print("  p = (" + str(round(p1, 2)) + ", " + str(round(p2, 2)) + ", 0)")
print("  q = (" + str(round(q1, 2)) + ", " + str(round(q2, 2)) + ", 0)")
print("  Ожидаемый выигрыш каждого:", round(u_mix, 2))
print("  Выигрыш при отклонении в 3-ю стратегию:", round(u_bot, 2), "<", round(u_mix, 2), "(невыгодно)")

# 4. Полностью смешанное NE 3x3 без numpy (подстановка q3 = 1 - q1 - q2 и правило Крамера)
# Из равенства Top = Bottom: (A00-A02 - A20+A22)*q1 + (A01-A02 - A21+A22)*q2 = A22 - A02
a1 = (A[0][0] - A[0][2]) - (A[2][0] - A[2][2])
b1 = (A[0][1] - A[0][2]) - (A[2][1] - A[2][2])
c1 = A[2][2] - A[0][2]
# Из равенства Middle = Bottom:
a2 = (A[1][0] - A[1][2]) - (A[2][0] - A[2][2])
b2 = (A[1][1] - A[1][2]) - (A[2][1] - A[2][2])
c2 = A[2][2] - A[1][2]

det = a1 * b2 - a2 * b1
q1_3 = (c1 * b2 - c2 * b1) / det
q2_3 = (a1 * c2 - a2 * c1) / det
q3_3 = 1 - q1_3 - q2_3
u_3 = A[0][0] * q1_3 + A[0][1] * q2_3 + A[0][2] * q3_3

print("Полностью смешанное NE 3x3: p = q =", (round(q1_3, 2), round(q2_3, 2), round(q3_3, 2)),
      ", выигрыш =", round(u_3, 2))
