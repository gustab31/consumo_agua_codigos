# ===============================================================
#
# WORD CLOUD CIENTÍFICA
#
# Layout semelhante ao artigo
#
# Autor: ChatGPT
#
# ===============================================================

import math
import random
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
from matplotlib.patches import Rectangle

# ---------------------------------------------------------------
# CONFIGURAÇÕES
# ---------------------------------------------------------------

random.seed(15)
np.random.seed(15)

LARGURA = 120
ALTURA = 90

FIGSIZE = (14,10)

DPI = 600

FONT = FontProperties(
    family="DejaVu Sans"
)

# ---------------------------------------------------------------
# CORES
# ---------------------------------------------------------------

CORES = [

"#595959",
"#1B9E77",
"#3F51B5",
"#6A1B9A",
"#E67E22",
"#4CAF50",
"#5E35B1",
"#2E7D32"

]

CORES_FIXAS = {

"water":"#595959",

"consumption":"#6A1B9A",

"use":"#3F51B5",

"residential":"#E67E22",

"demand":"#E67E22",

"urban":"#2E7D32",

"analysis":"#2E7D32",

"household":"#2E7D32",

"spatial":"#2E7D32"

}

# ---------------------------------------------------------------
# DICIONÁRIO
# (COLE AQUI O SEU DICIONÁRIO "frequencias")
# ---------------------------------------------------------------

frequencias = {

# COLE AQUI
# exatamente o mesmo dicionário
# que você já possui

}

# ---------------------------------------------------------------
# ORDENAÇÃO
# ---------------------------------------------------------------

palavras = sorted(

    frequencias.items(),

    key=lambda x:x[1],

    reverse=True

)

# ---------------------------------------------------------------
# TAMANHOS
# ---------------------------------------------------------------

valores = np.array(

    [i[1] for i in palavras]

)

vmax = valores.max()

vmin = valores.min()

def tamanho(v):

    return np.interp(

        v,

        [vmin,vmax],

        [8,58]

    )

# ---------------------------------------------------------------
# COR
# ---------------------------------------------------------------

def cor(nome):

    if nome in CORES_FIXAS:

        return CORES_FIXAS[nome]

    return random.choice(CORES)

# ---------------------------------------------------------------
# CAIXA DA PALAVRA
# ---------------------------------------------------------------

def caixa(

        palavra,

        fontsize

):

    tp = TextPath(

        (0,0),

        palavra,

        prop=FontProperties(

            family="DejaVu Sans",

            size=fontsize

        )

    )

    bb = tp.get_extents()

    largura = bb.width*0.015

    altura = bb.height*0.015

    return largura,altura

# ---------------------------------------------------------------
# LISTA DAS PALAVRAS JÁ DESENHADAS
# ---------------------------------------------------------------

ocupadas = []

# ===============================================================
# POSIÇÕES FIXAS DAS PALAVRAS PRINCIPAIS
# ===============================================================

fixas = {

    "water":(60,45),

    "consumption":(79,44),

    "use":(60,30),

    "residential":(35,44),

    "demand":(42,28),

    "urban":(35,58),

    "analysis":(63,58),

    "household":(24,63),

    "spatial":(83,30),

}

# ===============================================================
# COLISÃO
# ===============================================================

def colide(

        x,

        y,

        w,

        h

):

    for xx,yy,ww,hh in ocupadas:

        if abs(x-xx) < (w+ww)/2:

            if abs(y-yy) < (h+hh)/2:

                return True

    return False

# ===============================================================
# REGISTRAR
# ===============================================================

def registrar(

        x,

        y,

        w,

        h

):

    ocupadas.append(

        (

            x,

            y,

            w,

            h

        )

    )

# ===============================================================
# ESPIRAL
# ===============================================================

def espiral():

    ang = 0

    raio = 2

    while True:

        x = 60 + raio*np.cos(ang)

        y = 45 + raio*np.sin(ang)

        yield x,y

        ang += 0.32

        raio += 0.16

# ===============================================================
# FIGURA
# ===============================================================

fig = plt.figure(

    figsize=FIGSIZE,

    dpi=DPI

)

ax = plt.gca()

ax.set_xlim(

    0,

    LARGURA

)

ax.set_ylim(

    0,

    ALTURA

)

ax.axis("off")

# ===============================================================
# DESENHAR PRINCIPAIS
# ===============================================================

