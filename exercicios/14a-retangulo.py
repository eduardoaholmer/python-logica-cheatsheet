# titulo: Retângulo
# secao: classes
# nivel: fácil
# enunciado: Crie a classe `Retangulo`, que recebe `base` e `altura`. O método `area()` devolve a área e `quadrado()` diz se os lados são iguais.
# dica: No `__init__`, guarde os dois com `self.`. Nos métodos, leia de volta com `self.base` e `self.altura`.

# %% inicial
class Retangulo:
    def __init__(self, base, altura):
        ...

    def area(self):
        ...

    def quadrado(self):
        ...

# %% solucao
class Retangulo:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura

    def quadrado(self):
        return self.base == self.altura

# %% testes
Retangulo(3, 4).area() == 12
Retangulo(5, 5).quadrado() == True
Retangulo(3, 4).quadrado() == False
Retangulo(2, 7).altura == 7
