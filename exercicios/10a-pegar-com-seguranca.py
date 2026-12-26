# titulo: Pegar com segurança
# secao: erros
# nivel: fácil
# enunciado: `pegar` devolve o item da lista naquele índice. Se o índice não existir, devolve `None` em vez de quebrar.
# dica: Ponha `return lista[indice]` no `try` e capture `IndexError`.

# %% inicial
def pegar(lista, indice):
    ...

# %% solucao
def pegar(lista, indice):
    try:
        return lista[indice]
    except IndexError:
        return None

# %% testes
pegar(["a", "b"], 1) == "b"
pegar(["a", "b"], 5) == None
pegar([], 0) == None
