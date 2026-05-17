import geopandas as gpd
import pandas as pd
import matplotlib.pyplot as plt

print("INICIANDO PROCESSAMENTO")


# -------------------------------------------------
# 1. CARREGAR SHAPEFILE
# -------------------------------------------------
setores = gpd.read_file("joinville_setores_mapa.shp")

print("\nColunas do shapefile:")
print(setores.columns)

# usar CD_SETOR (CORRETO)
setores["CD_SETOR"] = setores["CD_SETOR"].astype(str)

print("\nTotal de setores no shapefile:", len(setores))


# -------------------------------------------------
# 2. CARREGAR EXCEL
# -------------------------------------------------
dados = pd.read_excel(
    "Agregados_por_setores_renda_responsavel_BR.xlsx",
    dtype={"CD_SETOR": str}
)

print("\nTotal linhas no Excel (Brasil):", len(dados))


# -------------------------------------------------
# 3. LIMPAR CÓDIGO DO SETOR
# -------------------------------------------------
dados["CD_SETOR"] = dados["CD_SETOR"].str.replace("P", "", regex=False)
dados["CD_SETOR"] = dados["CD_SETOR"].str.zfill(15)


# -------------------------------------------------
# 4. FILTRAR JOINVILLE NO EXCEL
# -------------------------------------------------
dados["CD_MUN"] = dados["CD_SETOR"].str[:7]
dados = dados[dados["CD_MUN"] == "4209102"]

print("Linhas de Joinville no Excel:", len(dados))


# -------------------------------------------------
# 5. TRATAR RENDA
# -------------------------------------------------
dados["V06004"] = dados["V06004"].replace("X", None)

dados["V06004"] = dados["V06004"].astype(str)
dados["V06004"] = dados["V06004"].str.replace(",", ".")
dados["V06004"] = pd.to_numeric(dados["V06004"], errors="coerce")


# -------------------------------------------------
# 6. DIAGNÓSTICO
# -------------------------------------------------
set_shp = set(setores["CD_SETOR"])
set_xls = set(dados["CD_SETOR"])

print("\n--- DIAGNÓSTICO ---")
print("Setores shapefile:", len(set_shp))
print("Setores Excel:", len(set_xls))
print("Interseção (match):", len(set_shp & set_xls))
print("Não encontrados no Excel:", len(set_shp - set_xls))


# -------------------------------------------------
# 7. JOIN
# -------------------------------------------------
setores = setores.merge(
    dados[["CD_SETOR", "V06004"]],
    on="CD_SETOR",
    how="left"
)

print("\n--- RESULTADO DO JOIN ---")
print("Setores com renda:", setores["V06004"].notna().sum())
print("Setores sem renda:", setores["V06004"].isna().sum())


# -------------------------------------------------
# 8. SALVAR SHAPEFILE
# -------------------------------------------------
setores.to_file("setores_renda_joinville_final.shp")

print("\nShapefile salvo: setores_renda_joinville_final.shp")


# -------------------------------------------------
# 9. MAPA
# -------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 10))

setores.plot(
    column="V06004",
    cmap="viridis",
    legend=True,
    edgecolor="none",
    ax=ax,
    missing_kwds={
        "color": "lightgrey",
        "label": "Sem dados"
    }
)

ax.set_title("Renda por setor censitário - Joinville (Censo 2022)")
ax.set_axis_off()

plt.savefig(
    "mapa_renda_joinville_final.png",
    dpi=300,
    bbox_inches="tight"
)

print("Mapa salvo: mapa_renda_joinville_final.png")

plt.show()