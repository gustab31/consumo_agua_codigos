import pandas as pd
import numpy as np
import time

inicio = time.time()

print('\nLendo base espacial...')

# =========================
# LEITURA
# =========================

df = pd.read_csv(
    'resultados/base_final_espacial.csv',
    dtype={'CD_SETOR': str}
)

print('\nShape original:')
print(df.shape)

# =========================
# PADRONIZA CD_SETOR
# =========================

df['CD_SETOR'] = (
    df['CD_SETOR']
    .astype(str)
    .str.strip()
)

# Remove valores inválidos
df = df[
    (df['CD_SETOR'].notna()) &
    (df['CD_SETOR'] != 'nan') &
    (df['CD_SETOR'] != '')
]

# =========================
# REMOVE CONSUMOS NEGATIVOS
# =========================

df = df[df['consumo_l_hab_dia'] >= 0]

# =========================
# CALCULA P99
# =========================

p99 = df['consumo_l_hab_dia'].quantile(0.99)

print('\nP99:')
print(round(p99,2))

# =========================
# APLICA CLIP (NÃO REMOVE)
# =========================

df['consumo_l_hab_dia'] = df['consumo_l_hab_dia'].clip(
    upper=p99
)

# =========================
# AGREGA POR SETOR
# =========================

print('\nAgrupando por setor censitário...')

setores = (
    df.groupby('CD_SETOR')
    .agg({
        'consumo_l_hab_dia':'mean',
        'consumo_medio_m3':'mean',
        'moradores_por_domicilio':'mean',
        'V0001':'first',
        'AREA_KM2':'first'
    })
    .reset_index()
)

# =========================
# RENOMEIA
# =========================

setores = setores.rename(columns={
    'V0001':'populacao'
})

# =========================
# DENSIDADE POPULACIONAL
# =========================

setores['densidade_pop'] = (
    setores['populacao'] /
    setores['AREA_KM2']
)

# =========================
# PADRONIZA STRING FINAL
# =========================

setores['CD_SETOR'] = (
    setores['CD_SETOR']
    .astype(str)
    .str.strip()
)

# =========================
# CHECAGEM
# =========================

print('\nShape final:')
print(setores.shape)

print('\nSetores únicos:')
print(setores['CD_SETOR'].nunique())

print('\nValores nulos:')
print(setores.isnull().sum())

print('\nResumo consumo:')
print(
    setores['consumo_l_hab_dia']
    .describe()
)

# =========================
# TOP CONSUMOS
# =========================

print('\nTOP 20 CONSUMOS')
print('='*40)

print(
    setores.sort_values(
        'consumo_l_hab_dia',
        ascending=False
    )[
        ['CD_SETOR',
         'consumo_l_hab_dia',
         'densidade_pop']
    ].head(20)
)

# =========================
# EXPORTA
# =========================

setores.to_csv(
    'resultados/mapa_setores_p99_clip.csv',
    index=False,
    encoding='utf-8-sig'
)

print('\nArquivo salvo:')
print('resultados/mapa_setores_p99_clip.csv')

# =========================
# FINAL
# =========================

fim = time.time()

print('\nTempo total:')
print(round(fim - inicio,2), 's')

print('\nProcessamento concluído.')