import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import numpy as np
from pathlib import Path

# ── Configuración de estilo ──────────────────────────────────────────────────
plt.rcParams.update({
    "figure.facecolor": "#0f0f1a",
    "axes.facecolor":   "#1a1a2e",
    "axes.edgecolor":   "#444466",
    "axes.labelcolor":  "#ccccee",
    "xtick.color":      "#888899",
    "ytick.color":      "#888899",
    "grid.color":       "#2a2a44",
    "grid.linestyle":   "--",
    "grid.alpha":       0.5,
    "text.color":       "#ccccee",
    "font.family":      "monospace",
})

RESULTS = Path.home() / "proyecto-verilogA" / "results"

# ── Función de lectura ───────────────────────────────────────────────────────
def leer_sp(path):
    """Lee un archivo wrdata de ngspice.
    Formato de 6 columnas: time time time vin time vout
    Columnas útiles: 0=time, 3=vin, 5=vout
    """
    data = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith(("*", ".")):
                continue
            cols = line.split()
            if len(cols) >= 6:
                try:
                    data.append([float(cols[0]), float(cols[3]), float(cols[5])])
                except ValueError:
                    continue
    arr = np.array(data)
    return arr[:, 0] * 1e3, arr[:, 1], arr[:, 2]   # tiempo en ms

# ── Parámetros de los 6 casos del batch ─────────────────────────────────────
casos_info = [
    {"gain": 2,  "amp": 0.1, "label": "Av=2, Vin=0.1V"},
    {"gain": 2,  "amp": 0.3, "label": "Av=2, Vin=0.3V"},
    {"gain": 5,  "amp": 0.1, "label": "Av=5, Vin=0.1V"},
    {"gain": 5,  "amp": 0.3, "label": "Av=5, Vin=0.3V"},
    {"gain": 10, "amp": 0.1, "label": "Av=10, Vin=0.1V"},
    {"gain": 10, "amp": 0.3, "label": "Av=10, Vin=0.3V (SAT)"},
]

COLORS_IN  = "#00d4ff"
COLORS_OUT = "#ff4d8d"
COLORS_SAT = "#ffaa00"

# ════════════════════════════════════════════════════════════════════════════
# FIGURA 1 — base.txt: señal con saturación
# ════════════════════════════════════════════════════════════════════════════
base_path = RESULTS / "base.txt"
if base_path.exists():
    t, vin, vout = leer_sp(base_path)

    fig1, ax = plt.subplots(figsize=(10, 4))
    fig1.suptitle("Amplificador con saturación — base.txt  (Av=10, Vin=0.3V)",
                  fontsize=13, fontweight="bold", color="#e0e0ff")

    ax.plot(t, vin,  color=COLORS_IN,  lw=1.5, label="Entrada  v(inp)")
    ax.plot(t, vout, color=COLORS_OUT, lw=1.8, label="Salida   v(out)")
    ax.axhline( 5, color=COLORS_SAT, lw=1, ls=":", alpha=0.7, label="Límite +5V")
    ax.axhline(-5, color=COLORS_SAT, lw=1, ls=":", alpha=0.7, label="Límite −5V")
    ax.axhline( 0, color="#555577",  lw=0.8)

    ax.set_xlabel("Tiempo (ms)")
    ax.set_ylabel("Voltaje (V)")
    ax.legend(loc="upper right", fontsize=9, framealpha=0.3)
    ax.grid(True)
    ax.set_xlim(t[0], t[-1])

    plt.tight_layout()
    plt.savefig(RESULTS / "grafica_base.png", dpi=150, bbox_inches="tight")
    print("✓ Guardada: results/grafica_base.png")
    plt.show()
else:
    print("⚠ No se encontró results/base.txt")

# ════════════════════════════════════════════════════════════════════════════
# FIGURA 2 — 6 casos del batch en subplots
# ════════════════════════════════════════════════════════════════════════════
fig2 = plt.figure(figsize=(15, 9))
fig2.suptitle("Batch de simulaciones — 6 casos (1 kHz)",
              fontsize=14, fontweight="bold", color="#e0e0ff", y=1.01)

gs = gridspec.GridSpec(2, 3, figure=fig2, hspace=0.45, wspace=0.35)

for i, info in enumerate(casos_info):
    fpath = RESULTS / f"case_{i+1}.txt"
    ax = fig2.add_subplot(gs[i // 3, i % 3])

    if fpath.exists():
        t, vin, vout = leer_sp(fpath)
        saturado = info["gain"] * info["amp"] >= 5

        color_out = COLORS_SAT if saturado else COLORS_OUT

        ax.plot(t, vin,  color=COLORS_IN, lw=1.2, label="Entrada")
        ax.plot(t, vout, color=color_out, lw=1.8, label="Salida")

        if saturado:
            ax.axhline( 5, color="#ff6600", lw=0.8, ls=":", alpha=0.8)
            ax.axhline(-5, color="#ff6600", lw=0.8, ls=":", alpha=0.8)

        ax.axhline(0, color="#444466", lw=0.7)
        ax.set_title(info["label"], fontsize=9, pad=4,
                     color="#ffaacc" if saturado else "#aaccff")
        ax.set_xlabel("Tiempo (ms)", fontsize=7)
        ax.set_ylabel("Voltaje (V)", fontsize=7)
        ax.legend(fontsize=7, framealpha=0.2, loc="upper right")
        ax.grid(True)
        ax.set_xlim(t[0], t[-1])
        ax.tick_params(labelsize=7)
    else:
        ax.text(0.5, 0.5, f"case_{i+1}.txt\nno encontrado",
                ha="center", va="center", color="#ff6666", fontsize=9)
        ax.set_title(info["label"], fontsize=9)

plt.savefig(RESULTS / "grafica_batch.png", dpi=150, bbox_inches="tight")
print("✓ Guardada: results/grafica_batch.png")
plt.show()

# ════════════════════════════════════════════════════════════════════════════
# FIGURA 3 — Comparativa de salidas de todos los casos
# ════════════════════════════════════════════════════════════════════════════
fig3, ax3 = plt.subplots(figsize=(11, 5))
fig3.suptitle("Comparativa de salidas — todos los casos",
              fontsize=13, fontweight="bold", color="#e0e0ff")

palette = ["#00d4ff","#ff4d8d","#a0ff60","#ffaa00","#cc88ff","#ff8844"]

for i, info in enumerate(casos_info):
    fpath = RESULTS / f"case_{i+1}.txt"
    if fpath.exists():
        t, _, vout = leer_sp(fpath)
        ax3.plot(t, vout, color=palette[i], lw=1.6, label=info["label"])

ax3.axhline( 5, color="#ffaa00", lw=1, ls=":", alpha=0.6, label="±5V (sat)")
ax3.axhline(-5, color="#ffaa00", lw=1, ls=":", alpha=0.6)
ax3.axhline( 0, color="#555577", lw=0.8)
ax3.set_xlabel("Tiempo (ms)")
ax3.set_ylabel("Voltaje de salida (V)")
ax3.legend(fontsize=8, framealpha=0.3, loc="upper right")
ax3.grid(True)

plt.tight_layout()
plt.savefig(RESULTS / "grafica_comparativa.png", dpi=150, bbox_inches="tight")
print("✓ Guardada: results/grafica_comparativa.png")
plt.show()

print("\n✅ ¡Listo! Se generaron 3 gráficas en la carpeta results/")
