# secao: padroes

# %% pergunta
# id: padroes-hint-nao-converte
# tipo: aparece
# enunciado: O que aparece ao rodar?
# aula: cuidado
# porque: O `int` é só uma anotação. Chegou um texto, e texto vezes 2 repete o texto.
# errada: 10 | O hint não converte. Para virar número, seria preciso um `int(n)` dentro da função.
# errada: Dá erro: TypeError | O Python não confere as anotações ao rodar. E multiplicar texto por inteiro é permitido.
# errada: 5 | O `* 2` age sobre o texto: ele aparece duas vezes, grudado.
def dobro(n: int) -> int:
    return n * 2

print(dobro("5"))

# %% pergunta
# id: padroes-walrus
# tipo: complete
# enunciado: O que falta para guardar o tamanho em `n` e testar ao mesmo tempo?
# aula: definicao
# certa: (n := len(itens)) > 2
# porque: Os parênteses fazem o `:=` guardar o tamanho primeiro. Só depois vem a comparação.
# errada: n := len(itens) > 2 | Sem parênteses, `n` guarda o resultado da comparação. Apareceria `True`, não 3.
# errada: n = len(itens) > 2 | O `=` comum não pode ficar dentro de um `if`. Dá erro de sintaxe.
# errada: n == len(itens) > 2 | O `==` só compara, e `n` ainda não existe. Dá `NameError`.
itens = ["a", "b", "c"]
if ____:
    print(n)

# %% pergunta
# id: padroes-docstring-no-lugar
# tipo: erro
# enunciado: A função tem uma docstring, mas aparece `None`. Como corrigir?
# aula: definicao
# certa: Pôr o texto na primeira linha da função
# porque: Só conta como docstring o texto que vem antes de qualquer outra instrução. Depois disso, é um texto solto que ninguém guarda.
# errada: Trocar as aspas triplas por `#` | Comentário é ignorado pelo Python. Nunca aparece em `__doc__`.
# errada: Pôr o texto acima do `def` | Ali ele não pertence à função.
# errada: Usar `area().__doc__` | Isso chamaria a função, sem os argumentos que ela exige.
def area(base, altura):
    resultado = base * altura
    """Área de um retângulo."""
    return resultado

print(area.__doc__)

# %% pergunta
# id: padroes-explicar-o-porque
# tipo: quando
# enunciado: Uma linha soma 3 horas porque o servidor usa outro fuso. Onde registrar esse motivo?
# aula: comparacao
# certa: Num comentário `#` junto da linha
# porque: O motivo interessa a quem for mexer naquela linha. É para isso que o comentário serve: o porquê.
# errada: Na docstring | Ela é para quem usa a função e não vai ler o corpo.
# errada: Num type hint | Ele só diz o tipo do valor. Não explica decisão nenhuma.
