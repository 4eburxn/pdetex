import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

# Параметры сопла
x_throat = 1.5                # положение горла
y_throat = 0.2                # полувысота в горле
y_left = 0.8                  # полувысота слева (при x=0)
y_right = 0.8                 # полувысота справа (при x=8)
x_left = 0.0
x_right = 4.0

# Функция плавного перехода (smoothstep) с нулевыми производными на концах
def smoothstep(t):
    return t**2 * (3 - 2*t)

# Левая часть (сужающаяся) – от константы до горла
x1 = np.linspace(x_left, x_throat, 50)
t1 = (x1 - x_left) / (x_throat - x_left)
y1 = y_left - (y_left - y_throat) * smoothstep(t1)

# Правая часть (расширяющаяся) – от горла до константы
x2 = np.linspace(x_throat, x_right, 50)
t2 = (x2 - x_throat) / (x_right - x_throat)
y2 = y_throat + (y_right - y_throat) * smoothstep(t2)

# Объединяем кривые (без дублирования точки x_throat)
x_top = np.concatenate((x1, x2[1:]))
y_top = np.concatenate((y1, y2[1:]))

# --- Построение графика ---
fig, ax = plt.subplots(figsize=(8, 6))
ax.set_xlim(0, 8)
ax.set_ylim(-2.5, 2.5)
ax.axis('off')
ax.text(5, 2.2, 'Срез сопла: сопло Лаваля', ha='center', fontsize=14, color='#555')

# Рисуем верхнюю и нижнюю стенки
ax.plot(x_top, y_top, 'k-', lw=1.5)
ax.plot(x_top, -y_top, 'k-', lw=1.5)

# Перегородка в горле (M=1)
ax.plot([x_throat, x_throat], [-y_throat, y_throat], 'k-', lw=1.5)

# --- Характеристики (квадратичные) ---
x_vals = np.linspace(x_throat, x_right, 500)

# Функция правой стенки (для вычислений)
def wall_right(x):
    t = (x - x_throat) / (x_right - x_throat)
    return y_throat + (y_right - y_throat) * smoothstep(t)

# Красная характеристика (из верхней точки горла вниз)
b_red = -0.5
a_red = -0.15
y_red_line = y_throat + b_red * (x_vals - x_throat) + a_red * (x_vals - x_throat)**2
y_lower_wall = -wall_right(x_vals)
diff_red = y_red_line - y_lower_wall
idx_red_int = np.where(diff_red <= 0)[0]
if len(idx_red_int) > 0:
    idx_red = idx_red_int[0]
    x_red_int = x_vals[idx_red]
    y_red_int = y_red_line[idx_red]
else:
    x_red_int, y_red_int = x_right, -y_right

# Синяя характеристика (из нижней точки горла вверх)
b_blue = 0.5
a_blue = 0.15
y_blue_line = -y_throat + b_blue * (x_vals - x_throat) + a_blue * (x_vals - x_throat)**2
y_upper_wall = wall_right(x_vals)
diff_blue = y_blue_line - y_upper_wall
idx_blue_int = np.where(diff_blue >= 0)[0]
if len(idx_blue_int) > 0:
    idx_blue = idx_blue_int[0]
    x_blue_int = x_vals[idx_blue]
    y_blue_int = y_blue_line[idx_blue]
else:
    x_blue_int, y_blue_int = x_right, y_right


def red_curve(x):
    return y_throat + b_red * (x - x_throat) + a_red * (x - x_throat)**2

def blue_curve(x):
    return -y_throat + b_blue * (x - x_throat) + a_blue * (x - x_throat)**2

# Рисуем падающие кривые (от горла до стенки)
x_red_curve = np.linspace(x_throat, x_red_int, 100)
y_red_curve = red_curve(x_red_curve)
# y_red_curve = y_throat + b_red * (x_red_curve - x_throat) + a_red * (x_red_curve - x_throat)**2
ax.plot(x_red_curve, y_red_curve, color='black', lw=1)

x_blue_curve = np.linspace(x_throat, x_blue_int, 100)
y_blue_curve = blue_curve(x_blue_curve)
# y_blue_curve = -y_throat + b_blue * (x_blue_curve - x_throat) + a_blue * (x_blue_curve - x_throat)**2
ax.plot(x_blue_curve, y_blue_curve, color='black', lw=1)

# ------------------------------------------------
# Отражённые участки характеристик
# ------------------------------------------------
def red_reflected(x):
    return y_red_int - b_red * (x - x_red_int) + a_red * (x - x_red_int)**2

def blue_reflected(x):
    return y_blue_int - b_blue * (x - x_blue_int) + a_blue * (x - x_blue_int)**2

