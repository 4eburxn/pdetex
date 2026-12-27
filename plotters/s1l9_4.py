import matplotlib.pyplot as plt
import numpy as np

# 1. Настройка холста
fig, ax = plt.subplots(figsize=(10, 6))

# 2. Рисование осей координат и стрелок на концах
ax.axhline(y=0, color='black', linewidth=1.5, xmax=5)
ax.axvline(x=0, color='black', linewidth=1.5, ymax=5)
ax.arrow(0, 0, 7, 0, head_width=0.2, head_length=0.3, fc='black', ec='black')
ax.arrow(0, 0, 0, 5, head_width=0.2, head_length=0.3, fc='black', ec='black')

# Добавление подписей осей и начала координат
ax.text(7.2, -0.3, 'x', fontsize=14, fontweight='bold')
ax.text(-0.4, 5.2, 'y', fontsize=14, fontweight='bold')
ax.text(-0.7, -0.7, 'O', fontsize=14, fontweight='bold')

# 3. Определение точки симметрии x0
x0 = 2.0

# 4. Генерация данных для графика кубической функции (нечётной относительно точки x0)
# y = (x - x0)^3
x_vals = np.linspace(-2, 6, 400)
y_vals = 1.2 * np.arctan(x_vals - x0)

# 5. Отрисовка синей S-образной кривой
ax.plot(x_vals, y_vals, color='blue', linewidth=2.5)

# 6. Определение точек a и b на оси x
# Сделаем точку a левее оси y, а b правее (например, симметрично относительно x0)
a = -0.5
b = 2*x0 - a  # математическое отражение: b = 4 - (-0.5) = 4.5

# Отрисовка точек a и b на оси x
ax.plot(a, 0, 'o', color='blue', markersize=6)
ax.text(a, -0.5, 'a', fontsize=14, ha='center', fontweight='bold')

ax.plot(b, 0, 'o', color='blue', markersize=6)
ax.text(b, -0.5, 'b', fontsize=14, ha='center', fontweight='bold')

# 7. Добавление стрелок, указывающих на точки a и b (как на картинке)
# Стрелка к 'a'
x_left = 0.7
x_right = 2*x0 - x_left
ax.plot(x_left, 0, '|', color='black', markersize=10, markeredgewidth=2.5)
ax.annotate('', xy=(x_left, 0), xytext=(x_left, 1.5),
            arrowprops=dict(arrowstyle='->', color='black', lw=1.5))
# Стрелка к 'b'
ax.plot(x_right, 0, '|', color='black', markersize=10, markeredgewidth=2.5)
ax.annotate( r'$x_0 + x'' = x$', xy=(x_right, 0), xytext=(x_right, 1.5),
            arrowprops=dict(arrowstyle='->', color='black', lw=1.5))

# 8. Добавление рукописных уравнений с изображения
# Уравнение 1: 2x - x0 = x0 - x'
ax.text(x_left-0.7, 1.5, r'$2x - x_0 = x_0 - x''$', fontsize=16, color='black', fontweight='bold')
# Уравнение 2: x0 + x' = x
# ax.text(x_right-0.7, 1.5, r'$x_0 + x'' = x$', fontsize=16, color='black', fontweight='bold')

# 9. Установка границ отображения и отключение координатной сетки
ax.set_xlim(-3, 8)
ax.set_ylim(-4, 6)
ax.axis('off')  # скрываем дефолтную рамку и сетку для приближения к тетрадному стилю

# Отображение результата
plt.tight_layout()
plt.show()