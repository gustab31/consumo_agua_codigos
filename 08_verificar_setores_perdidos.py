import pandas as pd

df = pd.read_csv(
    'resultados/base_final_espacial.csv',
    dtype={'CD_SETOR': str}
)

print('\nShape:')
print(df.shape)

print('\nValores nulos em CD_SETOR:')
print(df['CD_SETOR'].isnull().sum())

print('\nPercentual sem setor:')
print(
    round(
        df['CD_SETOR'].isnull().mean()*100,
        2
    ),
    '%'
)

print('\nExemplos sem setor:')
print(
    df[df['CD_SETOR'].isnull()][
        ['latitude','longitude','bairro']
    ].head(20)
)