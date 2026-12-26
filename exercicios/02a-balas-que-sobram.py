# titulo: Balas que sobram
# secao: operadores
# nivel: fácil
# enunciado: `sobra` recebe o total de balas e o número de crianças. Cada criança ganha a mesma quantidade inteira. Devolva quantas balas sobram.
# dica: O que sobra de uma divisão inteira é o resto: `%`.

# %% inicial
def sobra(balas, criancas):
    ...

# %% solucao
def sobra(balas, criancas):
    return balas % criancas

# %% testes
sobra(17, 5) == 2
sobra(20, 5) == 0
sobra(3, 5) == 3
