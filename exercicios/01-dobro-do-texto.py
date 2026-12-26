# titulo: Dobro do texto
# secao: variaveis
# nivel: fácil
# enunciado: `dobro` recebe um número escrito como texto, tipo `"21"`, e devolve o dobro como `int`.
# dica: `"21" * 2` dá `"2121"`. Converta com `int()` antes de multiplicar.

# %% inicial
def dobro(texto):
    ...

# %% solucao
def dobro(texto):
    return int(texto) * 2

# %% testes
dobro("21") == 42
dobro("0") == 0
dobro("-5") == -10
