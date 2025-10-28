import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

# Устанавливаем русские шрифты
plt.rcParams['font.family'] = 'DejaVu Sans'

# Данные из таблицы
U_exp = np.array([4.3, 7.8, 13.15, 17.1, 21.35])  # U_exp, мВ
R_H = np.array([0.43, 0.4, 0.4383, 0.4275, 0.427])  # R_H, м³/Кл

# Погрешности
delta_U = 0.67  # ±0.67 мВ
delta_R = 0.05  # ±0.05 м³/Кл

# Создаем массивы погрешностей
delta_U_array = np.full_like(U_exp, delta_U)
delta_R_array = np.full_like(R_H, delta_R)

# Статистика
R_H_mean = np.mean(R_H)
R_H_std = np.std(R_H)

# Построение графика
fig, ax = plt.subplots(figsize=(10, 7))

# УВЕЛИЧЕННАЯ МИЛЛИМЕТРОВАЯ БУМАГА - более частые деления
ax.set_axisbelow(True)

# Основная сетка (крупная) - шаг 0.02 по Y, 2 по X
ax.grid(True, which='major', linestyle='-', alpha=0.4, color='black', linewidth=0.8)
# Вспомогательная сетка (мелкая) - шаг 0.01 по Y, 1 по X
ax.grid(True, which='minor', linestyle='-', alpha=0.2, color='gray', linewidth=0.4)

# Устанавливаем более частые деления для миллиметровки
ax.xaxis.set_major_locator(plt.MultipleLocator(2))    # Основные деления каждые 2 мВ
ax.xaxis.set_minor_locator(plt.MultipleLocator(1))    # Вспомогательные каждые 1 мВ
ax.yaxis.set_major_locator(plt.MultipleLocator(0.02)) # Основные деления каждые 0.02
ax.yaxis.set_minor_locator(plt.MultipleLocator(0.01)) # Вспомогательные каждые 0.01

# Точки с погрешностями
ax.errorbar(U_exp, R_H, xerr=delta_U_array, yerr=delta_R_array,
           fmt='o', color='red', markersize=8, capsize=5, capthick=2,
           label='Эксперимент', elinewidth=2, zorder=5, alpha=0.8)

# Горизонтальная линия среднего значения коэффициента Холла
ax.axhline(y=R_H_mean, color='blue', linewidth=2.5, 
           label=f'Среднее значение', zorder=4)

# Оформление
ax.set_xlabel('U, мВ', fontsize=12)
ax.set_ylabel('R_H, м³/Кл', fontsize=12)
ax.set_title('Зависимость коэффициента Холла от напряжения', fontsize=14)

# Устанавливаем границы
x_margin = delta_U + 5
y_margin = delta_R + 0.08

ax.set_xlim(min(U_exp) - x_margin, max(U_exp) + x_margin)
ax.set_ylim(min(R_H) - y_margin, max(R_H) + y_margin)

ax.legend(fontsize=10)


plt.tight_layout()

# Сохранение
plt.savefig('hall_coefficient_vs_voltage_mm.png', dpi=300, bbox_inches='tight')

plt.show()