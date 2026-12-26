# titulo: Função documentada
# secao: padroes
# nivel: fácil
# enunciado: Escreva `area(base: float, altura: float) -> float`, com os type hints e uma docstring. Ela devolve a área do retângulo.
# dica: A docstring é um texto entre aspas triplas, logo na primeira linha dentro da função.

# %% inicial
def area(base, altura):
    ...

# %% solucao
def area(base: float, altura: float) -> float:
    """Área de um retângulo."""
    return base * altura

# %% testes
area(2.0, 3.5) == 7.0
area.__annotations__ == {"base": float, "altura": float, "return": float}
bool(area.__doc__) == True
