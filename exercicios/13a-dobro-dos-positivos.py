# titulo: Dobro dos positivos
# secao: funcoes-avancadas
# nivel: fácil
# enunciado: `dobrar_positivos` devolve uma lista com o dobro de cada número maior que zero. Os outros ficam de fora.
# dica: Uma comprehension resolve: o que você quer, de onde vem, quais passam.

# %% inicial
def dobrar_positivos(nums):
    ...

# %% solucao
def dobrar_positivos(nums):
    return [n * 2 for n in nums if n > 0]

# %% testes
dobrar_positivos([1, -2, 3]) == [2, 6]
dobrar_positivos([0, -1]) == []
dobrar_positivos([5]) == [10]