# Находим пересечение отражённых кривых (численно)
x_search = np.linspace(max(x_red_int, x_blue_int), x_right + 2.0, 1000)
diff_ref = red_reflected(x_search) - blue_reflected(x_search)
sign_changes = np.where(np.diff(np.sign(diff_ref)) != 0)[0]
if len(sign_changes) > 0:
    idx_cross = sign_changes[0]
    x1_cross = x_search[idx_cross]
    x2_cross = x_search[idx_cross+1]
    y1_cross = red_reflected(x1_cross) - blue_reflected(x1_cross)
    y2_cross = red_reflected(x2_cross) - blue_reflected(x2_cross)
    x_cross = x1_cross - y1_cross * (x2_cross - x1_cross) / (y2_cross - y1_cross)
    y_cross = red_reflected(x_cross)
else:
    x_cross = None
    y_cross = None

# Строим отражённые участки, если есть пересечение
if x_cross is not None and x_cross > x_red_int and x_cross > x_blue_int:
    x_red_ref = np.linspace(x_red_int, x_cross, 100)
    y_red_ref = red_reflected(x_red_ref)
    ax.plot(x_red_ref, y_red_ref, color='black', linestyle='--', lw=1.5)

    x_blue_ref = np.linspace(x_blue_int, x_cross, 100)
    y_blue_ref = blue_reflected(x_blue_ref)
    ax.plot(x_blue_ref, y_blue_ref, color='black', linestyle='--', lw=1.5)

    ax.plot(x_cross, y_cross, 'ko', markersize=4)
else:
    x_cross = None

# ------------------------------------------------
# ЗЕЛЁНАЯ ОБЛАСТЬ (до первого пересечения характеристик)
# ------------------------------------------------
# Находим ПЕРВОЕ пересечение отражённых кривых (численно)
x_search = np.linspace(x_throat, x_right + 2.0, 1000)
diff_ref = red_curve(x_search) - blue_curve(x_search)
sign_changes = np.where(np.diff(np.sign(diff_ref)) != 0)[0]
print(diff_ref)
if len(sign_changes) > 0:
    print('s')
    idx_cross = sign_changes[-1]
    x1_cross = x_search[idx_cross]
    x2_cross = x_search[idx_cross+1]
    y1_cross = red_curve(x1_cross) - blue_curve(x1_cross)
    y2_cross = red_curve(x2_cross) - blue_curve(x2_cross)
    x_cross_left = x1_cross - y1_cross * (x2_cross - x1_cross) / (y2_cross - y1_cross)
    y_cross = red_curve(x_cross_left)
else:
    x_cross_left = None
    y_cross = None


if x_cross_left is not None:
    # Область между падающими и отражёнными характеристиками до точки пересечения
    green_points = [(x_throat, y_throat)]
    # по красной падающей до стенки
    for x, y in zip(x_red_curve, y_red_curve):
        green_points.append((x, y))
    # по отражённой красной до пересечения
    x_red_ref_sub = np.linspace(x_red_int, x_cross_left, 50)
    y_red_ref_sub = red_curve(x_red_ref_sub)
    for x, y in zip(x_red_ref_sub, y_red_ref_sub):
        green_points.append((x, y))
    # по отражённой синей обратно от пересечения до стенки
    x_blue_ref_sub = np.linspace(x_blue_int, x_cross_left, 50)[::-1]
    y_blue_ref_sub = blue_curve(x_blue_ref_sub)
    for x, y in zip(x_blue_ref_sub, y_blue_ref_sub):
        green_points.append((x, y))
    # по синей падающей обратно к горлу
    for i in range(len(x_blue_curve)-1, -1, -1):
        green_points.append((x_blue_curve[i], y_blue_curve[i]))
    green_points.append((x_throat, -y_throat))
else:
    # если пересечения нет, оставляем старую область (до стенок)
    green_points = [(x_throat, y_throat)]
    for i in range(len(x_red_curve)):
        green_points.append((x_red_curve[i], y_red_curve[i]))
    for i in range(len(x_blue_curve)-1, -1, -1):
        green_points.append((x_blue_curve[i], y_blue_curve[i]))
    green_points.append((x_throat, -y_throat))

green_poly = patches.Polygon(green_points, closed=True, fill=False,
                             hatch='\\\\', edgecolor='green', linewidth=0)
ax.add_patch(green_poly)

