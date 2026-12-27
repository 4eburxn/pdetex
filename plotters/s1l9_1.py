import matplotlib.pyplot as plt
import numpy as np
import matplotlib.path as mpath
import matplotlib.patches as mpatches

fig, ax = plt.subplots(figsize=(4, 4))

x = np.linspace(-100, 10, 1000)
y = np.linspace(-100, 10, 1000)
X, Y = np.meshgrid(x, y)

l = 2
h = 1.5

# Рисуем пунктирные линии
ax.plot([0, l], [h, h], color='black', linestyle='dashed')
ax.plot([l, l], [0, h], color='black', linestyle='dashed')

# Подписи и оси

ax.arrow(0, 0, 2.3, 0, head_width=0.05, head_length=0.1, fc='black', ec='black')
ax.arrow(0, 0, 0, 2, head_width=0.05, head_length=0.1, fc='black', ec='black')
ax.text(2.35, -0.2, r'$x$', fontsize=16)
ax.text(-0.15, 2.05, r'$y$', fontsize=16)
ax.text(-0.14, -0.13, r'$O$', fontsize=16)

ax.text(l, -0.2, r'$l$', fontsize=16)
ax.text(-0.15, h, r'$h$', fontsize=16)
ax.text(l-0.2, h-0.2, r'$П$', fontsize=18)

ax.set_aspect('equal')
ax.set_xlim(-0.5, 2.5)
ax.set_ylim(-0.5, 2.5)
ax.axis('off')

plt.tight_layout()
plt.show()
# plt.savefig("s1l4.png")