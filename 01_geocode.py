import pandas as pd
import geopandas as gpd
import time
import os
from geopy.geocoders import Nominatim
from geopy.extra.rate_limiter import RateLimiter

# =====================================================
# CONFIGURAÇÕES
# =====================================================

N_LINHAS = 5000

ARQ_ENTRADA = "2022.06.29. relatorio 75 1.xlsx"
ARQ_SHAPE = "joinville_setores_mapa.shp"

ARQ_SAIDA = "resultados/base_geocodificada.csv"
ARQ_PARCIAL = "resultados/geocode_parcial.csv"

# =====================================================
# PASTA RESULTADOS
# =====================================================

os.makedirs(
    "resultados",
    exist_ok=True
)

# =====================================================
# 1. LEITURA CADASTRO
# =====================================================

t0_global = time.time()

print("\nLendo cadastro...")

cadastro = pd.read_excel(
    ARQ_ENTRADA,
    header=None
)

# colunas:
# 0 = matrícula
# 17 = endereço
# 18 = bairro

cadastro = cadastro[[0, 17, 18]]

cadastro.columns = [
    "matricula",
    "endereco",
    "bairro"
]

# remover linhas vazias
cadastro = cadastro.dropna()

# remover cabeçalhos internos
cadastro = cadastro.iloc[2:]

# limitar quantidade
cadastro = cadastro.head(N_LINHAS)

print("\nShape cadastro:")
print(cadastro.shape)

# =====================================================
# 2. ENDEREÇO COMPLETO
# =====================================================

cadastro["endereco_completo"] = (
    cadastro["endereco"].astype(str)
    + ", "
    + cadastro["bairro"].astype(str)
    + ", Joinville, SC, Brasil"
)

print("\nPreview endereços:")

print(
    cadastro["endereco_completo"].head()
)

# =====================================================
# 3. GEOCODIFICADOR
# =====================================================

print("\nInicializando geocoder...")

geolocator = Nominatim(
    user_agent="joinville_agua"
)

geocode = RateLimiter(
    geolocator.geocode,
    min_delay_seconds=1
)

# =====================================================
# 4. GEOCODIFICAÇÃO
# =====================================================

latitudes = []
longitudes = []

t0 = time.time()

print("\nIniciando geocodificação...")

for i, endereco in enumerate(cadastro["endereco_completo"]):

    try:

        location = geocode(endereco)

        if location:

            latitudes.append(location.latitude)
            longitudes.append(location.longitude)

        else:

            latitudes.append(None)
            longitudes.append(None)

    except:

        latitudes.append(None)
        longitudes.append(None)

    # progresso
    if i % 50 == 0:

        tempo = time.time() - t0

        print(
            f"{i} endereços processados | "
            f"tempo: {tempo:.2f}s"
        )

        # salvar parcial
        parcial = cadastro.iloc[:i+1].copy()

        parcial["latitude"] = latitudes
        parcial["longitude"] = longitudes

        parcial.to_csv(
            ARQ_PARCIAL,
            index=False
        )

# =====================================================
# 5. COORDENADAS
# =====================================================

cadastro["latitude"] = latitudes
cadastro["longitude"] = longitudes

print("\nGeocodificação concluída")

# =====================================================
# 6. GEODATAFRAME
# =====================================================

cadastro_geo = gpd.GeoDataFrame(
    cadastro,
    geometry=gpd.points_from_xy(
        cadastro["longitude"],
        cadastro["latitude"]
    ),
    crs="EPSG:4326"
)

# =====================================================
# 7. SHAPEFILE
# =====================================================

print("\nLendo shapefile...")

setores = gpd.read_file(
    ARQ_SHAPE
)

# garantir CRS compatível
setores = setores.to_crs(
    "EPSG:4326"
)

print("\nShape shapefile:")
print(setores.shape)

# =====================================================
# 8. SPATIAL JOIN
# =====================================================

print("\nExecutando spatial join...")

join = gpd.sjoin(
    cadastro_geo,
    setores,
    how="left",
    predicate="within"
)

# =====================================================
# 9. RESULTADO
# =====================================================

print("\nPreview resultado:")

print(
    join[[
        "matricula",
        "endereco",
        "bairro",
        "CD_SETOR"
    ]].head()
)

# =====================================================
# 10. EXPORTAÇÃO
# =====================================================

join.to_csv(
    ARQ_SAIDA,
    index=False
)

print("\nArquivo salvo:")
print(ARQ_SAIDA)

print("\nTempo total:")
print(time.time() - t0_global)