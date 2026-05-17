import pandas as pd
import numpy as np
import time

# =====================================================
# INÍCIO
# =====================================================

t0 = time.time()

# =====================================================
# BASE GEOCODIFICADA
# =====================================================

print("\nLendo base geocodificada...")

geo = pd.read_csv(
    "resultados/base_geocodificada.csv",
    low_memory=False
)

print("\nShape geocodificada:")
print(geo.shape)

# =====================================================
# BASE FINAL ANTIGA
# =====================================================

print("\nLendo base final antiga...")

base_antiga = pd.read_csv(
    "resultados/base_final.csv",
    low_memory=False
)

print("\nShape base antiga:")
print(base_antiga.shape)

# =====================================================
# LIMPEZA MATRÍCULA
# =====================================================

print("\nTratando matrícula...")

geo["matricula"] = (
    geo["matricula"]
    .astype(str)
    .str.replace("-", "", regex=False)
    .str.strip()
)

base_antiga["matricula"] = (
    base_antiga["matricula"]
    .astype(str)
    .str.replace("-", "", regex=False)
    .str.strip()
)

# =====================================================
# IDENTIFICAR COLUNA CONSUMO
# =====================================================

print("\nIdentificando consumo...")

print("\nColunas base antiga:")
print(base_antiga.columns.tolist())

col_consumo = None

for c in base_antiga.columns:

    nome = c.lower()

    if (
        "consumo" in nome
        or "m3" in nome
    ):

        col_consumo = c
        break

if col_consumo is None:

    raise ValueError(
        "Coluna de consumo não encontrada"
    )

print("\nUsando coluna:")
print(col_consumo)

# =====================================================
# MERGE CONSUMO
# =====================================================

print("\nExecutando merge consumo...")

base = geo.merge(
    base_antiga[
        [
            "matricula",
            col_consumo
        ]
    ],
    on="matricula",
    how="left"
)

print("\nShape merge:")
print(base.shape)

# =====================================================
# RENOMEAR
# =====================================================

base = base.rename(
    columns={
        col_consumo: "consumo_medio_m3"
    }
)

base["consumo_medio_m3"] = pd.to_numeric(
    base["consumo_medio_m3"],
    errors="coerce"
)

# =====================================================
# TRATAMENTO NUMÉRICO
# =====================================================

for col in [
    "V0001",
    "V0002",
    "V0003",
    "V0004",
    "V0005",
    "V0006",
    "V0007",
    "AREA_KM2"
]:

    if col in base.columns:

        base[col] = pd.to_numeric(
            base[col],
            errors="coerce"
        )

# =====================================================
# INDICADORES
# =====================================================

print("\nCalculando indicadores...")

# =====================================================
# MORADORES POR DOMICÍLIO
# =====================================================
# V0005 representa:
# média de moradores por domicílio
# no setor censitário

base["moradores_por_domicilio"] = pd.to_numeric(
    base["V0005"],
    errors="coerce"
)

# =====================================================
# CONSUMO EM LITROS/HABITANTE/DIA
# =====================================================
#
# Fórmula:
#
# L/hab.dia =
# (consumo mensal m³ × 1000)
# --------------------------------
# (moradores × 30)
#
# =====================================================

base["consumo_l_hab_dia"] = (
    (
        base["consumo_medio_m3"] * 1000
    ) /
    (
        base["moradores_por_domicilio"] * 30
    )
)

# =====================================================
# TRATAMENTO DE VALORES INVÁLIDOS
# =====================================================

base.loc[
    (
        base["moradores_por_domicilio"] <= 0
    ) |
    (
        base["consumo_l_hab_dia"] <= 0
    ),
    "consumo_l_hab_dia"
] = np.nan

# =====================================================
# CHECAGEM
# =====================================================

print("\nResumo indicador:")

print(
    base["consumo_l_hab_dia"]
    .describe()
)

print("\nTaxa valores válidos:")

taxa = (
    base["consumo_l_hab_dia"]
    .notna()
    .mean()
)

print(
    round(taxa * 100, 2),
    "%"
)

# =====================================================
# SETORES
# =====================================================

print("\nSetores únicos:")

print(
    base["CD_SETOR"]
    .nunique()
)

# =====================================================
# MAIORES VALORES
# =====================================================

print("\nMaiores consumos:")

print(
    base[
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
# EXPORTAÇÃO
# =====================================================

ARQ = (
    "resultados/base_final_espacial.csv"
)

base.to_csv(
    ARQ,
    index=False
)

print("\nArquivo salvo:")
print(ARQ)

# =====================================================
# FIM
# =====================================================

print("\nTempo total:")

print(
    round(
        time.time() - t0,
        2
    ),
    "s"
)