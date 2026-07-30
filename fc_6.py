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
    'Co-57': 271.8 * 24 * 3600,
    'Co-58': 70.8 * 24 * 3600,
    'Na-24': 15 * 3600,
    'Co-55': 17.53 * 3600,
    'Fe-59': 44.51 * 24 * 3600,
    'Mo-99': 66 * 3600,
    'Mn-54': 312.2 * 24 * 3600,
    'Ta-182': 114.4 * 24 * 3600,
    'Co-60': 5.27 * 365.25 * 24 * 3600,
    'Cu-61': 3.33 * 3600,
    #'As-76': 26.24 * 3600,
    #'K-42': 12.4 * 3600,
    #'Ag-110m': 249.8 * 24 * 3600,
    #'Si-31': 157.2 * 60,
    #'Cu-66': 5.1 * 60,
    'Co-56': 77.2 * 24 * 3600,
    'Sb-124': 60.2 * 24 * 3600,
    #'Mn-51': 46.2 * 60,
    #'Ar-37': 35.01 * 24 * 3600,
    'Ar-41': 1.8 * 3600,
    'V-48': 15.9735 * 24 * 3600,
    #'Pb-203': 51.9 * 3600,
    'Tc-96': 4.28 * 24 * 3600,
    'Tc-93': 2.75 * 3600,
    #'Cd-115': 53.46 * 3600,
    'Mn-52': 5.59 * 24 * 3600,
    'Nb-92m': 10.15 * 24 * 3600,
    'Na-22': 2.6 * 365.25 * 24 * 3600,
    'Tc-95m': 61 * 24 * 3600,
    'Tc-95': 20 * 3600,
    #'W-187': 23.72 * 3600,
    'Mn-52m': 21 * 60,
    #'Mo-93m': 6.85 * 3600,
    #'N-13': 9.97 * 60,
    #'In-113m': 99 * 60,
    'Sc-47': 3.3492 * 24 * 3600,
    'Sc-46': 83.79 * 24 * 3600,
    #'Cu-62': 9.7 * 60,
    #'V-47': 32.6 * 60,
    #'Ca-47': 4.536 * 24 * 3600,
    'Tc-101': 14.2 * 60,
    #'Zr-89': 78.41 * 3600,
    'Sc-44': 4.04 * 3600,
    #'Sc-48': 43.67 * 3600,
    #'Sb-125': 2.76 * 365.25 * 24 * 3600,
    'Mg-27': 9.45 * 60,
    #'W-181': 121.2 * 24 * 3600,
    #'Ni-57': 35.60 * 3600,
    #'Hg-203': 46.6 * 24 * 3600,
    #'Nb-96': 23.4 * 3600,
    #'Ag-106m': 8.28 * 24 * 3600,
    #'Be-7': 53.2 * 24 * 3600,
    #'Nb-94': 20.3 * 365.25 * 24 * 3600,
    #'Ti-45': 3.08 * 3600,
    #'K-43': 22.3 * 3600,
    #'K-40': 1.277e+9 * 365.25 * 24 * 3600
}

A_t0 = {
    'Cu-64': 8.83e12,
    'Mn-56': 2.24e11,
    'Cr-51': 1.41e11,
    'Zn-65': 3.96e10,
    'Fe-55': 1.11e10,
    'Co-57': 9.67e9,
    'Co-58': 6.35e9,
    'Na-24': 4.42e9,
    'Co-55': 2.51e9,
    'Fe-59': 2.47e9,
    'Mo-99': 2.26e9,
    'Mn-54': 1.46e9,
    'Ta-182': 1.46e9,
    'Co-60': 1.45e9,
    'Cu-61': 1.04e9,
    #'As-76': 5.66e8,
    #'K-42': 5.21e8,
    #'Ag-110m': 3.97e8,
    #'Si-31': 3.81e8,
    #'Cu-66': 2.96e8,
    'Co-56': 2.27e8,
    'Sb-124': 1.68e8,
    #'Mn-51': 1.31e8,
    #'Ar-37': 1.25e8,
    'Ar-41': 51190034.0,
    'V-48': 18791046.0,
    #'Pb-203': 16663212.0,
    'Tc-96': 16001541.0,
    'Tc-93': 13189848.0,
    #'Cd-115': 11418342.0,
    'Mn-52': 10937742.0,
    'Nb-92m': 10876231.0,
    'Na-22': 4975141.0,
    'Tc-95m': 4845269.0,
    'Tc-95': 4813680.0,
    #'W-187': 4123917.0,
    'Mn-52m': 4113556.0,
    #'Mo-93m': 2739233.0,
    #'N-13': 2293626.0,
    #'In-113m': 1311431.0,
    'Sc-47': 1311089.0,
    'Sc-46': 1201343.0,
    #'Cu-62': 923287.7,
    #'V-47': 874008.3,
    #'Ca-47': 704104.8,
    'Tc-101': 435116.8,
    #'Zr-89': 326132.4,
    'Sc-44': 260541.8,
    #'Sc-48': 226211.0,
    #'Sb-125': 188703.8,
    'Mg-27': 160874.2,
    #'W-181': 68532.13,
    #'Ni-57': 63494.65,
    #'Hg-203': 49887.93,
    #'Nb-96': 31806.13,
    #'Ag-106m': 15866.15,
    #'Be-7': 8023.706,
    #'Nb-94': 2654.542,
    #'Ti-45': 691.1196,
    #'K-43': 95.5143,
    #'K-40': 0.048396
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