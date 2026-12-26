# titulo: O mais comum
# secao: dicts
# nivel: difícil
# enunciado: `mais_comum` devolve o item que mais aparece na lista. No empate, vence o que apareceu primeiro. Lista vazia devolve `None`.
# dica: Conte tudo num dicionário. Depois percorra os pares guardando o campeão, e troque só quando a contagem for maior: assim o primeiro ganha o empate.

# %% inicial
def mais_comum(itens):
    ...

# %% solucao
def mais_comum(itens):
    contagem = {}
    for item in itens:
        contagem[item] = contagem.get(item, 0) + 1
    campeao = None
    maior = 0
    for item, vezes in contagem.items():
        if vezes > maior:
            campeao = item
            maior = vezes
    return campeao

# %% testes
mais_comum(["a", "b", "a", "c"]) == "a"
mais_comum([1, 2, 2, 1]) == 1
mais_comum(["x"]) == "x"
mais_comum([]) == None
