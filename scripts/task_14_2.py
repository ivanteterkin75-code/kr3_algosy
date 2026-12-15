# ПР 14, задание 2: задача торга по Нэшу и график
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def nash_bargaining(M, d1, d2):
    u1 = (M + d1 - d2) / 2
    u2 = (M - d1 + d2) / 2
    return u1, u2


M = 8
tochki = [(1, 1), (2, 2), (3, 1)]

for d1, d2 in tochki:
    u1, u2 = nash_bargaining(M, d1, d2)
    proizv = (u1 - d1) * (u2 - d2)
    eff = (u1 + u2 == M)
    ir = (u1 >= d1 and u2 >= d2)
    print("Точка разногласия", (d1, d2), "-> u* =", (u1, u2),
          "| произведение =", proizv, "| сумма=8:", eff, "| u>=d:", ir)

# График в процедурном стиле plt.* (теплая терракотово-зеленая палитра)
plt.figure(figsize=(7.2, 5.5), dpi=150)

# Переговорное множество u1 + u2 <= 8
plt.fill([0, M, 0], [0, 0, M], color="#FAF4EE", label="Переговорное множество (u1 + u2 <= 8)")
plt.plot([0, M, 0, 0], [0, 0, M, 0], color="#5C3A21", linewidth=1.4)

# Граница Парето для d=(1, 1)
plt.plot([1, 7], [7, 1], color="#2D6A4F", linewidth=3.0, label="Граница Парето")

# Гипербола (u1 - 1)(u2 - 1) = 9 без numpy
xs = []
ys = []
x = 2.0
while x <= 7.6:
    y = 1 + 9 / (x - 1)
    if y <= 8.2:
        xs.append(x)
        ys.append(y)
    x = x + 0.05
plt.plot(xs, ys, linestyle="--", color="#8C4A27", linewidth=1.6, label="(u1 - 1)(u2 - 1) = 9")

# Точки d=(1,1) и u*=(4,4)
plt.scatter([1], [1], color="#B22222", marker="o", s=85, zorder=5, label="Точка разногласия d = (1, 1)")
plt.scatter([4], [4], color="#2D6A4F", marker="s", s=95, zorder=6, label="Решение Нэша u* = (4, 4)")
plt.annotate("d = (1, 1)", xy=(1, 1), xytext=(1.25, 0.55), color="#B22222", fontsize=9.5,
             arrowprops=dict(arrowstyle="->", lw=0.9, color="#B22222"),
             bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.85))
plt.annotate("u* = (4, 4)", xy=(4, 4), xytext=(4.55, 4.95), color="#1B4332", fontsize=9.5,
             arrowprops=dict(arrowstyle="->", lw=0.9, color="#1B4332"),
             bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.85))

# Дополнительный несимметричный случай d=(3,1) -> u*=(5,3)
plt.scatter([3], [1], color="#C87D32", marker="o", s=65, zorder=5, label="Случай d=(3,1) -> u*=(5,3)")
plt.scatter([5], [3], color="#C87D32", marker="s", s=75, zorder=6)
plt.plot([3, 5], [1, 3], linestyle=":", color="#C87D32", linewidth=1.2)
plt.annotate("(3, 1)", xy=(3, 1), xytext=(3.25, 0.55), color="#8C4A27", fontsize=9,
             arrowprops=dict(arrowstyle="->", lw=0.9, color="#8C4A27"),
             bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.85))
plt.annotate("(5, 3)", xy=(5, 3), xytext=(5.55, 3.85), color="#8C4A27", fontsize=9,
             arrowprops=dict(arrowstyle="->", lw=0.9, color="#8C4A27"),
             bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.85))

plt.xlim(-0.4, 8.8)
plt.ylim(-0.4, 9.0)
plt.xlabel("Выигрыш 1-го игрока (u1)")
plt.ylabel("Выигрыш 2-го игрока (u2)")
plt.title("Задача торга: переговорное множество и решение Нэша")
plt.grid(True, linestyle="--", alpha=0.4)
plt.legend(loc="upper right", fontsize=8.3)
plt.tight_layout()

papka = os.path.dirname(os.path.abspath(__file__))
out_file = os.path.join(papka, "..", "img", "plot_14_2.png")
plt.savefig(out_file)
plt.close()
print("График сохранен:", os.path.basename(out_file))
