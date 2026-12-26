# titulo: Quase iguais
# secao: pegadinhas
# nivel: fácil
# enunciado: `mesmo_preco` diz se dois preços são iguais, mas hoje erra com `0.1 + 0.2` e `0.3`. Conserte.
# dica: `float` guarda uma aproximação, então `==` falha por uma diferença minúscula. `math.isclose(a, b)` aceita essa diferença.

# %% inicial
import math

def mesmo_preco(a, b):
    return a == b

# %% solucao
import math

def mesmo_preco(a, b):
    return math.isclose(a, b)

# %% testes
mesmo_preco(0.1 + 0.2, 0.3) == True
mesmo_preco(10.0, 10.0) == True
mesmo_preco(10.0, 10.01) == False