# ------------------------------------------------
# ШТРИХОВКА КРАСНЫХ ОБЛАСТЕЙ (без изменений)
# ------------------------------------------------
# 2. Верхняя красная область (выше обеих характеристик)
idx_upper = np.where((x_top >= x_throat) & (x_top <= x_red_int) & (x_top <= x_red_int))[0]
if len(idx_upper) > 0:
    upper_wall_points = [(x_top[i], y_top[i]) for i in idx_upper]
    if (y_red_int > -y_throat + b_blue * (x_red_int - x_throat) + a_blue * (x_red_int - x_throat)**2):
        upper_wall_points.append((x_red_int, y_red_int))
    for i in range(len(x_red_curve)-1, -1, -1):
        if (y_red_curve[i] > -y_throat + b_blue * (x_red_curve[i] - x_throat) + a_blue * (x_red_curve[i] - x_throat)**2):
            upper_wall_points.append((x_red_curve[i], y_red_curve[i]))
    red_upper_poly = patches.Polygon(upper_wall_points, closed=True, fill=False,
                                     hatch='////', edgecolor='red', linewidth=0)
    ax.add_patch(red_upper_poly)

# 3. Нижняя красная область (ниже обеих характеристик)
idx_lower = np.where((x_top >= x_throat) & (x_top <= x_blue_int))[0]
if len(idx_lower) > 0:
    lower_wall_points = [(x_top[i], -y_top[i]) for i in idx_lower]
    if (y_blue_int < y_throat + b_red * (x_blue_int - x_throat) + a_red * (x_blue_int - x_throat)**2):
        lower_wall_points.append((x_blue_int, y_blue_int))
    for i in range(len(x_blue_curve)-1, -1, -1):
        if (y_blue_curve[i] < y_throat + b_red * (x_blue_curve[i] - x_throat) + a_red * (x_blue_curve[i] - x_throat)**2):
            lower_wall_points.append((x_blue_curve[i], y_blue_curve[i]))
    red_lower_poly = patches.Polygon(lower_wall_points, closed=True, fill=False,
                                     hatch='////', edgecolor='red', linewidth=0)
    ax.add_patch(red_lower_poly)



x_right_red_ref = np.linspace(x_cross_left, x_cross, 100)
y_right_red_ref = red_reflected(x_right_red_ref)
x_right_blue_ref = np.linspace(x_cross_left, x_cross, 100)
y_right_blue_ref = blue_reflected(x_right_blue_ref)
x_right_red_curve = np.linspace(x_cross_left, x_cross, 100)
y_right_red_curve = red_curve(x_right_red_curve)
x_right_blue_curve = np.linspace(x_cross_left, x_cross, 100)
y_right_blue_curve = blue_curve(x_right_blue_curve)
print(x_cross_left, x_cross)
if x_cross is not None:
    points = []
    # red_curve (от горла до стенки)
    for x, y in zip(x_right_red_curve, y_right_red_curve):
        if(y > np.min(y_red_curve)):
            points.append((x, y))
    # red_reflected (от стенки до пересечения)
    for x, y in zip(x_right_red_ref, y_right_red_ref):
        if(y > np.min(y_red_curve)):
            points.append((x, y))
    # blue_reflected (от пересечения до стенки) – идём в обратном порядке
    for x, y in zip(x_right_blue_ref[::-1], y_right_blue_ref[::-1]):
        if(y < np.max(y_blue_curve)):
            points.append((x, y))
    # blue_curve (от стенки до горла) – идём в обратном порядке
    for i in range(len(x_right_blue_curve)-1, -1, -1):
        if(y < np.max(y_blue_curve)):
            points.append((x_right_blue_curve[i], y_right_blue_curve[i]))
    # замыкаем через нижнюю точку горла
    # points.append((x_throat, -y_throat))

    blue_poly = patches.Polygon(points, closed=True, fill=False,
                                hatch='\\\\', edgecolor='blue', linewidth=1)
    ax.add_patch(blue_poly)




# --- Стрелки потока (M < 1) ---
for y in [-0.25, 0.3]:
    ax.arrow(0.2, y, 0.6, 0, head_width=0.1, head_length=0.15,
             fc='black', ec='black')

# --- Текстовые метки ---
ax.text(0.1, 0, r'M < 1', fontsize=12)
ax.text(1.3, 0.4, r'M = 1', fontsize=12)

# --- Легенда справа ---
ax.scatter(5, 1.5, marker=r'$\backslash\backslash\backslash\backslash$', s=200, 
           facecolors='none', edgecolors='green', linewidths=1.5)
ax.text(5.2, 1.5, '- задача Коши', va='center', fontsize=12, color='green')

ax.scatter(5, 1.0, color='red', marker=r'$\slash\slash\slash\slash$',s=400,  facecolors='none', edgecolors='red')
ax.text(5.2, 1.0, '- смешанная задача', va='center', fontsize=12, color='red')

ax.scatter(5, 0.5, color='blue', marker=r'$\backslash\backslash\backslash\backslash$',s=200,  facecolors='none', edgecolors='blue')
ax.text(5.2, 0.5, '- задача Гурса', va='center', fontsize=12, color='blue')

plt.tight_layout()
plt.show()