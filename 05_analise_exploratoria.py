import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# =====================================================
# LEITURA
# =====================================================

print("\nLendo base espacial...")

df = pd.read_csv(
    "resultados/base_final_espacial.csv",
    low_memory=False
)

# =====================================================
# VARIÁVEL
# =====================================================

var = "consumo_l_hab_dia"

# =====================================================
# REMOVER APENAS NaN
# =====================================================

dados = df[var].dropna()

# =====================================================
# ESTATÍSTICAS DESCRITIVAS
# =====================================================

print("\n===================================")
print("ESTATÍSTICAS DESCRITIVAS")
print("===================================\n")

print(dados.describe())

print("\nCoeficiente de variação:")

cv = (
    dados.std() /
    dados.mean()
) * 100

print(round(cv,2), "%")

# =====================================================
# QUANTIS
# =====================================================

print("\n===================================")
print("QUANTIS")
print("===================================\n")

for q in [0.90,0.95,0.99]:

    valor = dados.quantile(q)

    print(
        f"P{int(q*100)}:",
        round(valor,2)
    )

# =====================================================
# MAIORES VALORES
# =====================================================

print("\n===================================")
print("MAIORES CONSUMOS")
print("===================================\n")

print(
    df[
        [
            "CD_SETOR",
            "consumo_l_hab_dia"
        ]
    ]
    .sort_values(
        "consumo_l_hab_dia",
        ascending=False
    )
    .head(20)
)

# =====================================================
# HISTOGRAMA
# =====================================================

plt.figure(figsize=(10,6))

plt.hist(
    dados,
    bins=50
)

plt.xlabel("Consumo (L/hab.dia)")
plt.ylabel("Frequência")
plt.title("Histograma do consumo de água")

plt.grid(alpha=0.3)

plt.savefig(
    "resultados/histograma_consumo.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# =====================================================
# BOXPLOT
# =====================================================

plt.figure(figsize=(10,4))

plt.boxplot(
    dados,
    vert=False
)

plt.xlabel("Consumo (L/hab.dia)")
plt.title("Boxplot do consumo de água")

plt.grid(alpha=0.3)

plt.savefig(
    "resultados/boxplot_consumo.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# =====================================================
# HISTOGRAMA LIMITADO P99
# =====================================================

p99 = dados.quantile(0.99)

dados_p99 = dados[
    dados <= p99
]

plt.figure(figsize=(10,6))

plt.hist(
    dados_p99,
    bins=50
)

plt.xlabel("Consumo (L/hab.dia)")
plt.ylabel("Frequência")

plt.title(
    "Histograma do consumo (até P99)"
)

plt.grid(alpha=0.3)

plt.savefig(
    "resultados/histograma_consumo_p99.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# =====================================================
# FIM
# =====================================================

print("\nAnálise exploratória concluída.")