# titulo: Soma dos pares
# secao: loops
# nivel: fácil
# enunciado: `soma_dos_pares` soma todos os números pares de 1 até `n`, com o próprio `n` incluído. Para 6, a conta é 2 + 4 + 6.
# dica: O fim do `range` fica de fora, então ele precisa ir até `n + 1`. Par é quem tem `% 2 == 0`.

# %% inicial
def soma_dos_pares(n):
    total = 0
    ...
    return total

# %% solucao
def soma_dos_pares(n):
    total = 0
    for i in range(1, n + 1):
        if i % 2 == 0:
            total += i
    return total

# %% testes
soma_dos_pares(6) == 12
soma_dos_pares(7) == 12
soma_dos_pares(100) == 2550
soma_dos_pares(1) == 0
