# ПР 12, задание 3: минимакс для дерева крестиков-ноликов

def minimax_list(x, is_max):
    if type(x) == int:
        return x
    if is_max:
        best = -1000
        for item in x:
            val = minimax_list(item, False)
            if val > best:
                best = val
        return best
    else:
        best = 1000
        for item in x:
            val = minimax_list(item, True)
            if val < best:
                best = val
        return best


# Дерево игры: 1 = победа X, -1 = победа O, 0 = ничья
vetki = [
    [1, 0, 0],
    [-1, 1],
    [0, -1],
    [0, 1]
]

ocenki = []
for i in range(len(vetki)):
    v = minimax_list(vetki[i], False)
    ocenki.append(v)
    print("Ветка O" + str(i + 1), vetki[i], "-> оценка MIN =", v)

koren = minimax_list(vetki, True)
print("Значение корня MAX (игрок X) =", koren, "(ничья)")

luchshie = []
for i in range(len(ocenki)):
    if ocenki[i] == koren:
        luchshie.append("O" + str(i + 1))

print("Оптимальные ходы для X:", luchshie)
print("Пример оптимальной последовательности: X -> O1 (ветка 1) -> лист 2 (0, ничья)")
