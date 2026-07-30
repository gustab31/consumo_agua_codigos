import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D


# =====================================================
# DADOS
# =====================================================

data = [

['1_Wentz 2007','fisico','area_construida','positivo'],
['1_Wentz 2007','fisico','piscina','positivo'],
['1_Wentz 2007','fisico','jardim','positivo'],
['1_Wentz 2007','urbano','densidade','negativo'],

['2_Chang 2010','fisico','area_construida','positivo'],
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
['8_Ghavidelfar 2016','urbano','densidade','negativo'],
['8_Ghavidelfar 2016','socioeconomico','renda','positivo'],

['9_Ghavidelfar 2018a','climatico','temperatura','positivo'],
['9_Ghavidelfar 2018a','climatico','precipitacao','negativo'],
['9_Ghavidelfar 2018a','urbano','densidade','negativo'],

['10_Ghavidelfar 2018b','fisico','area_construida','positivo'],
['10_Ghavidelfar 2018b','socioeconomico','moradores','positivo'],
['10_Ghavidelfar 2018b','urbano','densidade','negativo'],

['11_Barnett 2020','socioeconomico','renda','positivo'],
['11_Barnett 2020','socioeconomico','ocupacao','positivo'],
['11_Barnett 2020','socioeconomico','estrutura_familiar','positivo'],

['12_Cole 2018','socioeconomico','renda','misto'],
['12_Cole 2018','urbano','disponibilidade_agua','misto'],

['13_Maldonado 2021','socioeconomico','moradores','positivo'],
['13_Maldonado 2021','socioeconomico','preco_agua','negativo'],
['13_Maldonado 2021','socioeconomico','renda','positivo'],

['14_Heyman 2022','socioeconomico','preco_agua','negativo'],
['14_Heyman 2022','urbano','disponibilidade_agua','positivo'],

['15_Gross 2023','climatico','temperatura','positivo'],
['15_Gross 2023','climatico','precipitacao','negativo'],
['15_Gross 2023','socioeconomico','renda','misto'],

['16_Ribas 2024','socioeconomico','renda','negativo'],
['16_Ribas 2024','socioeconomico','estrutura_familiar','positivo'],

['17_Liu 2024','urbano','urbanizacao','positivo'],
['17_Liu 2024','urbano','densidade','misto'],
['17_Liu 2024','socioeconomico','renda','positivo'],

['18_Sunarwibowo 2025','climatico','precipitacao','negativo'],
['18_Sunarwibowo 2025','urbano','disponibilidade_agua','misto'],

['20_Wang 2017','socioeconomico','renda','positivo'],
['20_Wang 2017','urbano','densidade','negativo'],

['21_Griffioen 2014','fisico','area_construida','positivo'],
['21_Griffioen 2014','urbano','densidade','negativo'],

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
    columns=[
        "autor",
        "categoria",
        "variavel",
        "efeito"
    ]
)


# remove número usado apenas para ordenar

df["autor"] = (
    df["autor"]
    .str.replace(
        r"^\d+_",
        "",
        regex=True
    )
)

# =====================================================
# CONFIGURAÇÕES
# =====================================================

categorias = [
    "socioeconomico",
    "fisico",
    "climatico",
    "urbano"
]


variaveis_categoria = {

    "socioeconomico": [
        "moradores",
        "preco_agua",
        "estrutura_familiar",
        "ocupacao",
        "renda"
    ],

    "fisico": [
        "jardim",
        "piscina",
        "area_construida"
    ],

    "climatico": [
        "evapotranspiracao",
        "precipitacao",
        "temperatura"
    ],

    "urbano": [
        "disponibilidade_agua",
        "urbanizacao",
        "uso_solo",
        "densidade"
    ]

}


nomes_variaveis = {

    "moradores": "Moradores",
    "preco_agua": "Preço da água",
    "estrutura_familiar": "Estrutura familiar",
    "ocupacao": "Ocupação",
    "renda": "Renda",

    "jardim": "Jardim",
    "piscina": "Piscina",
    "area_construida": "Área construída",

    "evapotranspiracao": "Evapotranspiração",
    "precipitacao": "Precipitação",
    "temperatura": "Temperatura",

    "disponibilidade_agua": "Disponibilidade de água",
    "urbanizacao": "Urbanização",
    "uso_solo": "Uso do solo",
    "densidade": "Densidade urbana"

}


