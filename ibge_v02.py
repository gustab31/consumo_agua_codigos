import geopandas as gpd
import pandas as pd
import matplotlib.pyplot as plt

print("INICIANDO PROCESSAMENTO")

# -----------------------------
# 1 carregar shapefile
# -----------------------------
setores = gpd.read_file("setores_joinville.shp")

setores["CD_GEOCODI"] = setores["CD_GEOCODI"].astype(str).str.strip()

print("Total setores shapefile:", len(setores))


# -----------------------------
# 2 carregar base IBGE
# -----------------------------
dados = pd.read_excel(
    "Agregados_por_setores_renda_responsavel_BR.xlsx",
    dtype={"CD_SETOR": str}
)

# remover P
dados["CD_SETOR"] = dados["CD_SETOR"].str.replace("P", "", regex=False)

# garantir 15 dígitos
dados["CD_SETOR"] = dados["CD_SETOR"].str[:15]

# renomear
dados = dados.rename(columns={"CD_SETOR": "CD_GEOCODI"})


# -----------------------------
# 3 filtrar Joinville
# -----------------------------
dados_joinville = dados[
    dados["CD_GEOCODI"].str.startswith("4209102")
]

print("Setores na base IBGE (Joinville):", len(dados_joinville))


# -----------------------------
# 4 limpar renda
# -----------------------------
dados_joinville = dados_joinville[
    dados_joinville["V06004"] != "X"
]

dados_joinville["V06004"] = dados_joinville["V06004"].astype(str)
dados_joinville["V06004"] = dados_joinville["V06004"].str.replace(",", ".")
dados_joinville["V06004"] = dados_joinville["V06004"].astype(float)


# -----------------------------
# 5 verificar códigos
# -----------------------------
setores_cod = set(setores["CD_GEOCODI"])
renda_cod = set(dados_joinville["CD_GEOCODI"])

inter = setores_cod.intersection(renda_cod)

print("Setores shapefile:", len(setores_cod))
print("Setores renda Joinville:", len(renda_cod))
print("Códigos que batem:", len(inter))


# -----------------------------
# 6 join
# -----------------------------
mapa = setores.merge(
    dados_joinville,
    on="CD_GEOCODI",
    how="left"
)

faltantes = mapa["V06004"].isna().sum()

print("Setores sem renda:", faltantes)


# -----------------------------
# 7 salvar
# -----------------------------
mapa.to_file("mapa_renda_joinville.geojson", driver="GeoJSON")

print("Arquivo criado")


# -----------------------------
# 8 mapa
# -----------------------------
fig, ax = plt.subplots(figsize=(10,10))

mapa.plot(
    column="V06004",
    cmap="RdYlGn_r",
    legend=True,
    ax=ax,
    edgecolor="black",
    linewidth=0.1
)

ax.set_title("Renda média por setor censitário - Joinville")
ax.axis("off")

plt.show()