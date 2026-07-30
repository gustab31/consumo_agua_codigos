import matplotlib.pyplot as plt
from wordcloud import WordCloud
import random

# ==========================================================
# PESOS DAS PALAVRAS
# ==========================================================

pesos = {
    'water': 500,
    'consumption': 400,
    'demand': 300,
    'household': 250,
    'urban': 200,
    'spatial': 150,
    'determinants': 150,
    'climate': 120,
    'change': 120,
    'models': 100,
    'analysis': 100,
}

# ==========================================================
# TODAS AS PALAVRAS
# ==========================================================

palavras_da_lista = [

'access','aggregated','apartment','areas','auckland','awareness',
'bandung','basic','behavior','building','california','can','census',
'changes','characteristics','china','cities','city','cognitive',
'common','communication','community','coordination','costs','covid',
'demographic','depletion','develop','development','district',
'domestic','drought','droughts','economic','effects','empirical',
'environmental','explore','external','factors','fallacy','families',
'family','fresno','future','gini','groundwater','growth','help',
'heterogeneity','high','hillsboro','house','housing','impact',
'important','include','income','increase','indicate','indoor',
'influence','integration','interannual','irrigation','jatisari',
'land','lead','least','levels','low','low-rise','management',
'mdra','metropolitan','mixed','multidimensional','municipal',
'national','negative','neighborhood','outdoor','oregon','pandemic',
'paper','paso','patterns','period','perstressors','phoenix',
'policies','policy','population','portland','pricing','property',
'ranges','regression','research','resource','results','revealed',
'rich','scale','scales','scarcity','scenarios','sector',
'sensitive','sfr','show','significant','single','size','social',
'socioeconomic','southern','styled','supply','support','tract',
'turn','turning','two','users','utilities','variation','village',
'vulnerable','ward','watersaving','western','will','year'

]

for palavra in palavras_da_lista:
    if palavra not in pesos:
        pesos[palavra] = 1

# ==========================================================
# CORES
# ==========================================================

cores = [

"#d73027",   # vermelho
"#fc8d59",   # laranja
"#fee08b",   # amarelo
"#91cf60",   # verde
"#1a9850",   # verde escuro
"#66c2a5",   # verde água
"#41b6c4",   # ciano
"#3288bd",   # azul
"#5e4fa2",   # roxo

]

def color_func(*args, **kwargs):
    return random.choice(cores)

# ==========================================================
# WORD CLOUD
# ==========================================================

wc = WordCloud(

    width=4200,
    height=3200,

    background_color="white",

    prefer_horizontal=0.92,

    random_state=15,      # muda a posição das palavras

    collocations=False,

    max_words=1000,        # garante todas

    min_font_size=2,

    max_font_size=320,

    margin=2,

    relative_scaling=0,

    color_func=color_func

)

wc.generate_from_frequencies(pesos)

# ==========================================================
# PLOT
# ==========================================================

plt.figure(figsize=(18,14))

plt.imshow(
    wc,
    interpolation="bilinear"
)

plt.axis("off")

plt.tight_layout(pad=0)

plt.savefig(
    "wordcloud_keywords.png",
    dpi=600,
    bbox_inches="tight",
    facecolor="white"
)

plt.show()