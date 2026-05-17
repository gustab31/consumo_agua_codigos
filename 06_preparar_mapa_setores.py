import pandas as pd
import numpy as np

# =====================================================
# LEITURA DA BASE FINAL ESPACIAL
# =====================================================

print("\nLendo base espacial...")

df = pd.read_csv(
    "resultados/base_final_espacial.csv",
    low_memory=False
)

print("\nShape original:")
print(df.shape)

# =====================================================
# VERIFICAR COLUNAS
# =====================================================

print("\nColunas disponíveis:")
print(df.columns.tolist())

# =====================================================
# PADRONIZAR CD_SETOR
# =====================================================
#
# IMPORTANTE:
# garante compatibilidade com shapefile IBGE
# no QGIS
#
# =====================================================

df["CD_SETOR"] = (
    df["CD_SETOR"]
    .astype(str)
    .str.replace(".0", "", regex=False)
    .str.strip()
)

# =====================================================
# REMOVER REGISTROS SEM SETOR
# =====================================================

df = df[
    df["CD_SETOR"].notna()
]

# =====================================================
# REMOVER REGISTROS SEM CONSUMO
# =====================================================

df = df[
    df["consumo_l_hab_dia"].notna()
]

# =====================================================
# AGRUPAMENTO POR SETOR CENSITÁRIO
# =====================================================
#
# A base original está por matrícula.
# Aqui geramos UMA linha por setor censitário.
#
# =====================================================

print("\nAgrupando por setor censitário...")

mapa = (
    df.groupby("CD_SETOR")
    .agg({

        # variável principal
        "consumo_l_hab_dia":"mean",

        # auxiliares
        "consumo_medio_m3":"mean",
        "moradores_por_domicilio":"mean",

        # variáveis IBGE
        "V0001":"mean",
        "V0002":"mean",
        "V0005":"mean",

        # área
        "AREA_KM2":"mean"

    })
    .reset_index()
)

# =====================================================
# PADRONIZAR CD_SETOR NOVAMENTE
# =====================================================

mapa["CD_SETOR"] = (
    mapa["CD_SETOR"]
    .astype(str)
    .str.replace(".0", "", regex=False)
    .str.strip()
)

# =====================================================
# RENOMEAR COLUNAS
# =====================================================

mapa = mapa.rename(
    columns={
        "V0001":"populacao",
        "V0002":"domicilios",
        "V0005":"media_moradores_dom"
    }
)

# =====================================================
# DENSIDADE POPULACIONAL
# =====================================================

mapa["densidade_pop"] = (
    mapa["populacao"] /
    mapa["AREA_KM2"]
)

# =====================================================
# TRATAMENTO VALORES INVÁLIDOS
# =====================================================

mapa.loc[
    (
        mapa["densidade_pop"] <= 0
    ),
    "densidade_pop"
] = np.nan

# =====================================================
# CHECAGEM
# =====================================================

print("\nShape final:")
print(mapa.shape)

print("\nSetores únicos:")
print(
    mapa["CD_SETOR"]
    .nunique()
)

print("\nResumo consumo:")

print(
    mapa["consumo_l_hab_dia"]
    .describe()
)

# =====================================================
# P99
# =====================================================

p99 = mapa[
    "consumo_l_hab_dia"
].quantile(0.99)

print("\nP99:")
print(round(p99,2))

# =====================================================
# BASE COMPLETA
# =====================================================

mapa.to_csv(
    "resultados/mapa_setores.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nArquivo salvo:")
print("resultados/mapa_setores.csv")

# =====================================================
# BASE P99
# =====================================================

mapa_p99 = mapa[
    mapa["consumo_l_hab_dia"] <= p99
]

mapa_p99.to_csv(
    "resultados/mapa_setores_p99.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nArquivo salvo:")
print("resultados/mapa_setores_p99.csv")

# =====================================================
# TOP 20 CONSUMOS
# =====================================================

print("\n===================================")
print("TOP 20 CONSUMOS")
print("===================================\n")

print(
    mapa[
        [
            "CD_SETOR",
            "consumo_l_hab_dia",
            "densidade_pop"
        ]
    ]
    .sort_values(
        "consumo_l_hab_dia",
        ascending=False
    )
    .head(20)
)

# =====================================================
# CHECAR DUPLICIDADE DE SETOR
# =====================================================

duplicados = mapa[
    mapa["CD_SETOR"].duplicated()
]

print("\nSetores duplicados:")
print(len(duplicados))

# =====================================================
# FIM
# =====================================================

print("\nProcessamento concluído.")