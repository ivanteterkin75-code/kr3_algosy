# ПР 11, задание 2: позиция (2, 3, 4, 5), проверка ходов и симуляция

def calc_nim(sp):
    s = 0
    for k in sp:
        s = s ^ k
    return s


kuchki = [2, 3, 4, 5]
print("Позиция:", kuchki, "XOR =", calc_nim(kuchki))
print("Так как XOR = 0, первый игрок проигрывает при правильной игре второго.")

# Перебираем все возможные ходы первого игрока
vsego = 0
est_nol = False
print("Проверка всех первых ходов:")
for i in range(4):
    for take in range(1, kuchki[i] + 1):
        vsego = vsego + 1
        b = list(kuchki)
        b[i] = b[i] - take
        x = calc_nim(b)
        if x == 0:
            est_nol = True
        print("Ход", vsego, ": -" + str(take), "из кучки", i + 1, "->", b, "XOR =", x)

print("Проверено ходов:", vsego)
if not est_nol:
    print("Все ходы дают XOR != 0, то есть ведут к победе второго игрока.")

# Симуляция: компьютер против компьютера
b = list(kuchki)
igr = 1
shag = 0
print("Симуляция партии:")
while max(b) > 0:
    shag = shag + 1
    x = calc_nim(b)
    sdelal = False
    if x != 0:
        for i in range(4):
            nov = b[i] ^ x
            if nov < b[i]:
                vzyal = b[i] - nov
                b[i] = nov
                print("Шаг", shag, "- Игрок", igr, "берет", vzyal, "из кучки", i + 1, "->", b)
                sdelal = True
                break
    if not sdelal:
        for i in range(4):
            if b[i] > 0:
                b[i] = b[i] - 1
                print("Шаг", shag, "- Игрок", igr, "берет 1 из кучки", i + 1, "->", b)
                break
    if max(b) == 0:
        print("Победил Игрок", igr)
        break
    if igr == 1:
        igr = 2
    else:
        igr = 1
