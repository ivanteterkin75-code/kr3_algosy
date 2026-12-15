# ПР 14, задание 3: кооперативная игра с 4 игроками — значение Шепли и ядро
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def shapley_value(igroki, v):
    n = len(igroki)
    fact = [1, 1, 2, 6, 24]
    dolya = {}
    for p in igroki:
        dolya[p] = 0.0

    # Перебираем все подмножества через битовые маски 0..15
    for idx in range(n):
        p = igroki[idx]
        for mask in range(16):
            if (mask & (1 << idx)) == 0:
                s_bez = ""
                s_plus = ""
                for j in range(n):
                    if (mask & (1 << j)) != 0:
                        s_bez = s_bez + igroki[j]
                        s_plus = s_plus + igroki[j]
                    elif j == idx:
                        s_plus = s_plus + p
                k = len(s_bez)
                koef = fact[k] * fact[n - k - 1] / fact[n]
                dolya[p] = dolya[p] + koef * (v[s_plus] - v[s_bez])
    return dolya


igroki = ["A", "B", "C", "D"]
v = {
    "": 0,
    "A": 5, "B": 3, "C": 2, "D": 1,
    "AB": 10, "AC": 9, "AD": 8, "BC": 6, "BD": 5, "CD": 4,
    "ABC": 14, "ABD": 13, "ACD": 12, "BCD": 11,
    "ABCD": 20
}

phi = shapley_value(igroki, v)
print("Значения Шепли:")
summa = 0
for p in igroki:
    print("  Игрок", p, ":", round(phi[p], 2))
    summa = summa + phi[p]

print("Сумма значений Шепли =", round(summa, 2), ", v(ABCD) =", v["ABCD"])

# Проверка ядра по всем коалициям
narush = []
print("Проверка условий ядра:")
for koal in v:
    if koal == "":
        continue
    s_phi = 0
    for ch in koal:
        s_phi = s_phi + phi[ch]
    if s_phi >= v[koal]:
        print("  Коалиция", koal, ": сумма", round(s_phi, 2), ">=", v[koal], "-> да")
    else:
        print("  Коалиция", koal, ": сумма", round(s_phi, 2), "<", v[koal], "-> НЕТ")
        narush.append(koal)

if len(narush) == 0:
    print("Вывод: распределение Шепли лежит в ядре игры (нарушений нет).")
else:
    print("Вывод: есть нарушения ядра для коалиций:", narush)

# Горизонтальная столбчатая диаграмма в процедурном стиле plt.barh
plt.figure(figsize=(6.4, 4.0), dpi=150)
nazv = ["Игрок D", "Игрок C", "Игрок B", "Игрок A"]
znach = [phi["D"], phi["C"], phi["B"], phi["A"]]
cveta = ["#DFC2A9", "#C89B7B", "#A66E4E", "#8C4A27"]

plt.barh(nazv, znach, color=cveta, edgecolor="#5C3A21", height=0.55)
for i in range(len(znach)):
    plt.text(znach[i] + 0.15, i, str(round(znach[i], 2)), va="center", fontsize=10, color="#5C3A21")

plt.xlim(0, 8.5)
plt.xlabel("Значение Шепли")
plt.title("Распределение выигрыша (всего 20) по значению Шепли")
plt.grid(axis="x", linestyle="--", alpha=0.45)
plt.tight_layout()

papka = os.path.dirname(os.path.abspath(__file__))
out_file = os.path.join(papka, "..", "img", "plot_14_3.png")
plt.savefig(out_file)
plt.close()
print("Диаграмма сохранена:", os.path.basename(out_file))
