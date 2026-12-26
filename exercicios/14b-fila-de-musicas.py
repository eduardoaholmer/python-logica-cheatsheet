# titulo: Fila de músicas
# secao: classes
# nivel: médio
# enunciado: Crie a classe `Fila`. `adicionar(musica)` põe no fim e devolve quantas estão na fila. `tocar()` tira e devolve a primeira, ou `None` se a fila estiver vazia.
# dica: Crie `self.musicas = []` no `__init__`, não fora dele. `self.musicas.pop(0)` tira e devolve a primeira.

# %% inicial
class Fila:
    def __init__(self):
        ...

    def adicionar(self, musica):
        ...

    def tocar(self):
        ...

# %% solucao
class Fila:
    def __init__(self):
        self.musicas = []

    def adicionar(self, musica):
        self.musicas.append(musica)
        return len(self.musicas)

    def tocar(self):
        if not self.musicas:
            return None
        return self.musicas.pop(0)

# %% testes
[(f := Fila()).adicionar("A"), f.adicionar("B")] == [1, 2]
[(f := Fila()).adicionar("A"), f.adicionar("B"), f.tocar(), f.tocar(), f.tocar()] == [1, 2, "A", "B", None]
[Fila().adicionar("A"), Fila().adicionar("B")] == [1, 1]
