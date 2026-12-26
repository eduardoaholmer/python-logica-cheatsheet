# secao: variaveis

# %% pergunta
# id: variaveis-copia-do-valor
# tipo: aparece
# enunciado: O que aparece ao rodar?
# aula: atribuicao
# porque: `b` recebeu o 5 naquele momento. Mudar `a` depois não mexe em `b`.
# errada: 8 | `b = a` não cria um vínculo entre os nomes. Ele entrega o valor que `a` tinha na hora.
# errada: a | Sem aspas, `a` é o nome da variável. O Python usa o valor dela, não a letra.
# errada: 13 | Nada foi somado. A última linha de `a` troca o valor, não acrescenta.
a = 5
b = a
a = 8
print(b)

# %% pergunta
# id: variaveis-converter-antes
# tipo: complete
# enunciado: A idade veio do `input()`. Qual linha calcula a idade no próximo aniversário?
# aula: cuidado
# certa: proxima = int(idade) + 1
# porque: `int(idade)` transforma o texto em número, e só então o `+ 1` vira uma soma.
# errada: proxima = idade + 1 | `idade` ainda é texto. Somar texto com número lança `TypeError`.
# errada: proxima = idade + "1" | Entre dois textos, o `+` cola. Daria 221.
# errada: proxima = int(idade + 1) | A soma dentro dos parênteses roda antes do `int()`, então o `TypeError` acontece do mesmo jeito.
idade = "22"
____
print(proxima)

# %% pergunta
# id: variaveis-int-com-decimal
# tipo: erro
# enunciado: Este código lança `ValueError`. Qual é a correção?
# aula: cuidado
# lanca: ValueError
# certa: Trocar `int` por `float`
# porque: O texto tem casa decimal, e `int()` só aceita texto de número inteiro. `float("3.90")` funciona.
# errada: Tirar o `int()` | O erro some, mas o resultado fica errado: texto vezes 2 repete o texto, `3.903.90`.
# errada: Trocar `int` por `round` | `round()` arredonda números. Com texto, lança `TypeError`.
# errada: Trocar `* 2` por `+ preco` | O problema acontece antes da conta, na hora de converter.
preco = "3.90"
total = int(preco) * 2
print(total)

# %% pergunta
# id: variaveis-tipo-do-cep
# tipo: quando
# enunciado: Você vai guardar o CEP 01310-100. Qual tipo usar?
# aula: escolher
# certa: `str`
# porque: Ninguém faz conta com CEP, e texto preserva o zero da frente e o traço.
# errada: `int` | Número inteiro não guarda zero à esquerda nem traço. O 01310 viraria 1310.
# errada: `float` | É para medidas com casa decimal. O zero da frente também se perderia.
