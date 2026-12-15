# ПР 11, задание 3: обычный Ним и Misere Nim для (7, 7, 7)

def misere_nim_winner(sp):
    ed = 0
    bolshe = 0
    s = 0
    for k in sp:
        if k == 1:
            ed = ed + 1
        elif k > 1:
            bolshe = bolshe + 1
        s = s ^ k

    if ed == 0 and bolshe == 0:
        return "Первый"
    if bolshe == 0:
        if ed % 2 == 0:
            return "Первый"
        else:
            return "Второй"
    if s != 0:
        return "Первый"
    else:
        return "Второй"


kuchki = [7, 7, 7]
s = 0
for k in kuchki:
    s = s ^ k

print("Позиция:", kuchki, "XOR =", s)
print("Обычный Ним: выигрывает Первый игрок.")
print("Выигрышный ход: забрать все 7 камней из любой одной кучки -> [0, 7, 7], XOR = 0.")
print("Misere Nim для [7, 7, 7]: есть кучки > 1 и XOR != 0 -> выигрывает", misere_nim_winner(kuchki))

testy = [(1, 1, 1), (1, 1), (2, 2), (3, 4, 5), (1, 2, 3)]
print("Проверка функции misere_nim_winner:")
for pos in testy:
    print("Позиция", pos, "-> побеждает", misere_nim_winner(pos))