for palavra,valor in palavras:

    if palavra not in fixas:

        continue

    fs = tamanho(valor)

    w,h = caixa(

        palavra,

        fs

    )

    x,y = fixas[palavra]

    registrar(

        x,

        y,

        w,

        h

    )

    ax.text(

        x,

        y,

        palavra,

        fontsize=fs,

        fontweight="bold",

        color=cor(palavra),

        ha="center",

        va="center",

        family="DejaVu Sans"

    )

# ===============================================================
# RESTANTE DAS PALAVRAS
# ===============================================================

gerador = espiral()

restantes=[]

for palavra,valor in palavras:

    if palavra in fixas:

        continue

    restantes.append(

        (

            palavra,

            valor

        )

    )

print(

    "Palavras:",

    len(restantes)

)
# ===============================================================
# EMPACOTAMENTO DAS PALAVRAS
# ===============================================================

for palavra, valor in restantes:

    fs = tamanho(valor)

    w, h = caixa(

        palavra,

        fs

    )

    colocado = False

    tentativas = 0

    while tentativas < 4000:

        x, y = next(gerador)

        # ------------------------------------------
        # Limita ao formato elíptico
        # ------------------------------------------

        dx = (x - 60) / 50.0
        dy = (y - 45) / 35.0

        if dx*dx + dy*dy > 1:

            tentativas += 1
            continue

        # ------------------------------------------
        # Sem colisão?
        # ------------------------------------------

        if not colide(

            x,

            y,

            w,

            h

        ):

            registrar(

                x,

                y,

                w,

                h

            )

            ax.text(

                x,

                y,

                palavra,

                fontsize=fs,

                color=cor(palavra),

                ha="center",

                va="center",

                family="DejaVu Sans"

            )

            colocado = True

            break

        tentativas += 1

    if not colocado:

        continue

print("Todas as palavras desenhadas.")

# ===============================================================
# PRIMEIRA ETAPA DE COMPACTAÇÃO
# ===============================================================

for _ in range(30):

    for txt in ax.texts:

        palavra = txt.get_text()

        x = txt.get_position()[0]
        y = txt.get_position()[1]

        if palavra in fixas:

            continue

        nx = x + (60 - x) * 0.015
        ny = y + (45 - y) * 0.015

        txt.set_position(

            (

                nx,

                ny

            )

        )

# ===============================================================
# SEGUNDA ETAPA
# ===============================================================

for _ in range(25):

    for txt in ax.texts:

        palavra = txt.get_text()

        if palavra in fixas:

            continue

        x = txt.get_position()[0]
        y = txt.get_position()[1]

        x += np.random.uniform(

            -0.08,

            0.08

        )

        y += np.random.uniform(

            -0.08,

            0.08

        )

        txt.set_position(

            (

                x,

                y

            )

        )

print("Compactação concluída.")
# ===============================================================
# COMPACTAÇÃO INTELIGENTE
# ===============================================================

print("Iniciando compactação...")

for etapa in range(80):

    for txt in ax.texts:

        palavra = txt.get_text()

        if palavra in fixas:
            continue

        x, y = txt.get_position()

        # -------------------------------------------------------
        # força em direção ao centro
        # -------------------------------------------------------

        fx = (60 - x) * 0.025
        fy = (45 - y) * 0.025

        # -------------------------------------------------------
        # repulsão entre palavras
        # -------------------------------------------------------

        for other in ax.texts:

            if other is txt:
                continue

            ox, oy = other.get_position()

            dx = x - ox
            dy = y - oy

            dist = math.sqrt(dx*dx + dy*dy)

            if dist == 0:
                continue

            if dist < 5:

                fx += dx/dist * 0.18
                fy += dy/dist * 0.18

        nx = x + fx
        ny = y + fy

        # -------------------------------------------------------
        # mantém dentro da elipse
        # -------------------------------------------------------

        ex = (nx-60)/50
        ey = (ny-45)/35

        if ex*ex + ey*ey < 1:

            txt.set_position(

                (

                    nx,

                    ny

                )

            )

print("Compactação concluída.")

# ===============================================================
# AJUSTE DAS PALAVRAS MAIORES
# ===============================================================

for txt in ax.texts:

    palavra = txt.get_text()

    if palavra=="water":

        txt.set_fontsize(60)
        txt.set_fontweight("bold")

    elif palavra=="consumption":

        txt.set_fontsize(48)

    elif palavra=="use":

        txt.set_fontsize(42)

    elif palavra=="residential":

        txt.set_fontsize(38)

    elif palavra=="demand":

        txt.set_fontsize(34)

