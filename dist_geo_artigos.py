import matplotlib.pyplot as plt
import matplotlib as mpl
import cartopy.crs as ccrs
import numpy as np
from cartopy.io import shapereader

# ==========================================================
# DADOS (23 ARTIGOS)
# ==========================================================

dados = {

    "United States of America": 56.52,
    "New Zealand": 13.04,
    "China": 4.35,
    "Spain": 8.70,
    "South Africa": 8.70,
    "Indonesia": 4.35,
    "Portugal": 4.35

}

# ==========================================================
# SHAPEFILE NATURAL EARTH
# ==========================================================

shpfilename = shapereader.natural_earth(

    resolution="50m",

    category="cultural",

    name="admin_0_countries"

)

reader = shapereader.Reader(shpfilename)

# ==========================================================
# FIGURA
# ==========================================================

fig = plt.figure(figsize=(15,7))

ax = plt.axes(projection=ccrs.Robinson())

ax.set_global()

# ==========================================================
# NOVA PALETA DE CORES
# ==========================================================

cmap = plt.cm.turbo

norm = mpl.colors.Normalize(

    vmin=4,

    vmax=57

)

# ==========================================================
# DESENHAR PAÍSES
# ==========================================================

for country in reader.records():

    nome = country.attributes["NAME"]

    if nome == "Antarctica":
        continue

    valor = dados.get(nome)

    if valor is None:

        cor = "#f4f4f4"

    else:

        cor = cmap(norm(valor))

    ax.add_geometries(

        [country.geometry],

        ccrs.PlateCarree(),

        facecolor=cor,

        edgecolor="#707070",

        linewidth=0.22

    )

# ==========================================================
# PARALELOS E MERIDIANOS
# ==========================================================

gl = ax.gridlines(

    crs=ccrs.PlateCarree(),

    draw_labels=False,

    linewidth=0.35,

    linestyle="--",

    color="#bdbdbd",

    alpha=0.55

)

gl.xlocator = mpl.ticker.FixedLocator(

    np.arange(-180,181,60)

)

gl.ylocator = mpl.ticker.FixedLocator(

    np.arange(-60,91,30)

)

# ==========================================================
# BARRA DE CORES
# ==========================================================

sm = mpl.cm.ScalarMappable(

    cmap=cmap,

    norm=norm

)

sm.set_array([])

cbar = plt.colorbar(

    sm,

    ax=ax,

    orientation="horizontal",

    pad=0.03,

    shrink=0.65,

    aspect=28

)

cbar.set_ticks([4,10,20,30,40,50,57])

cbar.set_label(

    "Porcentagem de publicações (%)",

    fontsize=13

)

cbar.ax.tick_params(

    labelsize=11

)

# ==========================================================
# REMOVER BORDA DO MAPA
# ==========================================================

try:

    ax.spines["geo"].set_visible(False)

except:

    pass

# ==========================================================
# LAYOUT
# ==========================================================

plt.tight_layout()

# ==========================================================
# SALVAR
# ==========================================================

plt.savefig(

    "mapa_publicacoes_cartopy.png",

    dpi=600,

    bbox_inches="tight"

)

plt.show()