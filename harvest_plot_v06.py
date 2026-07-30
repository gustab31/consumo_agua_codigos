import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

plt.rcParams["font.family"] = "Times New Roman"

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

# Liu removido aqui

['17_Sunarwibowo 2025','climatico','precipitacao','negativo'],
['17_Sunarwibowo 2025','urbano','disponibilidade_agua','misto'],

['18_Wang 2017','socioeconomico','renda','positivo'],
['18_Wang 2017','urbano','densidade','negativo'],

['19_Griffioen 2014','fisico','area_construida','positivo'],
['19_Griffioen 2014','urbano','densidade','negativo'],

['20_Viñoles 2015','socioeconomico','renda','positivo'],
['20_Viñoles 2015','fisico','area_construida','positivo'],

['21_Loureiro 2015','fisico','jardim','positivo'],
['21_Loureiro 2015','climatico','temperatura','positivo'],

['22_House-Peters 2010','urbano','densidade','negativo'],
['22_House-Peters 2010','urbano','uso_solo','positivo'],
['22_House-Peters 2010','climatico','temperatura','positivo'],
['22_House-Peters 2010','socioeconomico','renda','positivo'],

['23_Chang 2017','urbano','uso_solo','positivo'],
['23_Chang 2017','urbano','densidade','negativo'],
['23_Chang 2017','socioeconomico','renda','positivo']

]
# =====================================================
# DATAFRAME
# =====================================================

df = pd.DataFrame(
    data,
    columns=[
        "autor",
        "categoria",
        "variavel",
        "efeito"
    ]
)

df["autor"] = (
    df["autor"]
      .str.replace(r"^\d+_", "", regex=True)
)

# =====================================================
# CONFIGURAÇÕES
# =====================================================

categorias = {

"socioeconomico":{

"titulo":"Fatores socioeconômicos e demográficos",

"arquivo":"Figura_B1_Socioeconomicos.png",

"variaveis":[

"moradores",
"preco_agua",
"estrutura_familiar",
"ocupacao",
"renda"

]

},

"fisico":{

"titulo":"Características físicas das edificações",

"arquivo":"Figura_B2_Edificacoes.png",

"variaveis":[

"jardim",
"piscina",
"area_construida"

]

},

"climatico":{

"titulo":"Condicionantes climáticos e sazonais",

"arquivo":"Figura_B3_Climaticos.png",

"variaveis":[

"evapotranspiracao",
"precipitacao",
"temperatura"

]

},

"urbano":{

"titulo":"Urbanização, políticas públicas e planejamento",

"arquivo":"Figura_B4_Urbano.png",

"variaveis":[

"disponibilidade_agua",
"urbanizacao",
"uso_solo",
"densidade"

]

}

}


nomes={

"moradores":"Moradores",

"preco_agua":"Preço da água",

"estrutura_familiar":"Estrutura familiar",

"ocupacao":"Ocupação",

"renda":"Renda",

"jardim":"Jardim",

"piscina":"Piscina",

"area_construida":"Área construída",

"evapotranspiracao":"Evapotranspiração",

"precipitacao":"Precipitação",

"temperatura":"Temperatura",

"disponibilidade_agua":"Disponibilidade de água",

"urbanizacao":"Urbanização",

"uso_solo":"Uso do solo",

"densidade":"Densidade urbana"

}


marcadores={

"positivo":"^",

"negativo":"v",

"misto":"s"

}


# =====================================================
# FUNÇÃO HARVEST PLOT
# =====================================================

def gerar_figura(categoria):

    info = categorias[categoria]

    variaveis = info["variaveis"]

    dados_cat = df[df["categoria"] == categoria].copy()


    autores = sorted(
        dados_cat["autor"].unique()
    )


    matriz = pd.DataFrame(
        "",
        index=autores,
        columns=variaveis
    )


    for _, linha in dados_cat.iterrows():

        matriz.loc[
            linha["autor"],
            linha["variavel"]
        ] = linha["efeito"]



    altura = max(
        8,
        len(autores)*0.48
    )


    largura = max(
        8,
        len(variaveis)*2.2
    )


    fig, ax = plt.subplots(
        figsize=(largura, altura)
    )


    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")


    x = {
        v:i for i,v in enumerate(variaveis)
    }


    y = {
        a:i for i,a in enumerate(autores[::-1])
    }



    for autor in autores:

        yy = y[autor]

        ax.hlines(

            yy,

            -0.5,

            len(variaveis)-0.5,

            color="0.90",

            linewidth=0.8,

            zorder=1

        )



    for _, linha in dados_cat.iterrows():

        ax.scatter(

            x[linha["variavel"]],

            y[linha["autor"]],

            marker=marcadores[linha["efeito"]],

            s=230,

            c="black",

            edgecolors="black",

            linewidths=0.8,

            zorder=3

        )



    ax.set_xticks(
        range(len(variaveis))
    )


    ax.set_xticklabels(

        [
            nomes[v]
            for v in variaveis
        ],

        fontsize=12,

        rotation=35,

        ha="right"

    )


    ax.set_yticks(
        range(len(autores))
    )


    ax.set_yticklabels(

        autores[::-1],

        fontsize=11

    )


    ax.set_title(

        info["titulo"],

        fontsize=18,

        fontweight="bold",

        pad=20

    )


    ax.set_ylabel(

        "Estudos",

        fontsize=14

    )


    ax.grid(

        axis="x",

        alpha=0.15,

        linestyle=":"

    )


    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)



    legenda=[

        Line2D(

            [0],[0],

            marker="^",

            linestyle="",

            color="black",

            markersize=10,

            label="Associação positiva"

        ),

        Line2D(

            [0],[0],

            marker="v",

            linestyle="",

            color="black",

            markersize=10,

            label="Associação negativa"

        ),

        Line2D(

            [0],[0],

            marker="s",

            linestyle="",

            color="black",

            markersize=10,

            label="Associação mista"

        )

    ]



    ax.legend(

        handles=legenda,

        loc="upper center",

        bbox_to_anchor=(0.5,-0.18),

        ncol=3,

        frameon=False,

        fontsize=11,

        title="Sentido da associação",

        title_fontsize=12

    )


    plt.subplots_adjust(

        left=0.24,

        right=0.98,

        top=0.90,

        bottom=0.25

    )


    return fig



# =====================================================
# GERAR FIGURAS
# =====================================================

for categoria in categorias.keys():

    fig = gerar_figura(categoria)

    arquivo = categorias[categoria]["arquivo"]


    fig.savefig(

        arquivo,

        dpi=600,

        facecolor="white",

        bbox_inches="tight"

    )


    plt.close(fig)


    print(
        f"{arquivo} gerada com sucesso!"
    )


print("\n===================================")
print("HARVEST PLOTS GERADOS COM SUCESSO!")
print("===================================")
