import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

data = [

['1_Wentz 2007','fisico','area_construida','positivo'],
['1_Wentz 2007','fisico','piscina','positivo'],
['1_Wentz 2007','fisico','jardim','positivo'],
['1_Wentz 2007','urbano','densidade','negativo'],

['2_Chang 2010','fisico','area_construida','positivo'],
['2_Chang 2010','fisico','tipo_habitacao','positivo'],
['2_Chang 2010','urbano','densidade','negativo'],
['2_Chang 2010','urbano','uso_solo','positivo'],
['2_Chang 2010','climatico','temperatura','positivo'],

['3_Ouyang 2014','fisico','area_construida','positivo'],
['3_Ouyang 2014','fisico','piscina','positivo'],
['3_Ouyang 2014','fisico','jardim','positivo'],
['3_Ouyang 2014','urbano','densidade','negativo'],

['4_Kontokosta 2015','fisico','area_construida','positivo'],
['4_Kontokosta 2015','socioeconomico','renda','positivo'],
['4_Kontokosta 2015','urbano','densidade','negativo'],
['4_Kontokosta 2015','urbano','localizacao','misto'],

['5_Loureiro 2007','fisico','area_construida','positivo'],
['5_Loureiro 2007','fisico','jardim','positivo'],
['5_Loureiro 2007','climatico','temperatura','positivo'],
['5_Loureiro 2007','climatico','precipitacao','negativo'],

['6_Gage 2015','climatico','temperatura','positivo'],
['6_Gage 2015','climatico','precipitacao','negativo'],
['6_Gage 2015','climatico','evapotranspiracao','positivo'],
['6_Gage 2015','fisico','jardim','positivo'],
['6_Gage 2015','urbano','densidade','negativo'],

['7_Fan 2016','climatico','temperatura','positivo'],
['7_Fan 2016','climatico','precipitacao','negativo'],
['7_Fan 2016','urbano','uso_solo','positivo'],

['8_Ghavidelfar 2016','fisico','area_construida','positivo'],
['8_Ghavidelfar 2016','fisico','tipo_habitacao','positivo'],
['8_Ghavidelfar 2016','urbano','densidade','negativo'],
['8_Ghavidelfar 2016','socioeconomico','renda','positivo'],

['9_Ghavidelfar 2018a','climatico','temperatura','positivo'],
['9_Ghavidelfar 2018a','climatico','precipitacao','negativo'],
['9_Ghavidelfar 2018a','urbano','densidade','negativo'],

['10_Ghavidelfar 2018b','fisico','area_construida','positivo'],
['10_Ghavidelfar 2018b','socioeconomico','moradores','positivo'],
['10_Ghavidelfar 2018b','climatico','sazonalidade','misto'],
['10_Ghavidelfar 2018b','urbano','densidade','negativo'],

['11_Barnett 2020','socioeconomico','renda','positivo'],
['11_Barnett 2020','socioeconomico','ocupacao','positivo'],
['11_Barnett 2020','socioeconomico','estrutura_familiar','positivo'],

['12_Cole 2018','socioeconomico','renda','misto'],
['12_Cole 2018','urbano','localizacao','misto'],
['12_Cole 2018','urbano','acesso_agua','misto'],

['13_Maldonado 2021','socioeconomico','moradores','positivo'],
['13_Maldonado 2021','socioeconomico','preco_agua','negativo'],
['13_Maldonado 2021','socioeconomico','renda','positivo'],

['14_Heyman 2022','socioeconomico','preco_agua','negativo'],
['14_Heyman 2022','urbano','acesso_agua','positivo'],

['15_Gross 2023','climatico','temperatura','positivo'],
['15_Gross 2023','climatico','precipitacao','negativo'],
['15_Gross 2023','socioeconomico','renda','misto'],

['16_Ribas 2024','socioeconomico','renda','negativo'],
['16_Ribas 2024','socioeconomico','estrutura_familiar','positivo'],
['16_Ribas 2024','urbano','localizacao','misto'],

['17_Liu 2024','urbano','urbanizacao','positivo'],
['17_Liu 2024','urbano','densidade','misto'],
['17_Liu 2024','socioeconomico','renda','positivo'],

['18_Sunarwibowo 2025','climatico','precipitacao','negativo'],
['18_Sunarwibowo 2025','urbano','acesso_agua','misto'],

['19_Wright 2018','socioeconomico','estrutura_familiar','misto'],

['20_Wang 2017','socioeconomico','renda','positivo'],
['20_Wang 2017','urbano','densidade','negativo'],

['21_Griffioen 2014','fisico','area_construida','positivo'],
['21_Griffioen 2014','urbano','densidade','negativo'],
['21_Griffioen 2014','urbano','localizacao','positivo'],

['22_Viñoles 2015','socioeconomico','renda','positivo'],
['22_Viñoles 2015','fisico','area_construida','positivo'],

['23_Loureiro 2015','fisico','jardim','positivo'],
['23_Loureiro 2015','climatico','temperatura','positivo'],

['24_House-Peters 2010','urbano','densidade','negativo'],
['24_House-Peters 2010','urbano','uso_solo','positivo'],
['24_House-Peters 2010','climatico','temperatura','positivo'],
['24_House-Peters 2010','socioeconomico','renda','positivo'],

['25_Chang 2017','urbano','uso_solo','positivo'],
['25_Chang 2017','urbano','densidade','negativo'],
['25_Chang 2017','socioeconomico','renda','positivo']

]

