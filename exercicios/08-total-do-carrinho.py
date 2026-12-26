# titulo: Total do carrinho
# secao: dicts
# nivel: médio
# enunciado: `total` recebe `{produto: quantidade}` e `{produto: preço}` e devolve o valor da compra. Produto sem preço é ignorado.
# dica: Percorra o carrinho com `.items()` e busque o preço com `.get(produto, 0)`.

# %% inicial
def total(carrinho, precos):
    ...

# %% solucao
def total(carrinho, precos):
    soma = 0
    for produto, quantidade in carrinho.items():
        soma += quantidade * precos.get(produto, 0)
    return soma

# %% testes
total({"café": 2, "pão": 3}, {"café": 10, "pão": 1}) == 23
total({"café": 1, "bolo": 1}, {"café": 10}) == 10
total({}, {"café": 10}) == 0
