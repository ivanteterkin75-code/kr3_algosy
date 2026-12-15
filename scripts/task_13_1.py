# ПР 13, задание 1: поиск чистых и смешанных равновесий в игре 2x2

def find_pure_ne(A, B):
    res = []
    for i in range(2):
        for j in range(2):
            if A[i][j] >= A[1 - i][j] and B[i][j] >= B[i][1 - j]:
                res.append((i, j))
    return res


def find_mixed_ne_2x2(A, B):
    # Безразличие игрока A дает вероятность q (для B1)
    a, b = A[0][0], A[0][1]
    c, d = A[1][0], A[1][1]
    dq = (b - d) + (c - a)

    # Безразличие игрока B дает вероятность p (для A1)
    a2, b2 = B[0][0], B[0][1]
    c2, d2 = B[1][0], B[1][1]
    dp = (a2 - b2) + (d2 - c2)

    if dq == 0 or dp == 0:
        return None
    q = (b - d) / dq
    p = (d2 - c2) / dp
    if 0 < p < 1 and 0 < q < 1:
        return (p, 1 - p), (q, 1 - q)
    return None


# Матрица выигрышей: A — первый игрок, B — второй игрок
A = [[4, 1], [3, 2]]
B = [[3, 4], [1, 2]]
str_a = ["A1", "A2"]
str_b = ["B1", "B2"]

print("Проверка клеток матрицы:")
for i in range(2):
    for j in range(2):
        ok_a = A[i][j] >= A[1 - i][j]
        ok_b = B[i][j] >= B[i][1 - j]
        print(str_a[i], str_b[j], "=", (A[i][j], B[i][j]), "| выгодно A:", ok_a, ", выгодно B:", ok_b)

chistye = find_pure_ne(A, B)
for i, j in chistye:
    print("Чистое равновесие Нэша:", str_a[i], str_b[j], "с выигрышами", (A[i][j], B[i][j]))

if B[0][1] > B[0][0] and B[1][1] > B[1][0]:
    print("У игрока B стратегия B2 строго доминирует B1 (4 > 3 и 2 > 1).")
    print("После удаления B1 остается выбор между (1, 4) и (2, 2), игрок A берет A2.")

smesh = find_mixed_ne_2x2(A, B)
if smesh is None:
    print("Смешанного равновесия Нэша нет (уравнение для B не имеет решения).")
else:
    print("Смешанное равновесие:", smesh)