# =====================================================
# MATRIZ DO HARVEST PLOT
# =====================================================


variaveis = []

for cat in categorias:

    variaveis.extend(
        variaveis_categoria[cat]
    )


autores = sorted(
    df["autor"].unique()
)


matriz = pd.DataFrame(

    "",

    index=autores,

    columns=variaveis

)


for _, linha in df.iterrows():

    matriz.loc[
        linha["autor"],
        linha["variavel"]
    ] = linha["efeito"]



# =====================================================
# FIGURA
# =====================================================


fig_altura = max(
    8,
    len(autores)*0.35
)


fig, ax = plt.subplots(
    figsize=(18, fig_altura)
)


fig.patch.set_facecolor("white")
ax.set_facecolor("white")



# posições

x_pos = {

    var:i

    for i,var in enumerate(variaveis)

}


y_pos = {

    autor:i

    for i,autor in enumerate(autores[::-1])

}



# =====================================================
# PLOTAGEM
# =====================================================


simbolos = {

    "positivo":"^",
    "negativo":"v",
    "misto":"s"

}


for autor in autores:

    for variavel in variaveis:

        efeito = matriz.loc[
            autor,
            variavel
        ]


        if efeito != "":

            ax.scatter(

                x_pos[variavel],

                y_pos[autor],

                marker=simbolos[efeito],

                s=180,

                color="black",

                edgecolor="black",

                linewidth=0.8,

                zorder=3

            )



# =====================================================
# LINHAS DE SEPARAÇÃO DOS FATORES
# =====================================================


acumulado = 0


for categoria in categorias[:-1]:

    acumulado += len(
        variaveis_categoria[categoria]
    )


    ax.axvline(

        acumulado-0.5,

        color="black",

        linewidth=1.2,

        linestyle="-",

        alpha=0.8,

        zorder=1

    )



# =====================================================
# EIXOS
# =====================================================


ax.set_xticks(
    range(len(variaveis))
)


ax.set_xticklabels(

    [
        nomes_variaveis[v]
        for v in variaveis
    ],

    rotation=45,

    ha="right",

    fontsize=10

)


ax.set_yticks(
    range(len(autores))
)


ax.set_yticklabels(

    autores[::-1],

    fontsize=9

)



ax.set_xlabel(
    "Variáveis analisadas",
    fontsize=12
)


ax.set_ylabel(
    "Estudos",
    fontsize=12
)



ax.grid(

    axis="y",

    linestyle=":",

    alpha=0.35

)



ax.spines["top"].set_visible(False)

ax.spines["right"].set_visible(False)



# =====================================================
# LEGENDA
# =====================================================


legenda = [

    Line2D(

        [0],[0],

        marker="^",

        color="black",

        markerfacecolor="black",

        markeredgecolor="black",

        markersize=10,

        linestyle="",

        label="Associação positiva"

    ),


    Line2D(

        [0],[0],

        marker="v",

        color="black",

        markerfacecolor="black",

        markeredgecolor="black",

        markersize=10,

        linestyle="",

        label="Associação negativa"

    ),


    Line2D(

        [0],[0],

        marker="s",

        color="black",

        markerfacecolor="black",

        markeredgecolor="black",

        markersize=10,

        linestyle="",

        label="Associação mista"

    )

]


ax.legend(

    handles=legenda,

    title="Sentido da associação",

    fontsize=11,

    title_fontsize=12,

    loc="upper left",

    bbox_to_anchor=(1.02,1),

    frameon=False

)



# =====================================================
# NOMES DAS CATEGORIAS
# =====================================================

nomes_categorias = {

    "socioeconomico": "(a) Socioeconômicos e demográficos",

    "fisico": "(b) Físicos",

    "climatico": "(c) Climáticos",

    "urbano": "(d) Urbanos"

}

inicio = 0


for categoria in categorias:

    n = len(
        variaveis_categoria[categoria]
    )


    centro = inicio + (n-1)/2


    ax.text(

        centro,

        len(autores)+0.3,

        nomes_categorias[categoria],

        ha="center",

        fontsize=12,

        fontweight="bold"

    )


    inicio += n



plt.subplots_adjust(

    left=0.20,

    right=0.80,

    top=0.90,

    bottom=0.22

)



plt.savefig(

    "harvest_plot_final.png",

    dpi=600,

    bbox_inches="tight"

)


plt.show()


print(
    "HARVEST PLOT FINAL GERADO COM SUCESSO"
)