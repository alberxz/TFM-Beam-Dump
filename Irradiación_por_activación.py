import numpy as np
import matplotlib.pyplot as plt

# Radioisótopos con su actividad y vida media, datos sacados del inventario isotópico
isotopos = {
    r"$^{64}$Cu": {
        "actividad": 1.01e13,   # Bq
        "T12": 4.57e4           # s
    },
    r"$^{58}$Co": {
        "actividad": 3.97e9,    # Bq
        "T12": 6.12e6           # s
    },
    r"$^{51}$Cr": {
        "actividad": 1.06e11,   # Bq
        "T12": 2.39e6           # s
    },
    r"$^{60}$Co": {
        "actividad": 1.09e9,    # Bq
        "T12": 1.66e8           # s
    }
}

# Paleta de colores
colores = ["#0072B2", "#D55E00", "#009E73", "#CC79A7"]

#Cálculo lambda
for isotopo, datos in isotopos.items():
    datos["lambda"] = np.log(2) / datos["T12"]


t_inicio = 10 ** 4
t_fin = 10 ** 8

t = np.logspace(np.log10(t_inicio), np.log10(t_fin), 2000)

# Tiempos de irradiación

t_1_dia = 1 * 24 * 3600
t_1_mes = 30.44 * 24 * 3600
t_6_meses = 6 * 30.44 * 24 * 3600

referencias = [
    (t_1_dia, "1 día"),
    (t_1_mes, "1 mes"),
    (t_6_meses, "6 meses"),
]

# Representación
# ========================================

plt.style.use("seaborn-v0_8-whitegrid")

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.edgecolor": "#444444",
    "axes.labelcolor": "#222222",
    "text.color": "#222222",
    "xtick.color": "#444444",
    "ytick.color": "#444444",
})

fig, ax = plt.subplots(figsize=(10, 6.2), dpi=150)


for (isotopo, datos), color in zip(isotopos.items(), colores):

    lamb = datos["lambda"]
    actividad_normalizada = (1 - np.exp(-lamb * t)) * 100

    ax.plot(
        t,
        actividad_normalizada,
        linewidth=2.6,
        color=color,
        label=isotopo,
        solid_capstyle="round",
        zorder=3,
    )

# Añadimos líneas de tiempo de irradiación verticales
for x, texto in referencias:
    ax.axvline(
        x,
        linestyle=(0, (5, 4)),
        linewidth=1.1,
        color="#888888",
        zorder=1,
    )
    ax.text(
        x,
        102.5,
        texto,
        ha="center",
        va="bottom",
        fontsize=9.5,
        color="#666666",
        rotation=0,
    )

ax.set_xscale("log")
ax.set_xlim(t_inicio, t_fin)
ax.set_ylim(0, 108)

# Etiquetas y título
ax.set_xlabel("Tiempo de irradiación [s]", fontsize=12, labelpad=8)
ax.set_ylabel(
    r"Actividad relativa a saturación, $A/A_{sat}$ [%]",
    fontsize=12,
    labelpad=8,
)
ax.set_title(
    "Evolución de la actividad durante la irradiación",
    fontsize=14,
    fontweight="bold",
    pad=14,
)

ax.grid(True, which="major", linestyle="-", linewidth=0.6, alpha=0.35)
ax.grid(True, which="minor", linestyle=":", linewidth=0.4, alpha=0.2)
ax.minorticks_on()

for spine in ["top", "right"]:
    ax.spines[spine].set_visible(False)

# Leyenda de isótopos
legend = ax.legend(
    title="Radioisótopo",
    loc="lower right",
    frameon=True,
    framealpha=0.92,
    edgecolor="#cccccc",
    fontsize=10.5,
    title_fontsize=11,
)
legend.get_frame().set_linewidth(0.8)

fig.tight_layout()

# Guarda la imagen en la misma carpeta donde está este script
fig.savefig("actividad_irradiacion.png", dpi=200, bbox_inches="tight")

plt.show()

# Muestra los distintos valores numéricos calculados
tiempos_comparacion = np.array([t_1_dia, t_1_mes, t_6_meses])

print("\nActividad relativa respecto a saturación:\n")

for isotopo, datos in isotopos.items():
    lamb = datos["lambda"]
    valores = (1 - np.exp(-lamb * tiempos_comparacion)) * 100

    print(isotopo)
    print(f"  1 día:    {valores[0]:.3f} %")
    print(f"  1 mes:    {valores[1]:.3f} %")
    print(f"  6 meses:  {valores[2]:.3f} %")
    print()
