# ПР 11, задание 1: анализ позиции (1, 3, 5) в игре Ним

kuchki = [1, 3, 5]

# Считаем XOR всех кучек
s = 0
for k in kuchki:
    s = s ^ k

print("Исходные кучки:", kuchki)
for i in range(len(kuchki)):
    print("Кучка", i + 1, ":", kuchki[i], "в двоичной =", bin(kuchki[i])[2:])
print("Общий XOR:", s, "в двоичной =", bin(s)[2:])

if s != 0:
    print("XOR не равен 0, значит позиция выигрышная для 1-го игрока.")
else:
    print("XOR равен 0, значит позиция проигрышная.")

# Ищем все выигрышные ходы
hody = []
for i in range(len(kuchki)):
    nov = kuchki[i] ^ s
    if nov < kuchki[i]:
        ubrat = kuchki[i] - nov
        hody.append((i + 1, ubrat, nov))

print("Найдено выигрышных ходов:", len(hody))
for nom, ubrat, ost in hody:
    b = list(kuchki)
    b[nom - 1] = ost
    x_new = 0
    for k in b:
        x_new = x_new ^ k
    print("Ход: из кучки", nom, "убрать", ubrat, "-> станет", b, ", новый XOR =", x_new)

if len(hody) > 0:
    nom, ubrat, ost = hody[0]
    print("Первый выигрышный ход: кучка", nom, ", убрать камней:", ubrat)
