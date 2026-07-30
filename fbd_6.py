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
    'Na-24': 15 * 3600,
    #'Ag-110m': 249.8 * 24 * 3600,
    #'Cu-66': 5.1 * 60,
    'Co-57': 271.8 * 24 * 3600,
    'Sb-124': 60.2 * 24 * 3600,
    #'Si-31': 157.2 * 60,
    'Cu-61': 3.33 * 3600,
    #'K-42': 12.4 * 3600,
    'Co-55': 17.53 * 3600,
    'Ar-41': 1.8 * 3600,
    #'Pb-203': 51.9 * 3600,
    #'Ar-37': 35.01 * 24 * 3600,
    'Co-56': 77.2 * 24 * 3600,
    #'Cd-115': 53.46 * 3600,
    'Nb-92m': 10.15 * 24 * 3600,
    #'In-113m': 99 * 60,
    'Sc-47': 3.3492 * 24 * 3600,
    #'Mn-51': 46.2 * 60,
    #'W-187': 23.72 * 3600,
    'Sc-46': 83.79 * 24 * 3600,
    'Mn-52': 5.59 * 24 * 3600,
    #'N-13': 9.97 * 60,
    #'Zr-89': 78.41 * 3600,
    #'Sc-48': 43.67 * 3600,
    #'Sb-125': 2.76 * 365.25 * 24 * 3600,
    'V-48': 15.9735 * 24 * 3600,
    #'Cu-62': 9.7 * 60,
    'Tc-95': 20 * 3600,
    'Mn-52m': 21 * 60,
    #'Ca-47': 4.536 * 24 * 3600,
    'Tc-96': 4.28 * 24 * 3600,
    #'Hg-203': 46.6 * 24 * 3600,
    #'Mo-93m': 6.85 * 3600,
    #'Nb-96': 23.4 * 3600,
    #'Ag-106m': 8.28 * 24 * 3600,
    #'V-47': 32.6 * 60,
    #'W-181': 121.2 * 24 * 3600,
    #'Nb-94': 20.3 * 365.25 * 24 * 3600,
    #'As-74': 18 * 24 * 3600,
    #'Ni-57': 35.60 * 3600,
    #'Be-7': 53.2 * 24 * 3600,
    #'Na-22': 2.6 * 365.25 * 24 * 3600,
    #'K-43': 22.3 * 3600,
    #'K-40': 1.277e+9 * 365.25 * 24 * 3600
}

A_t0 = {
    'Cu-64': 1.04e13,
    'Mn-56': 2.6e11,
    'Cr-51': 1.65e11,
    'Zn-65': 4.66e10,
    'Fe-55': 1.29e10,
    'Co-58': 5.89e9,
    'Fe-59': 2.86e9,
    'Mo-99': 2.4e9,
    'Co-60': 1.67e9,
    'Ta-182': 1.63e9,
    'Mn-54': 8.16e8,
    #'As-76': 6.64e8,
    'Na-24': 5.29e8,
    #'Ag-110m': 4.68e8,
    #'Cu-66': 3.48e8,
    'Co-57': 2.07e8,
    'Sb-124': 1.99e8,
    #'Si-31': 98780169.0,
    'Cu-61': 80499141.0,
    #'K-42': 65297493.0,
    'Co-55': 52032639.0,
    'Ar-41': 40913607.0,
    #'Pb-203': 19748526.0,
    #'Ar-37': 18771495.0,
    'Co-56': 18048783.0,
    #'Cd-115': 13474131.0,
    'Nb-92m': 10952536.0,
    #'In-113m': 1551742.0,
    'Sc-47': 1273442.0,
    #'Mn-51': 845573.5,
    #'W-187': 805651.8,
    'Sc-46': 743486.7,
    'Mn-52': 467171.5,
    #'N-13': 456818.6,
    #'Zr-89': 302885.4,
    #'Sc-48': 248601.0,
    #'Sb-125': 222425.5,
    'V-48': 145075.7,
    #'Cu-62': 141007.6,
    'Tc-95': 130099.4,
    'Mn-52m': 102838.9,
    #'Ca-47': 87855.62,
    'Tc-96': 59930.73,
    #'Hg-203': 49167.11,
    #'Mo-93m': 36042.6,
    #'Nb-96': 30551.5,
    #'Ag-106m': 16680.05,
    #'V-47': 16185.32,
    #'W-181': 13791.18,
    #'Nb-94': 2931.897,
    #'As-74': 2357.434,
    #'Ni-57': 1290.839,
    #'Be-7': 12.4627,
    #'Na-22': 3.734999,
    #'K-43': 0.070165,
    #'K-40': 0.007307
}

# Se extraen tantos colores como isótopos haya en el diccionario
num_isotopes = len(half_lives)
colors = cm.turbo(np.linspace(0, 1, num_isotopes))

fig, ax1 = plt.subplots(figsize=(10, 6))

for (iso, T12), color in zip(half_lives.items(), colors):
    lmbda = np.log(2) / T12
    # Cálculo de la actividad en función del tiempo t0
    A_t = A_t0[iso] * np.exp(-lmbda * (t - t0))
    
    lw = 2.5 if iso == 'Rest' else 1.5
    ax1.plot(t, A_t, label=iso, color=color, linewidth=lw)

# Configuración de los ejes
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