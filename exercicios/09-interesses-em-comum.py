# titulo: Interesses em comum
# secao: tuplas
# nivel: fácil
# enunciado: `em_comum` recebe duas listas e devolve uma lista, em ordem alfabética, com o que aparece nas duas.
# dica: Transforme em `set` e use `&`. Depois `sorted()` devolve uma lista em ordem.

# %% inicial
def em_comum(a, b):
    ...

# %% solucao
def em_comum(a, b):
    return sorted(set(a) & set(b))

# %% testes
em_comum(["jazz", "café"], ["café", "praia"]) == ["café"]
em_comum(["c", "a", "b"], ["b", "c", "c"]) == ["b", "c"]
em_comum(["a"], ["b"]) == []
