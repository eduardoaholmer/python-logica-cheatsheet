# titulo: Sem estragar a original
# secao: pegadinhas
# nivel: médio
# enunciado: `com_item` devolve uma lista com o item no fim, mas hoje também muda a lista que recebeu. Conserte.
# dica: `nova = lista` aponta para a mesma lista. Copie com `.copy()` ou monte outra com `lista + [item]`.

# %% inicial
def com_item(lista, item):
    nova = lista
    nova.append(item)
    return nova

# %% solucao
def com_item(lista, item):
    nova = lista.copy()
    nova.append(item)
    return nova

# %% testes
com_item([1, 2], 3) == [1, 2, 3]
[com_item(original := [1], 2), original] == [[1, 2], [1]]
com_item([], "a") == ["a"]
