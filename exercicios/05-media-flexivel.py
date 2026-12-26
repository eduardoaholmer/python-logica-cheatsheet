# titulo: Média flexível
# secao: funcoes
# nivel: fácil
# enunciado: `media` aceita quantas notas vierem e devolve a média. Sem nenhuma nota, devolve `0`.
# dica: `*notas` junta tudo numa tupla. Tupla vazia conta como falso no `if`.

# %% inicial
def media(*notas):
    ...

# %% solucao
def media(*notas):
    if not notas:
        return 0
    return sum(notas) / len(notas)

# %% testes
media(8, 6) == 7.0
media(10) == 10.0
media(1, 2, 3, 4) == 2.5
media() == 0
