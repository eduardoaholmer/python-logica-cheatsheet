# secao: classes

# %% pergunta
# id: classes-objetos-independentes
# tipo: aparece
# enunciado: O que aparece ao rodar?
# aula: definicao
# porque: Cada objeto tem o próprio `total`. `a` somou duas vezes e `b`, uma.
# errada: 3 3 | Seria assim se os dois dividissem o mesmo contador. O `__init__` cria um `total` para cada um.
# errada: 2 2 | `b` só chamou `somar()` uma vez. O que `a` faz não chega nele.
# errada: 0 0 | O `self.total += 1` muda o objeto de verdade, e o valor continua lá depois da chamada.
class Contador:
    def __init__(self):
        self.total = 0

    def somar(self):
        self.total += 1

a = Contador()
b = Contador()
a.somar()
a.somar()
b.somar()
print(a.total, b.total)

# %% pergunta
# id: classes-guardar-no-objeto
# tipo: complete
# enunciado: Qual linha guarda o título dentro do livro?
# aula: self
# certa: self.titulo = titulo
# porque: O `self.` põe o valor no objeto, e ele continua lá depois que o `__init__` termina.
# errada: titulo = titulo | Cria uma variável local, que some no fim do `__init__`. O livro fica sem título.
# errada: titulo = self.titulo | Está invertido: tenta ler um atributo que ainda não existe.
# errada: return titulo | O `__init__` não pode devolver valor. Dá `TypeError`.
class Livro:
    def __init__(self, titulo):
        ____

livro = Livro("Duna")
print(livro.titulo)

# %% pergunta
# id: classes-metodo-sem-self
# tipo: erro
# enunciado: O Python reclama que `latir` recebeu 1 argumento e não esperava nenhum. Como corrigir?
# aula: self
# lanca: TypeError
# certa: Escrever `def latir(self):`
# porque: Em `rex.latir()`, o Python passa o próprio `rex` como primeiro argumento. O método precisa de um parâmetro para recebê-lo.
# errada: Chamar `rex.latir(rex)` | Aí iriam dois argumentos: o que o Python já passa e o seu.
# errada: Criar um `__init__` na classe | Ele é opcional. A classe funciona sem, e o erro está no método.
# errada: Chamar `rex.latir` sem parênteses | O erro some porque o método nem roda. Nada apareceria.
class Cachorro:
    def latir():
        print("Au!")

rex = Cachorro()
rex.latir()

# %% pergunta
# id: classes-so-guardar-dados
# tipo: quando
# enunciado: Um produto tem nome, preço e estoque, e não tem nenhuma regra própria. O que descreve isso com menos código?
# aula: comparacao
# certa: Uma `@dataclass`
# porque: Você lista os campos, e ela escreve o `__init__`, a comparação e o texto de exibição.
# errada: Uma classe comum | Funciona, mas você escreveria à mão tudo que a `@dataclass` já faz.
# errada: Uma lista `["Café", 18.5, 3]` | É curta, mas ninguém sabe o que é a posição 2 sem procurar.
