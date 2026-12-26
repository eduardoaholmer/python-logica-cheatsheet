# titulo: Ranking
# secao: funcoes-avancadas
# nivel: difícil
# enunciado: `ranking` recebe uma lista de nomes e uma de notas e devolve os nomes de quem tirou 6 ou mais, da maior nota para a menor.
# dica: `zip` junta os pares, a comprehension filtra e `sorted` aceita `key` e `reverse=True`.

# %% inicial
def ranking(nomes, notas):
    ...

# %% solucao
def ranking(nomes, notas):
    aprovados = [par for par in zip(nomes, notas) if par[1] >= 6]
    ordenados = sorted(aprovados, key=lambda par: par[1], reverse=True)
    return [nome for nome, nota in ordenados]

# %% testes
ranking(["Ana", "Bruno", "Carla"], [7, 5, 9]) == ["Carla", "Ana"]
ranking(["Ana", "Bruno"], [6, 10]) == ["Bruno", "Ana"]
ranking(["Ana"], [3]) == []
