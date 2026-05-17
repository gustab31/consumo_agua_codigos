import geopandas as gpd
import pandas as pd
import matplotlib.pyplot as plt

print("INICIANDO PROCESSAMENTO")


# -------------------------------------------------
# 1. SHAPEFILE
# -------------------------------------------------
setores = gpd.read_file("joinville_setores_mapa.shp")

setores["CD_SETOR"] = setores["CD_SETOR"].astype(str)

print("Total setores original:", len(setores))

print("\nValores únicos de SITUACAO:")
print(setores["SITUACAO"].unique())


# -------------------------------------------------
# 2. FILTRO URBANO (ROBUSTO)
# -------------------------------------------------
# transforma tudo em texto minúsculo
setores["SITUACAO"] = setores["SITUACAO"].astype(str).str.lower()

# pega qualquer coisa que contenha "urb"
setores = setores[setores["SITUACAO"].str.contains("urb")]

print("Setores urbanos:", len(setores))


# -------------------------------------------------
# 3. EXCEL
# -------------------------------------------------
dados = pd.read_excel(
    "Agregados_por_setores_renda_responsavel_BR.xlsx",
    dtype={"CD_SETOR": str}
)

dados["CD_SETOR"] = dados["CD_SETOR"].str.replace("P", "", regex=False)
dados["CD_SETOR"] = dados["CD_SETOR"].str.zfill(15)

dados["CD_MUN"] = dados["CD_SETOR"].str[:7]
dados = dados[dados["CD_MUN"] == "4209102"]


# -------------------------------------------------
# 4. RENDA
# -------------------------------------------------
dados["V06004"] = dados["V06004"].replace("X", None)
dados["V06004"] = dados["V06004"].astype(str)
dados["V06004"] = dados["V06004"].str.replace(",", ".")
dados["V06004"] = pd.to_numeric(dados["V06004"], errors="coerce")


# -------------------------------------------------
# 5. JOIN
# -------------------------------------------------
setores = setores.merge(
    dados[["CD_SETOR", "V06004"]],
    on="CD_SETOR",
    how="left"
)


# -------------------------------------------------
# 6. MAPA
# -------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 10))

setores.plot(
    column="V06004",
    cmap="viridis",
    legend=True,
    edgecolor="none",
    ax=ax,
    missing_kwds={"color": "lightgrey"}
)

ax.set_title("Renda - área urbana de Joinville")
ax.set_axis_off()

plt.show()