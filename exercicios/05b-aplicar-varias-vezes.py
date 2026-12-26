# titulo: Aplicar várias vezes
# secao: funcoes
# nivel: médio
# enunciado: `aplicar` recebe uma função, um valor e um número de vezes. Ela chama a função repetidamente, passando sempre o último resultado, e devolve o valor final.
# dica: Função também é um valor: dentro de `aplicar`, basta escrever `funcao(valor)`. Guarde o resultado de volta em `valor` a cada volta do loop.

# %% inicial
def aplicar(funcao, valor, vezes):
    ...

# %% solucao
def aplicar(funcao, valor, vezes):
    for _ in range(vezes):
        valor = funcao(valor)
    return valor

# %% testes
aplicar(lambda x: x * 2, 1, 3) == 8
aplicar(lambda x: x + 5, 10, 2) == 20
aplicar(lambda x: x + 1, 7, 0) == 7