df = pd.DataFrame(
    data,
    columns=['autor','categoria','variavel','efeito']
)

print("\nTOTAL DE ARTIGOS:")
print(df['autor'].nunique())

print("\nLISTA DOS ARTIGOS:")
for artigo in sorted(df['autor'].unique()):
    print(artigo)

variaveis_por_categoria = {

    'socioeconomico': [
        'renda',
        'ocupacao',
        'estrutura_familiar',
        'preco_agua',
        'moradores'
    ],

    'fisico': [
        'tipo_habitacao',
        'area_construida',
        'piscina',
        'jardim'
    ],

    'climatico': [
        'temperatura',
        'precipitacao',
        'evapotranspiracao',
        'sazonalidade'
    ],

    'urbano': [
        'densidade',
        'uso_solo',
        'urbanizacao',
        'localizacao',
        'acesso_agua'
    ]
}

marker_map = {
    'positivo':'^',
    'negativo':'v',
    'misto':'s'
}

for categoria in variaveis_por_categoria:

    subset = df[df['categoria'] == categoria]

    if subset.empty:
        continue

    autores = sorted(subset['autor'].unique())
    variaveis = variaveis_por_categoria[categoria]

    x_map = {
        autor:i for i,autor in enumerate(autores)
    }

    y_map = {
        var:i for i,var in enumerate(variaveis)
    }

    cmap = plt.get_cmap('tab20')

    colors = [
        cmap(i % 20) for i in range(len(autores))
    ]

    color_map = dict(zip(autores, colors))

    fig, ax = plt.subplots(figsize=(18,8))

    for autor in autores:

        for var in variaveis:

            linha = subset[
                (subset['autor']==autor) &
                (subset['variavel']==var)
            ]

            if not linha.empty:

                row = linha.iloc[0]

                ax.scatter(
                    x_map[autor],
                    y_map[var],
                    marker=marker_map[row['efeito']],
                    s=140,
                    color=color_map[autor],
                    edgecolors='black'
                )

    ax.set_xlabel('Autores', fontsize=12)
    ax.set_ylabel('Variáveis', fontsize=12)

    ax.set_xticks(range(len(autores)))

    ax.set_xticklabels(
        [f"{a} et al." for a in autores],
        rotation=45,
        ha='right'
    )

    ax.set_yticks(range(len(variaveis)))
    ax.set_yticklabels(variaveis)

    ax.grid(
        True,
        linestyle='--',
        alpha=0.3
    )

    legend = [

        Line2D(
            [0],[0],
            marker='^',
            color='black',
            linestyle='',
            label='Positivo'
        ),

        Line2D(
            [0],[0],
            marker='v',
            color='black',
            linestyle='',
            label='Negativo'
        ),

        Line2D(
            [0],[0],
            marker='s',
            color='black',
            linestyle='',
            label='Misto'
        ),
    ]

    ax.legend(
        handles=legend,
        loc='center left',
        bbox_to_anchor=(1.02,0.5)
    )

    plt.subplots_adjust(
        left=0.2,
        right=0.75,
        bottom=0.3
    )

    plt.savefig(
        f'harvest_{categoria}.png',
        dpi=300,
        bbox_inches='tight'
    )

    plt.show()