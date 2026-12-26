# titulo: Números primos
# secao: loops
# nivel: difícil
# enunciado: `primos` devolve a lista dos números primos de 2 até `n`, com o próprio `n` incluído. Primo só divide por 1 e por ele mesmo.
# dica: Use um loop dentro do outro: o de fora escolhe o número, o de dentro procura um divisor de 2 até ele. Achou um, `break`: aquele não é primo.

# %% inicial
def primos(n):
    encontrados = []
    ...
    return encontrados

# %% solucao
def primos(n):
    encontrados = []
    for numero in range(2, n + 1):
        eh_primo = True
        for divisor in range(2, numero):
            if numero % divisor == 0:
                eh_primo = False
                break
        if eh_primo:
            encontrados.append(numero)
    return encontrados

# %% testes
primos(10) == [2, 3, 5, 7]
primos(11) == [2, 3, 5, 7, 11]
primos(2) == [2]
primos(1) == []
len(primos(100)) == 25
