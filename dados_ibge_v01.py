import geopandas as gpd
import pandas as pd

# 1. Carregar shapefile dos setores censitários de Joinville
shapefile_path = "C://Users//Usuario//OneDrive//Documentos//doutorado//pesquisa_censitario_agua//codigos_python//SC_setores_CD2022//SC_setores_CD2022.shp"
setores = gpd.read_file(shapefile_path)
print(setores.head())

# 2. Carregar dados do Censo 2022 por setor (CSV)
dados = pd.read_csv("joinville_censo2022_setores.csv")

# 3. Merge pelo código do setor
setores = setores.merge(dados, left_on="CD_SETOR", right_on="CD_SETOR")

# Agora 'setores' é uma tabela com várias linhas (cada setor) e colunas de atributos
print(setores.head())

# 4. Salvar em CSV para análise
setores.drop(columns="geometry").to_csv("joinville_setores_dados.csv", index=False)
