# titulo: Tem em estoque?
# secao: dicts
# nivel: fácil
# enunciado: `tem` recebe o estoque `{produto: quantidade}` e um produto. Devolva `True` se houver pelo menos uma unidade. Produto que não está no dicionário conta como 0.
# dica: `estoque.get(produto, 0)` devolve a quantidade ou 0. Falta só comparar.

# %% inicial
def tem(estoque, produto):
    ...

# %% solucao
def tem(estoque, produto):
    return estoque.get(produto, 0) > 0

# %% testes
tem({"café": 3}, "café") == True
tem({"café": 0}, "café") == False
tem({"café": 3}, "chá") == False
