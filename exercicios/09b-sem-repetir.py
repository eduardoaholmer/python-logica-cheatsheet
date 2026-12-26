# titulo: Sem repetir, na mesma ordem
# secao: tuplas
# nivel: médio
# enunciado: `sem_repetir` devolve uma lista sem os repetidos, mantendo a ordem em que cada item apareceu pela primeira vez.
# dica: `list(set(lista))` perde a ordem. Percorra a lista guardando num `set` o que já viu, e só acrescente o que ainda não está nele.

# %% inicial
def sem_repetir(lista):
    ...

# %% solucao
def sem_repetir(lista):
    vistos = set()
    resultado = []
    for item in lista:
        if item not in vistos:
            vistos.add(item)
            resultado.append(item)
    return resultado

# %% testes
sem_repetir([3, 1, 3, 2, 1]) == [3, 1, 2]
sem_repetir(["z", "a", "z"]) == ["z", "a"]
sem_repetir([]) == []
