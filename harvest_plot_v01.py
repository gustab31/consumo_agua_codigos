import requests
import pandas as pd
import matplotlib.pyplot as plt
import re

doi = "10.3390/w17040600"

categorias = {
    "Climática": [
        "rain", "rainfall", "precipitation", "climate", "temperature"
    ],
    "Infraestrutura": [
        "infrastructure", "water supply", "distribution",
        "drainage", "network"
    ],
    "Urbana": [
        "urban", "city", "land use", "urbanization",
        "settlement"
    ],
    "Governança": [
        "policy", "governance", "management",
        "planning", "regulation"
    ]
}

url = f"https://api.crossref.org/works/{doi}"
resp = requests.get(url, timeout=15)

data = resp.json()["message"]

titulo = " ".join(data.get("title", []))
resumo = re.sub(r"<.*?>", "", data.get("abstract", ""))

texto = (titulo + " " + resumo).lower()

resultado = {}

for categoria, termos in categorias.items():
    ocorrencias_totais = 0

    for termo in termos:
        ocorrencias = len(
            re.findall(rf"\b{re.escape(termo)}\b", texto)
        )
        ocorrencias_totais += ocorrencias

    # escala harvest
    if ocorrencias_totais == 0:
        peso = 0
    elif ocorrencias_totais == 1:
        peso = 1
    elif ocorrencias_totais <= 3:
        peso = 2
    else:
        peso = 3

    resultado[categoria] = peso

df = pd.DataFrame({
    "Categoria": list(resultado.keys()),
    "Peso": list(resultado.values())
})

plt.figure(figsize=(8,5))
plt.barh(df["Categoria"], df["Peso"])
plt.xlabel("Força da evidência (0–3)")
plt.title("Harvest Plot – intensidade temática")
plt.xlim(0, 3.2)
plt.tight_layout()
plt.show()