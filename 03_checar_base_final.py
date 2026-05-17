import pandas as pd
import time

# =====================================================
# INÍCIO
# =====================================================

t0 = time.time()

ARQ = "resultados/base_final.csv"

print("\nLendo base final...")

df = pd.read_csv(
    ARQ,
    low_memory=False
)

# =====================================================
# SHAPE
# =====================================================

print("\nShape:")
print(df.shape)

# =====================================================
# COLUNAS
# =====================================================

print("\nColunas:")
print(df.columns.tolist())

# =====================================================
# PRIMEIRAS LINHAS
# =====================================================

print("\nPreview:")
print(df.head())

# =====================================================
# VERIFICAR CD_SETOR
# =====================================================

print("\nVerificando CD_SETOR...")

if "CD_SETOR" in df.columns:

    print("\nCD_SETOR encontrado")

    print("\nExemplos:")
    print(
        df["CD_SETOR"].head()
    )

    taxa_setor = (
        df["CD_SETOR"]
        .notna()
        .mean()
    )

    print("\nTaxa CD_SETOR válido:")
    print(
        round(taxa_setor * 100, 2),
        "%"
    )

else:

    print("\nCD_SETOR NÃO encontrado")

# =====================================================
# VERIFICAR SETOR ANTIGO
# =====================================================

if "setor" in df.columns:

    print("\nColuna setor encontrada")

    print("\nExemplos:")
    print(
        df["setor"].head()
    )

# =====================================================
# NULOS
# =====================================================

print("\nPercentual de nulos:")

nulos = (
    df.isna()
    .mean()
    .sort_values(ascending=False)
    * 100
)

print(
    nulos.head(30)
)

# =====================================================
# COLUNAS IMPORTANTES
# =====================================================

colunas_importantes = [
    "CD_SETOR",
    "consumo_medio",
    "V0001",
    "V0002",
    "V06001",
    "V06002",
    "consumo_l_hab_dia"
]

print("\nChecando colunas importantes...")

for col in colunas_importantes:

    if col in df.columns:

        print(f"\n{col} OK")

        print(
            df[col]
            .describe()
        )

    else:

        print(f"\n{col} NÃO encontrada")

# =====================================================
# CHECAR INDICADOR FINAL
# =====================================================

if "consumo_l_hab_dia" in df.columns:

    print("\nResumo indicador final:")

    print(
        df["consumo_l_hab_dia"]
        .describe()
    )

    validos = (
        df["consumo_l_hab_dia"]
        .notna()
        .mean()
    )

    print("\nTaxa valores válidos:")

    print(
        round(validos * 100, 2),
        "%"
    )

# =====================================================
# CHECAR DUPLICIDADE SETORES
# =====================================================

if "CD_SETOR" in df.columns:

    print("\nQuantidade setores únicos:")

    print(
        df["CD_SETOR"]
        .nunique()
    )

# =====================================================
# FIM
# =====================================================

print("\nTempo total:")
print(
    round(time.time() - t0, 2),
    "s"
)