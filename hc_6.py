import numpy as np
import matplotlib.pyplot as plt
import matplotlib.cm as cm

# Número de intervalos en una escala logarítmica
t = np.logspace(0, 8, 100000)

# Tiempo cuando se realizó la medida (1 hora = 3600 s)
t0 = 3600

# Diccionario con el periodo de semidesintegración (T_1/2) en SEGUNDOS
half_lives = {
    'Cu-64': 12.7 * 3600,
    'Mn-56': 2.5789 * 3600,
    'Cr-51': 27.7 * 24 * 3600,
    'Zn-65': 244.26 * 24 * 3600,
    'Fe-55': 2.73 * 365.25 * 24 * 3600,
    'Co-58': 70.8 * 24 * 3600,
    'Fe-59': 44.51 * 24 * 3600,
    'Mo-99': 66 * 3600,
    'Co-60': 5.27 * 365.25 * 24 * 3600,
    'Ta-182': 114.4 * 24 * 3600,
    'Mn-54': 312.2 * 24 * 3600,
    #'As-76': 26.24 * 3600,
    #'Cu-66': 5.1 * 60,
    #'Ag-110m': 249.8 * 24 * 3600,
    'Co-57': 271.8 * 24 * 3600,
    'Na-24': 15 * 3600,
    'Sb-124': 60.2 * 24 * 3600,
    'Cu-61': 3.33 * 3600,
    #'Si-31': 157.2 * 60,
    'Co-55': 17.53 * 3600,
    'Ar-41': 1.8 * 3600,
    'Co-56': 77.2 * 24 * 3600,
    #'K-42': 12.4 * 3600,
    #'Pb-203': 51.9 * 3600,
    'Nb-92m': 10.15 * 24 * 3600,
    #'Cd-115': 53.46 * 3600,
    #'Ar-37': 35.01 * 24 * 3600,
    'Sc-47': 3.3492 * 24 * 3600,
    #'In-113m': 99 * 60,
    'Sc-46': 83.79 * 24 * 3600,
    #'Zr-89': 78.41 * 3600,
    #'W-187': 23.72 * 3600,
    #'N-13': 9.97 * 60,
    #'Sc-48': 43.67 * 3600,
    'Mn-52': 5.59 * 24 * 3600,
    #'Cu-62': 9.7 * 60,
    #'Sb-125': 2.76 * 365.25 * 24 * 3600,
    'Mn-52m': 21 * 60,
    #'Hg-203': 46.6 * 24 * 3600,
    #'Nb-96': 23.4 * 3600,
    #'Ca-47': 4.536 * 24 * 3600,
    #'Ag-106m': 8.28 * 24 * 3600,
    #'W-181': 121.2 * 24 * 3600,
    #'Nb-94': 20.3 * 365.25 * 24 * 3600,
    #'As-74': 18 * 24 * 3600,
    #'K-40': 1.277e+9 * 365.25 * 24 * 3600
}

A_t0 = {
    'Cu-64': 1.01e13,
    'Mn-56': 1.66e11,
    'Cr-51': 1.06e11,
    'Zn-65': 4.66e10,
    'Fe-55': 8.16e9,
    'Co-58': 3.97e9,
    'Fe-59': 1.8e9,
    'Mo-99': 1.35e9,
    'Co-60': 1.09e9,
    'Ta-182': 9.06e8,
    'Mn-54': 5.3e8,
    #'As-76': 3.64e8,
    #'Cu-66': 3.49e8,
    #'Ag-110m': 2.57e8,
    'Co-57': 1.49e8,
    'Na-24': 1.19e8,
    'Sb-124': 94821885.0,
    'Cu-61': 72620535.0,
    #'Si-31': 48940651.0,
    'Co-55': 36995229.0,
    'Ar-41': 22130629.0,
    'Co-56': 17296532.0,
    #'K-42': 14740655.0,
    #'Pb-203': 11328620.0,
    'Nb-92m': 8033007.0,
    #'Cd-115': 6347489.0,
    #'Ar-37': 3437374.0,
    'Sc-47': 752985.4,
    #'In-113m': 739233.0,
    'Sc-46': 553097.2,
    #'Zr-89': 250727.6,
    #'W-187': 206742.4,
    #'N-13': 186369.0,
    #'Sc-48': 181033.5,
    'Mn-52': 155568.5,
    #'Cu-62': 113665.3,
    #'Sb-125': 101583.3,
    'Mn-52m': 75776.06,
    #'Hg-203': 31383.29,
    #'Nb-96': 24886.22,
    #'Ca-47': 19804.6,
    #'Ag-106m': 11691.88,
    #'W-181': 2797.639,
    #'Nb-94': 1408.93,
    #'As-74': 324.8531,
    #'K-40': 0.000751
}

# Se extraen tantos colores como isótopos haya en el diccionario
num_isotopes = len(half_lives)
colors = cm.turbo(np.linspace(0, 1, num_isotopes))

fig, ax1 = plt.subplots(figsize=(10, 6))

for (iso, T12), color in zip(half_lives.items(), colors):
    lmbda = np.log(2) / T12
    # Cálculo de la actividad en función del tiempo referenciado a t0
    A_t = A_t0[iso] * np.exp(-lmbda * (t - t0))
    
    lw = 2.5 if iso == 'Rest' else 1.5
    ax1.plot(t, A_t, label=iso, color=color, linewidth=lw)

# Configuración de los ejes principales
ax1.set_xscale('log')
ax1.set_yscale('log')
ax1.set_xlabel('Time (s)')
ax1.set_ylabel('Activity (Bq)')
ax1.set_ylim(1e4, 1e14)
ax1.set_xlim(1, 1e8)
ax1.grid(True, which="major", ls="-", color='0.8')

# Leyenda con doble columna (ncol=2) para que quepan todos los isótopos
ax1.legend(loc='center left', bbox_to_anchor=(1.05, 0.5), borderaxespad=0., ncol=2, fontsize=8)

ax2 = ax1.twiny()
ax2.set_xscale('log')
ax2.set_xlim(ax1.get_xlim())

time_ticks = [1, 60, 3600, 86400, 604800, 2629800, 3.154e+07]
time_labels = ['Segundo', 'Minuto', 'Hora', 'Día', 'Semana', 'Mes', 'Año']

ax2.set_xticks(time_ticks)
ax2.set_xticklabels(time_labels, rotation=90, verticalalignment='bottom')
ax2.tick_params(axis='x', which='minor', bottom=False, top=False)

for tick in time_ticks:
    ax1.axvline(x=tick, color='gray', linestyle='--', alpha=0.5, zorder=0)

plt.tight_layout()
plt.show()