# ПР 12, задание 1: минимакс на дереве глубины 2

vetki = [
    [5, 7, 2],
    [9, 4, 6],
    [3, 8, 1]
]

mins = []
for i in range(len(vetki)):
    v = min(vetki[i])
    mins.append(v)
    print("Узел MIN", i + 1, "с листьями", vetki[i], "-> минимум =", v)

koren = max(mins)
luchshaya = mins.index(koren) + 1

print("Значение корня MAX = max(" + str(mins) + ") =", koren)
print("Оптимальный ход MAX: выбрать поддерево MIN", luchshaya)
print("Последовательность выбора: MAX -> MIN", luchshaya, "-> лист", koren)
