# titulo: Girar a lista
# secao: listas
# nivel: difícil
# enunciado: `girar` leva os últimos `n` itens para o começo e devolve uma lista nova: `girar([1, 2, 3, 4, 5], 2)` dá `[4, 5, 1, 2, 3]`. O `n` pode ser maior que a lista: aí ela dá a volta.
# dica: Junte duas fatias: os últimos `n` e o que sobra. Para o `n` grande, use o resto: girar 7 vezes uma lista de 5 é igual a girar 2. Cuide da lista vazia.

# %% inicial
def girar(lista, n):
    ...

# %% solucao
def girar(lista, n):
    if not lista:
        return []
    corte = len(lista) - n % len(lista)
    return lista[corte:] + lista[:corte]

# %% testes
girar([1, 2, 3, 4, 5], 2) == [4, 5, 1, 2, 3]
girar([1, 2, 3, 4, 5], 7) == [4, 5, 1, 2, 3]
girar([1, 2, 3], 0) == [1, 2, 3]
girar([1, 2, 3], 3) == [1, 2, 3]
girar([], 4) == []
