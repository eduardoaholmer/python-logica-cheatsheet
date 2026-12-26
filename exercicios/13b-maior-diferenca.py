# titulo: Maior diferença
# secao: funcoes-avancadas
# nivel: médio
# enunciado: `maior_diferenca` recebe duas listas do mesmo tamanho, compara item com item e devolve a maior distância entre os pares, sempre positiva.
# dica: `zip` junta os pares e `abs(a - b)` dá a distância. O `max()` aceita um gerador direto nos parênteses.

# %% inicial
def maior_diferenca(a, b):
    ...

# %% solucao
def maior_diferenca(a, b):
    return max(abs(x - y) for x, y in zip(a, b))

# %% testes
maior_diferenca([1, 5, 3], [2, 1, 3]) == 4
maior_diferenca([10], [3]) == 7
maior_diferenca([1, 2], [1, 2]) == 0
