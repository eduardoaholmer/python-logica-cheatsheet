# titulo: Ano bissexto
# secao: operadores
# nivel: médio
# enunciado: `bissexto` devolve `True` se o ano for divisível por 4 e não por 100. Exceção: divisível por 400 sempre é.
# dica: O resto da divisão é `%`. Junte as três perguntas com `and` e `or`.

# %% inicial
def bissexto(ano):
    ...

# %% solucao
def bissexto(ano):
    return (ano % 4 == 0 and ano % 100 != 0) or ano % 400 == 0

# %% testes
bissexto(2024) == True
bissexto(2023) == False
bissexto(1900) == False
bissexto(2000) == True
