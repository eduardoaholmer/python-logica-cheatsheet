# secao: pegadinhas

# %% pergunta
# id: pegadinhas-funcao-muda-a-lista
# tipo: aparece
# enunciado: O que aparece ao rodar?
# aula: funcao
# porque: `lista` e `nums` apontam para a mesma lista. O `clear()` esvazia o objeto, e os dois nomes veem isso.
# errada: [1, 2] | Seria assim se a função recebesse uma cópia. Ela recebe a própria lista.
# errada: None | A função devolve `None`, mas esse resultado não foi guardado em `nums`.
def limpar(lista):
    lista.clear()

nums = [1, 2]
limpar(nums)
print(nums)

# %% pergunta
# id: pegadinhas-copiar-lista
# tipo: complete
# enunciado: Qual linha faz `b` ser uma lista separada, para `a` não mudar?
# aula: definicao
# certa: b = a.copy()
# porque: O `.copy()` cria outra lista com os mesmos itens. O `append` em `b` não chega em `a`.
# errada: b = a | Os dois nomes passam a apontar para a mesma lista, e o 3 aparece em `a` também.
# errada: b = (a) | Parênteses em volta não criam nada. É o mesmo que `b = a`.
# errada: b == a.copy() | O `==` compara em vez de guardar, e `b` ainda não existe. Dá `NameError`.
a = [1, 2]
____
b.append(3)
print(a)

# %% pergunta
# id: pegadinhas-padrao-mutavel
# tipo: erro
# enunciado: A segunda chamada deveria mostrar `['b']`, mas mostra `['a', 'b']`. Como corrigir?
# aula: definicao
# certa: Usar `lista=None` e criar a lista dentro da função
# porque: O valor padrão é criado uma vez só, no `def`. Criando dentro da função, cada chamada ganha uma lista nova.
# errada: Trocar `lista=[]` por `lista=list()` | O `list()` também roda uma vez só, no `def`. O problema continua igual.
# errada: Devolver `lista.copy()` | Quem chamou recebe uma cópia, mas a lista padrão continua acumulando.
# errada: Chamar `lista.clear()` depois do `append` | Esvaziaria a lista antes de devolver. As duas chamadas mostrariam `[]`.
def adicionar(item, lista=[]):
    lista.append(item)
    return lista

print(adicionar("a"))
print(adicionar("b"))

# %% pergunta
# id: pegadinhas-comparar-com-none
# tipo: quando
# enunciado: `desconto` pode ser `None` (não informado) ou um número, inclusive 0. Como testar se ele não foi informado?
# aula: comparacao
# certa: `if desconto is None`
# porque: Só existe um `None`, e o `is` pergunta exatamente se é ele. O 0 continua sendo um desconto válido.
# errada: `if not desconto` | O 0 também conta como falso. Um desconto zero seria tratado como não informado.
# errada: `if desconto == "None"` | Isso compara com um texto de quatro letras, não com o valor `None`.
