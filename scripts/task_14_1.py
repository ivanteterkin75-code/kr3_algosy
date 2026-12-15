# ПР 14, задание 1: анализ аукционов и эквивалентность доходов
import random

igroki = ["A", "B", "C", "D"]
ocenki = [120, 150, 90, 175]

# Находим первого и второго по оценке
max1 = max(ocenki)
idx1 = ocenki.index(max1)
pob = igroki[idx1]

vtoraya = 0
for x in ocenki:
    if x < max1 and x > vtoraya:
        vtoraya = x

print("Участники:", igroki, "Оценки:", ocenki)
print("1. Английский аукцион: победил", pob, ", цена =", vtoraya, ", излишек =", max1 - vtoraya)

# Голландский аукцион от 200 вниз с шагом 25
for cena in range(200, 0, -25):
    if cena <= max1:
        print("2. Голландский (по оценке, шаг 25): победил", pob, ", цена =", cena, ", излишек =", max1 - cena)
        break

porog = max1 * 3 / 4
for cena in range(200, 0, -25):
    if cena <= porog:
        print("   Голландский (стратегия 3/4, шаг 25): победил", pob, ", цена =", cena, ", излишек =", max1 - cena)
        break

print("3. Закрытый первой цены (правдиво): победил", pob, ", цена =", max1, ", излишек = 0")
print("   Закрытый первой цены (стратегия 3/4): победил", pob, ", цена =", porog, ", излишек =", max1 - porog)
print("4. Аукцион Викри (второй цены): победил", pob, ", цена =", vtoraya, ", излишек =", max1 - vtoraya)

# Проверяем ставки игрока B в аукционе Викри
print("Проверка для игрока B (истинная оценка 150) в аукционе Викри:")
for stavka_b in [150, 200]:
    stavki = [120, stavka_b, 90, 175]
    top = max(stavki)
    win = igroki[stavki.index(top)]
    ost = list(stavki)
    ost.remove(top)
    pay = max(ost)
    if win == "B":
        izlish = 150 - pay
    else:
        izlish = 0
    print("  Ставка B =", stavka_b, "-> победил", win, ", цена =", pay, ", излишек B =", izlish)

# Проверка теоремы об эквивалентности доходов (n = 4, оценки на [0, 200])
n = 4
V = 200
teor = (n - 1) / (n + 1) * V

random.seed(99)
progonov = 20000
sum_vikri = 0
sum_perv = 0

for i in range(progonov):
    s = [random.uniform(0, V), random.uniform(0, V), random.uniform(0, V), random.uniform(0, V)]
    s.sort(reverse=True)
    sum_vikri = sum_vikri + s[1]
    sum_perv = sum_perv + (3 / 4) * s[0]

print("Теоретический ожидаемый доход продавца:", round(teor, 2))
print("Средний доход (Английский и Викри):", round(sum_vikri / progonov, 2))
print("Средний доход (Закрытый 1-й и Голландский):", round(sum_perv / progonov, 2))
