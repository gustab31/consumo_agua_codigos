import pandas as pd
import geopandas as gpd
import time
import os

from geopy.geocoders import Nominatim
from geopy.extra.rate_limiter import RateLimiter

# =====================================================
# CONFIGURAÇÕES
# =====================================================

ARQ_PARCIAL = "resultados/geocode_parcial.csv"

ARQ_SHAPE = "joinville_setores_mapa.shp"

ARQ_SAIDA = "resultados/base_geocodificada.csv"

SALVAR_CADA = 50

# =====================================================
# 1. LEITURA
# =====================================================

t0_global = time.time()

print("\nLendo parcial...")

cadastro = pd.read_csv(
    ARQ_PARCIAL
)

print("\nShape parcial:")
print(cadastro.shape)

# =====================================================
# 2. FALTANTES
# =====================================================

faltantes = cadastro["latitude"].isna()

indices = cadastro[faltantes].index

print("\nFaltantes:")
print(len(indices))

# =====================================================
# 3. GEOCODER
# =====================================================

print("\nInicializando geocoder...")

geolocator = Nominatim(
    user_agent="joinville_agua",
    timeout=10
)

geocode = RateLimiter(
    geolocator.geocode,
    min_delay_seconds=1,
    max_retries=3,
    error_wait_seconds=5,
    swallow_exceptions=True
)

# =====================================================
# 4. LOOP
# =====================================================

t0 = time.time()

for i, idx in enumerate(indices):

    endereco = cadastro.loc[
        idx,
        "endereco_completo"
    ]

    try:

        location = geocode(endereco)

        if location is not None:

            cadastro.loc[idx, "latitude"] = (
                location.latitude
            )

            cadastro.loc[idx, "longitude"] = (
                location.longitude
            )

    except Exception as e:

        print(
            f"\nErro no índice {idx}:"
        )

        print(e)

    # progresso
    if i % 10 == 0:

        tempo = time.time() - t0

        print(
            f"{i} faltantes processados | "
            f"tempo: {tempo:.2f}s"
        )

    # salvar parcial
    if i % SALVAR_CADA == 0:

        cadastro.to_csv(
            ARQ_PARCIAL,
            index=False
        )

# =====================================================
# 5. SALVAR FINAL
# =====================================================

cadastro.to_csv(
    ARQ_PARCIAL,
    index=False
)

print("\nGeocodificação concluída")

# =====================================================
# 6. GEO DATAFRAME
# =====================================================

print("\nCriando GeoDataFrame...")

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
# 9. TAXA SUCESSO
# =====================================================

taxa = join["CD_SETOR"].notna().mean()

print("\nTaxa geocodificada:")
print(round(taxa * 100, 2), "%")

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