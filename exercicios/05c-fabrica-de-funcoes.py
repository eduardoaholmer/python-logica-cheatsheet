# titulo: Fábrica de funções
# secao: funcoes
# nivel: difícil
# enunciado: `multiplicador` recebe um número e devolve uma função. Essa função recebe outro número e devolve os dois multiplicados. Assim, `triplo = multiplicador(3)` e `triplo(5)` dá 15.
# dica: Defina uma função dentro da outra e devolva o nome dela, sem parênteses. A de dentro enxerga o parâmetro da de fora.

# %% inicial
def multiplicador(n):
    ...

# %% solucao
def multiplicador(n):
    def multiplicar(x):
        return x * n
    return multiplicar

# %% testes
multiplicador(3)(5) == 15
multiplicador(2)(10) == 20
[f(10) for f in [multiplicador(2), multiplicador(3)]] == [20, 30]
