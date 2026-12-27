import matplotlib.pyplot as plt
import numpy as np
import matplotlib.path as mpath
import matplotlib.patches as mpatches

fig, ax = plt.subplots(figsize=(4, 4))

def u_func(x):
    return np.sin(2*x)/4 + x/3

# Генерируем точки для отрисовки плавной кривой
x_vals = np.linspace(0, 2.3, 200)
u_vals = u_func(x_vals)

# Рисуем саму кривую (струну)
ax.plot(x_vals, u_vals, color='navy', linewidth=2.5)

# Подписи и оси
ax.arrow(0, 0, 2.3, 0, head_width=0.05, head_length=0.1, fc='black', ec='black')
ax.arrow(0, 0, 0, 1.5, head_width=0.05, head_length=0.1, fc='black', ec='black')
ax.text(2.35, -0.2, r'$x$', fontsize=20)
ax.text(-0.18, 1.55, r'$u$', fontsize=20)
ax.text(-0.18, -0.2, r'$O$', fontsize=20)

ax.set_aspect('equal')
ax.set_xlim(-0.5, 2.5)
ax.set_ylim(-0.5, 2.5)
ax.axis('off')

plt.tight_layout()
plt.show()
# plt.savefig("s1l4.png")