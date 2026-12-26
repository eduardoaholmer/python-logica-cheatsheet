# titulo: Tipo de triângulo
# secao: condicionais
# nivel: difícil
# enunciado: `triangulo` recebe três lados. Devolva `"inválido"` se algum lado for maior ou igual à soma dos outros dois. Senão, `"equilátero"` (três iguais), `"isósceles"` (só dois iguais) ou `"escaleno"`.
# dica: Teste o inválido primeiro, com `or`. Depois `a == b == c` pega os três iguais, e só então procure dois iguais.

# %% inicial
def triangulo(a, b, c):
    ...

# %% solucao
def triangulo(a, b, c):
    if a >= b + c or b >= a + c or c >= a + b:
        return "inválido"
    elif a == b == c:
        return "equilátero"
    elif a == b or b == c or a == c:
        return "isósceles"
    return "escaleno"

# %% testes
triangulo(3, 3, 3) == "equilátero"
triangulo(5, 5, 3) == "isósceles"
triangulo(3, 5, 5) == "isósceles"
triangulo(5, 3, 5) == "isósceles"
triangulo(3, 4, 5) == "escaleno"
triangulo(1, 2, 3) == "inválido"
triangulo(1, 1, 5) == "inválido"