# ===============================================================
# AJUSTE DAS PALAVRAS MÉDIAS
# ===============================================================

for txt in ax.texts:

    palavra = txt.get_text()

    if palavra in [

        "urban",

        "analysis",

        "household",

        "spatial",

        "management",

        "population",

        "housing",

        "groundwater",

        "future",

        "development"

    ]:

        txt.set_fontweight("bold")

        txt.set_alpha(0.98)

# ===============================================================
# SUAVIZAÇÃO
# ===============================================================

for txt in ax.texts:

    if txt.get_fontsize() < 18:

        txt.set_alpha(0.92)

print("Ajustes finais concluídos.")

# ===============================================================
# REFINAMENTO FINAL
# ===============================================================

print("Refinando layout...")

for _ in range(120):

    for txt in ax.texts:

        palavra = txt.get_text()

        if palavra in fixas:
            continue

        x, y = txt.get_position()

        # aproxima lentamente do centro
        x += (60 - x) * 0.004
        y += (45 - y) * 0.004

        # pequena perturbação para ocupar espaços vazios
        x += np.random.uniform(-0.03,0.03)
        y += np.random.uniform(-0.03,0.03)

        # mantém na elipse

        ex = (x-60)/49
        ey = (y-45)/34

        if ex**2 + ey**2 <= 1:

            txt.set_position((x,y))

# ===============================================================
# AJUSTE AUTOMÁTICO DAS CORES
# ===============================================================

for txt in ax.texts:

    palavra = txt.get_text()

    if palavra in CORES_FIXAS:

        txt.set_color(

            CORES_FIXAS[palavra]

        )

    else:

        txt.set_color(

            random.choice(CORES)

        )

# ===============================================================
# TAMANHOS
# ===============================================================

for txt in ax.texts:

    s = txt.get_fontsize()

    if s < 10:

        txt.set_fontsize(9)

    elif s > 60:

        txt.set_fontsize(60)

# ===============================================================
# FUNDO
# ===============================================================

ax.set_facecolor("white")

fig.patch.set_facecolor("white")

plt.tight_layout(
    pad=0.4
)

# ===============================================================
# EXPORTAÇÃO
# ===============================================================

print("Salvando figuras...")

plt.savefig(

    "wordcloud_artigo.png",

    dpi=600,

    bbox_inches="tight",

    facecolor="white"

)

plt.savefig(

    "wordcloud_artigo.svg",

    bbox_inches="tight",

    facecolor="white"

)

plt.savefig(

    "wordcloud_artigo.pdf",

    bbox_inches="tight",

    facecolor="white"

)

print("Arquivos exportados.")

print("--------------------------------------")
print("PNG")
print("SVG")
print("PDF")
print("--------------------------------------")

# ===============================================================
# ÚLTIMA COMPACTAÇÃO
# ===============================================================

print("Última otimização...")

for _ in range(80):

    for txt in ax.texts:

        palavra = txt.get_text()

        if palavra in fixas:
            continue

        x,y = txt.get_position()

        # aproxima lentamente do centro

        x += (60-x)*0.002
        y += (45-y)*0.002

        txt.set_position((x,y))

# ===============================================================
# CENTRALIZA A FIGURA
# ===============================================================

xs=[]
ys=[]

for txt in ax.texts:

    x,y=txt.get_position()

    xs.append(x)
    ys.append(y)

cx=np.mean(xs)
cy=np.mean(ys)

dx=60-cx
dy=45-cy

for txt in ax.texts:

    x,y=txt.get_position()

    txt.set_position(

        (

            x+dx,

            y+dy

        )

    )

# ===============================================================
# AJUSTES FINAIS
# ===============================================================

plt.xlim(6,114)
plt.ylim(7,83)

plt.axis("off")

plt.tight_layout()

plt.savefig(

    "wordcloud_artigo_final.png",

    dpi=600,

    bbox_inches="tight",

    facecolor="white"

)

plt.savefig(

    "wordcloud_artigo_final.svg",

    bbox_inches="tight"

)

plt.savefig(

    "wordcloud_artigo_final.pdf",

    bbox_inches="tight"

)

print()

print("="*60)
print("WORD CLOUD GERADA COM SUCESSO")
print("="*60)
print("Arquivos:")
print("wordcloud_artigo_final.png")
print("wordcloud_artigo_final.svg")
print("wordcloud_artigo_final.pdf")
print("="*60)

plt.show()