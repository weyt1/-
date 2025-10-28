import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

# Устанавливаем русские шрифты
plt.rcParams['font.family'] = 'DejaVu Sans'

# Данные
I = np.array([50, 100, 150, 200, 250])
U_x = np.array([4.3, 7.8, 13.15, 17.1, 21.35])

# Погрешности согласно предоставленным данным
delta_I = 17  # ±17 мкА для всех измерений
delta_U = 0.67  # ±0.67 мВ для всех измерений

# Создаем массивы погрешностей одинаковой длины с данными
delta_I_array = np.full_like(I, delta_I)
delta_U_array = np.full_like(U_x, delta_U)

# Аппроксимация
slope, intercept, r_value, p_value, std_err = stats.linregress(I, U_x)

# Построение графика
fig, ax = plt.subplots(figsize=(10, 7))

# МИЛЛИМЕТРОВАЯ БУМАГА - основная сетка с шагом 10 единиц (крупная)
ax.set_axisbelow(True)
ax.grid(True, which='major', linestyle='-', alpha=0.4, color='black', linewidth=0.5)
ax.grid(True, which='minor', linestyle='-', alpha=0.2, color='gray', linewidth=0.3)

# Устанавливаем основные и промежуточные деления
ax.xaxis.set_major_locator(plt.MultipleLocator(50))
ax.xaxis.set_minor_locator(plt.MultipleLocator(10))
ax.yaxis.set_major_locator(plt.MultipleLocator(5))
ax.yaxis.set_minor_locator(plt.MultipleLocator(1))

# Точки с погрешностями
ax.errorbar(I, U_x, xerr=delta_I_array, yerr=delta_U_array,
           fmt='o', color='red', markersize=8, capsize=6, capthick=2,
           label='Эксперимент', elinewidth=2, zorder=5, alpha=0.8)

# Линия аппроксимации
I_line = np.linspace(40, 260, 50)
U_line = slope * I_line + intercept
ax.plot(I_line, U_line, 'b-', linewidth=2, label='Линейная аппроксимация', zorder=4)

# Оформление
ax.set_xlabel('Ток I, мкА', fontsize=12)
ax.set_ylabel('Напряжение Холла U_x, мВ', fontsize=12)
ax.set_title('Зависимость напряжения Холла от тока', fontsize=14)

# Устанавливаем границы для лучшего отображения миллиметровой бумаги
ax.set_xlim(30, 270)
ax.set_ylim(2, 24)

ax.legend(fontsize=10)

plt.tight_layout()

# Сохранение
plt.savefig('hall_voltage_vs_current_mm.png', dpi=300, bbox_inches='tight')

plt.show()