import matplotlib.pyplot as plt

# ==========================================================
# DADOS
# ==========================================================

anos = [
    2007, 2010, 2014, 2015, 2016, 2017,
    2018, 2020, 2021, 2022, 2023, 2024
]

publicacoes = [
    2, 4, 6, 10, 11, 13,
    16, 17, 18, 19, 20, 23
]

# ==========================================================
# CONFIGURAÇÃO
# ==========================================================

plt.style.use("seaborn-v0_8-whitegrid")

fig, ax = plt.subplots(figsize=(11, 6))

# ==========================================================
# LINHA
# ==========================================================

ax.plot(
    anos,
    publicacoes,
    color="#1f77b4",
    linewidth=2.8,
    marker="o",
    markersize=8,
    markerfacecolor="white",
    markeredgecolor="#1f77b4",
    markeredgewidth=2
)

# ==========================================================
# VALORES SOBRE OS PONTOS
# ==========================================================

for x, y in zip(anos, publicacoes):
    ax.text(
        x,
        y + 0.45,
        str(y),
        ha="center",
        va="bottom",
        fontsize=10,
        color="#404040"
    )

# ==========================================================
# EIXOS
# ==========================================================

ax.set_xlabel(
    "Ano",
    fontsize=13,
    fontweight="bold"
)

ax.set_ylabel(
    "Publicações acumuladas",
    fontsize=13,
    fontweight="bold"
)

ax.set_xticks(anos)

ax.tick_params(
    axis="x",
    labelsize=11
)

ax.tick_params(
    axis="y",
    labelsize=11
)

ax.set_xlim(2006.5, 2024.7)

ax.set_ylim(0, 24)

# ==========================================================
# GRADE
# ==========================================================

ax.grid(
    axis="y",
    linestyle="--",
    linewidth=0.7,
    alpha=0.35
)

ax.grid(
    axis="x",
    visible=False
)

# ==========================================================
# BORDAS
# ==========================================================

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

ax.spines["left"].set_color("#555555")
ax.spines["bottom"].set_color("#555555")

ax.spines["left"].set_linewidth(1.1)
ax.spines["bottom"].set_linewidth(1.1)

# ==========================================================
# SALVAR
# ==========================================================

plt.tight_layout()

plt.savefig(
    "publicacoes_ano.png",
    dpi=600,
    bbox_inches="tight"
)

plt.show()