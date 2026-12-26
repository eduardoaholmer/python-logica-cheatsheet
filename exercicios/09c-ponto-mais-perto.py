# titulo: Ponto mais perto
# secao: tuplas
# nivel: difícil
# enunciado: `mais_perto` recebe uma lista de pontos `(x, y)` e devolve o que está mais perto de `(0, 0)`. No empate, vence o primeiro.
# dica: Não precisa de raiz quadrada: quem tem o menor `x ** 2 + y ** 2` está mais perto. `min()` aceita `key`, igual ao `sorted()`.

# %% inicial
def mais_perto(pontos):
    ...

# %% solucao
def mais_perto(pontos):
    return min(pontos, key=lambda ponto: ponto[0] ** 2 + ponto[1] ** 2)

# %% testes
mais_perto([(3, 4), (1, 1), (0, 5)]) == (1, 1)
mais_perto([(-1, 0), (2, 2)]) == (-1, 0)
mais_perto([(0, 2), (2, 0)]) == (0, 2)
