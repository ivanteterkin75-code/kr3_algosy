# ПР 12, задание 2: альфа-бета-отсечение и сравнение с минимаксом

vetki = [
    [4, 8, 6],
    [2, 9, 5],
    [7, 3, 8]
]

# Обычный минимакс
mm_prosm = 0
mm_mins = []
for b in vetki:
    m = 1000
    for x in b:
        mm_prosm = mm_prosm + 1
        if x < m:
            m = x
    mm_mins.append(m)
mm_koren = max(mm_mins)

# Альфа-бета-отсечение
alpha = -1000
prosm = 0
otsek = []

print("Обход дерева слева направо:")
for i in range(len(vetki)):
    beta = 1000
    print("Входим в MIN", i + 1, "с alpha =", alpha)
    for j in range(len(vetki[i])):
        listok = vetki[i][j]
        prosm = prosm + 1
        if listok < beta:
            beta = listok
        print("  лист", listok, "-> beta =", beta)
        if alpha >= beta:
            ost = vetki[i][j + 1:]
            for z in ost:
                otsek.append(z)
            print("  отсечение при alpha >= beta! Пропущены листья:", ost)
            break
    if beta > alpha:
        alpha = beta
    print("После MIN", i + 1, "значение alpha в корне =", alpha)

vsego = mm_prosm
ekonomiya = round((vsego - prosm) / vsego * 100, 1)

print("Итог минимакса: корень =", mm_koren, ", просмотрено листьев =", mm_prosm)
print("Итог альфа-бета: корень =", alpha, ", просмотрено листьев =", prosm)
print("Отсечены листья:", otsek, "(экономия", ekonomiya, "%)")
