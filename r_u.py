import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

# Устанавливаем русские шрифты
plt.rcParams['font.family'] = 'DejaVu Sans'

# Данные из таблицы
U_exp = np.array([4.3, 7.8, 13.15, 17.1, 21.35])  # U_exp, мВ
R_H = np.array([0.43, 0.4, 0.4383, 0.4275, 0.427])  # R_H, м³/Кл

# Погрешности
delta_U = 0.1  # ±0.1 мВ
delta_R = 0.01  # ±0.01 м³/Кл

# Создаем массивы погрешностей
delta_U_array = np.full_like(U_exp, delta_U)
delta_R_array = np.full_like(R_H, delta_R)

# Построение графика
fig, ax = plt.subplots(figsize=(10, 7))

# МИЛЛИМЕТРОВАЯ БУМАГА
ax.set_axisbelow(True)
ax.grid(True, which='major', linestyle='-', alpha=0.3, color='black')
ax.grid(True, which='minor', linestyle='-', alpha=0.1, color='gray')

# Устанавливаем основные и промежуточные деления
ax.xaxis.set_major_locator(plt.MultipleLocator(5))
ax.xaxis.set_minor_locator(plt.MultipleLocator(1))
ax.yaxis.set_major_locator(plt.MultipleLocator(0.05))
ax.yaxis.set_minor_locator(plt.MultipleLocator(0.01))

# Точки с погрешностями
ax.errorbar(U_exp, R_H, xerr=delta_U_array, yerr=delta_R_array,
           fmt='o', color='red', markersize=6, capsize=4, capthick=1.5,
           label='Эксперимент', elinewidth=1.5, zorder=5)

# Горизонтальная линия среднего значения коэффициента Холла
R_H_mean = np.mean(R_H)
ax.axhline(y=R_H_mean, color='blue', linewidth=2, label='Среднее значение', zorder=4)

# Оформление
ax.set_xlabel('U, мВ', fontsize=12)
ax.set_ylabel('R_H, м³/Кл', fontsize=12)
ax.set_title('Зависимость коэффициента Холла от напряжения', fontsize=14)

# Устанавливаем границы
ax.set_xlim(0, 25)
ax.set_ylim(0.35, 0.45)

ax.legend(fontsize=10)

plt.tight_layout()

# Сохранение
plt.savefig('hall_coefficient_vs_voltage.png', dpi=300, bbox_inches='tight')

plt.show()


