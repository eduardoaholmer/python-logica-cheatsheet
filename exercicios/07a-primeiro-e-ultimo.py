# titulo: Primeiro e último
# secao: listas
# nivel: fácil
# enunciado: `pontas` devolve uma lista com o primeiro e o último item da lista recebida. Se ela tiver um item só, ele aparece duas vezes.
# dica: O primeiro está no índice `0` e o último no `-1`. Monte uma lista nova com os dois.

# %% inicial
def pontas(lista):
    ...

# %% solucao
def pontas(lista):
    return [lista[0], lista[-1]]

# %% testes
pontas([1, 2, 3, 4]) == [1, 4]
pontas(["a", "b"]) == ["a", "b"]
pontas([7]) == [7, 7]
