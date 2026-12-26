# titulo: Cédulas do troco
# secao: operadores
# nivel: difícil
# enunciado: `troco` recebe um valor inteiro em reais e devolve uma lista com quantas notas de 50, de 10 e moedas de 1 entregar, usando o menor número possível. Para 87: `[1, 3, 7]`.
# dica: `valor // 50` dá as notas de 50 e `valor % 50` dá o que ainda falta entregar. Repita com o 10.

# %% inicial
def troco(valor):
    ...

# %% solucao
def troco(valor):
    notas_50 = valor // 50
    falta = valor % 50
    notas_10 = falta // 10
    moedas = falta % 10
    return [notas_50, notas_10, moedas]

# %% testes
troco(87) == [1, 3, 7]
troco(100) == [2, 0, 0]
troco(9) == [0, 0, 9]
troco(0) == [0, 0, 0]
