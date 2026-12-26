# titulo: Celsius para Fahrenheit
# secao: variaveis
# nivel: médio
# enunciado: `fahrenheit` recebe a temperatura em Celsius como texto, tipo `"36.6"`, e devolve em Fahrenheit com uma casa decimal. A conta é C × 9 / 5 + 32.
# dica: O texto tem ponto, então converta com `float()`. `round(valor, 1)` deixa uma casa.

# %% inicial
def fahrenheit(texto):
    ...

# %% solucao
def fahrenheit(texto):
    celsius = float(texto)
    return round(celsius * 9 / 5 + 32, 1)

# %% testes
fahrenheit("0") == 32.0
fahrenheit("100") == 212.0
fahrenheit("36.6") == 97.9
fahrenheit("-40") == -40.0
