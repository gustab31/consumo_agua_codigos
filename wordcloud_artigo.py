# ==========================================================
# WORDCLOUD - REVISÃO SISTEMÁTICA
# Autor: Gustavo
# ==========================================================

import random
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# ==========================================================
# FREQUÊNCIAS
# (aproximadas conforme a figura do artigo)
# ==========================================================

frequencias = {

# PRINCIPAIS

"water":300,
"consumption":220,
"use":180,
"residential":170,
"demand":150,
"determinants":135,
"urban":125,
"household":120,
"analysis":115,
"spatial":110,
"city":105,
"housing":100,
"population":96,
"income":94,
"management":92,
"groundwater":90,
"climate":88,
"future":86,
"development":84,
"community":82,
"policy":80,
"census":78,
"data":76,
"resources":74,
"supply":72,
"domestic":70,
"municipal":68,
"research":66,
"environmental":64,
"social":62,
"socioeconomic":60,
"change":58,
"changes":56,
"urbanization":54,
"characteristics":52,
"patterns":50,
"variation":48,
"models":46,
"modeling":44,
"predictions":42,
"regression":40,
"factors":39,
"results":38,
"resource":37,
"scenarios":36,
"scale":35,
"scales":34,
"house":33,
"building":32,
"buildings":31,
"apartment":30,
"property":29,
"outdoor":28,
"indoor":27,
"irrigation":26,
"land":25,
"households":24,
"government":23,
"assessment":22,
"relationship":21,
"availability":20,
"conditions":19,
"blocks":18,
"groups":17,
"using":16,
"different":15,
"although":14,
"across":13,
"develop":12,
"uses":11,
"years":10,
"temporal":9,
"spatiotemporal":45,

# A

"access":18,
"aggregated":12,
"areas":18,
"auckland":15,
"awareness":14,

# B

"bandung":16,
"basic":10,
"behavior":20,

# C

"california":24,
"can":14,
"china":20,
"cities":26,
"cognitive":10,
"common":12,
"communication":10,
"coordination":10,
"costs":18,
"covid":14,

# D

"demographic":28,
"depletion":16,
"district":18,
"drought":20,
"droughts":14,

# E

"economic":20,
"effects":18,
"empirical":18,
"explore":10,
"external":12,

# F

"fallacy":8,
"families":12,
"family":18,
"fresno":14,

# G

"gini":12,
"growth":20,

# H

"help":10,
"heterogeneity":12,
"high":18,
"hillsboro":12,

# I

"impact":18,
"important":20,
"include":16,
"increase":24,
"indicate":16,
"influence":20,
"integration":18,
"interannual":16,

# J

"jatisari":12,

# L

"lead":14,
"least":12,
"levels":18,
"low":18,
"low-rise":12,
# M

"management":82,
"metropolitan":26,
"mixed":18,
"models":46,
"multidimensional":22,
"municipal":68,

# N

"national":20,
"negative":18,
"neighborhood":24,

# O

"oregon":24,
"outdoor":28,

# P

"pandemic":16,
"paper":14,
"paso":12,
"patterns":50,
"period":20,
"perstressors":10,
"phoenix":22,
"policies":24,
"policy":80,
"population":96,
"portland":20,
"pricing":18,
"property":29,

# R

"ranges":14,
"regression":40,
"research":66,
"resource":37,
"resources":74,
"results":38,
"revealed":16,
"rich":14,

# S

"scale":35,
"scales":34,
"scarcity":20,
"scenarios":36,
"sector":26,
"sensitive":16,
"sfr":12,
"show":14,
"significant":22,
"single":18,
"size":20,
"social":62,
"socioeconomic":60,
"southern":18,
"south":16,
"spatial":110,
"spatiotemporal":45,
"styled":10,
"supply":72,
"support":28,

# T

"tract":22,
"turn":12,
"turning":18,
"two":18,
"temporal":20,

# U

"urban":125,
"urbanization":54,
"users":24,
"utilities":26,

# V

"variation":48,
"village":18,
"vulnerable":20,

# W

"ward":18,
"watersaving":18,
"watersaving":18,
"western":20,
"will":18,

# Y

"year":22,

# PALAVRAS IDENTIFICADAS NA FIGURA

"capita":18,
"conditions":18,
"blocks":14,
"relationship":18,
"assessment":18,
"government":18,
"example":14,
"availability":18,
"uses":18,
"different":18,
"although":14,
"across":16,
"using":18,
"also":16,
"groups":18,
"ecological":18,
"day":14,
"first":14,
"people":22,
"poor":18,
"utilities":22,
"users":22,
"high-rise":12,
"multiscale":20,
"forecast":18,
"prediction":18,
"driving":18,
"monitoring":18,
"efficiency":18,
"sustainability":20,
"resilience":18,
"gis":18,
"mapping":18,
"forecasting":18,
"households":24,
"built":18,
"environment":18,
"planning":18,
"network":16,
"system":18,
"infrastructure":22,
"service":20,
"equity":18,
"affordability":20,
"quality":18,
"distribution":18,
"metering":18,
"conservation":26,
"efficiency":20

}

# ==========================================================
# PALETA DE CORES
# ==========================================================

cores = [
    "#4A4A4A",   # cinza
    "#5E3C99",   # roxo
    "#1B9E77",   # verde
    "#E67E22"    # laranja
]

def color_func(word, **kwargs):

    if word == "water":
        return "#4A4A4A"

    elif word == "consumption":
        return "#5E3C99"

    elif word in [
        "residential",
        "demand",
        "urban",
        "household",
        "population",
        "housing"
    ]:
        return "#E67E22"

    elif word in [
        "analysis",
        "spatial",
        "management",
        "groundwater",
        "policy",
        "resources",
        "supply"
    ]:
        return "#1B9E77"

    return random.choice(cores)


# ==========================================================
# WORD CLOUD
# ==========================================================

wc = WordCloud(

    width=2400,
    height=2200,

    background_color="white",

    max_words=500,

    prefer_horizontal=0.98,

    random_state=42,

    collocations=False,

    relative_scaling=0.28,

    margin=2,

    min_font_size=8,

    max_font_size=300

)

wc.generate_from_frequencies(frequencias)

wc.recolor(color_func=color_func)


# ==========================================================
# FIGURA
# ==========================================================

plt.figure(figsize=(12,11))

plt.imshow(wc, interpolation="bilinear")

plt.axis("off")

plt.tight_layout()

plt.savefig(

    "wordcloud_artigo.png",

    dpi=600,

    bbox_inches="tight",

    facecolor="white"

)

plt.show()

print("="*60)
print("Figura salva com sucesso!")
print("Arquivo: wordcloud_artigo.png")
print("="*60)