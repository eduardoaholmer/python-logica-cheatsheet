# titulo: Segundo maior
# secao: listas
# nivel: médio
# enunciado: `segundo_maior` devolve o segundo maior número da lista, sem contar repetidos e sem mudar a lista original.
# dica: `set()` tira os repetidos e `sorted()` devolve uma lista nova.

# %% inicial
def segundo_maior(nums):
    ...

# %% solucao
def segundo_maior(nums):
    return sorted(set(nums))[-2]

# %% testes
segundo_maior([3, 41, 12, 9, 74]) == 41
segundo_maior([5, 5, 4]) == 4
segundo_maior([-1, -2]) == -2
