# titulo: Hipotenusa
# secao: modulos
# nivel: fácil
# enunciado: `hipotenusa` recebe os dois lados menores de um triângulo retângulo e devolve o maior: a raiz quadrada de a² + b².
# dica: `math.sqrt()` calcula a raiz. Não esqueça do `math.` na frente.

# %% inicial
import math

def hipotenusa(a, b):
    ...

# %% solucao
import math

def hipotenusa(a, b):
    return math.sqrt(a ** 2 + b ** 2)

# %% testes
hipotenusa(3, 4) == 5.0
hipotenusa(5, 12) == 13.0
hipotenusa(8, 15) == 17.0
