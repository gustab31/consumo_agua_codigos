import matplotlib.pyplot as plt
from wordcloud import WordCloud

# Lista de palavras com pesos hierárquicos
# Pesos altos para destaque, pesos baixos (1) para as demais
pesos = {
    'water': 500, 'consumption': 400, 'demand': 300, 'household': 250, 
    'urban': 200, 'spatial': 150, 'determinants': 150, 'climate': 120,
    'change': 120, 'models': 100, 'analysis': 100,
    # Todas as outras palavras da sua lista com peso 1 para garantir presença
}

# Preenchendo o dicionário com todas as suas palavras (peso 1 para as menores)
palavras_da_lista = [
    'access', 'aggregated', 'apartment', 'areas', 'auckland', 'awareness',
    'bandung', 'basic', 'behavior', 'building', 'california', 'can', 'census', 
    'changes', 'characteristics', 'china', 'cities', 'city', 'cognitive', 
    'common', 'communication', 'community', 'coordination', 'costs', 'covid',
    'demographic', 'depletion', 'develop', 'development', 'district', 
    'domestic', 'drought', 'droughts', 'economic', 'effects', 'empirical', 
    'environmental', 'explore', 'external', 'factors', 'fallacy', 'families', 
    'family', 'fresno', 'future', 'gini', 'groundwater', 'growth', 'help', 
    'heterogeneity', 'high', 'hillsboro', 'house', 'housing', 'impact', 
    'important', 'include', 'income', 'increase', 'indicate', 'indoor', 
    'influence', 'integration', 'interannual', 'irrigation', 'jatisari', 
    'land', 'lead', 'least', 'levels', 'low', 'low-rise', 'management', 
    'mdra', 'metropolitan', 'mixed', 'multidimensional', 'municipal', 
    'national', 'negative', 'neighborhood', 'outdoor', 'oregon', 'pandemic', 
    'paper', 'paso', 'patterns', 'period', 'perstressors', 'phoenix', 
    'policies', 'policy', 'population', 'portland', 'pricing', 'property', 
    'ranges', 'regression', 'research', 'resource', 'results', 'revealed', 
    'rich', 'scale', 'scales', 'scarcity', 'scenarios', 'sector', 'sensitive', 
    'sfr', 'show', 'significant', 'single', 'size', 'social', 'socioeconomic', 
    'southern', 'styled', 'supply', 'support', 'tract', 'turn', 'turning', 
    'two', 'users', 'utilities', 'variation', 'village', 'vulnerable', 
    'ward', 'watersaving', 'western', 'will', 'year'
]

for p in palavras_da_lista:
    if p not in pesos:
        pesos[p] = 1

# Configuração para manter o destaque hierárquico
wc = WordCloud(
    width=3000, 
    height=3000, 
    background_color='white', 
    prefer_horizontal=1.0, 
    collocations=False,
    max_words=len(pesos), 
    min_font_size=2
)

wc.generate_from_frequencies(pesos)

plt.figure(figsize=(30, 30))
plt.imshow(wc, interpolation='bilinear')
plt.axis('off')
plt.show()