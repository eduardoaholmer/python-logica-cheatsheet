# secao: condicionais

# %% pergunta
# id: condicionais-dois-ifs
# tipo: aparece
# enunciado: O que aparece ao rodar?
# aula: separados
# porque: São duas decisões. O primeiro `if` mostra bronze; o segundo é outra pergunta, também verdadeira, e mostra prata.
# errada: bronze | Isso aconteceria se o segundo `if` fosse um `elif`. Como é um `if` novo, ele também é testado.
# errada: prata | O Python não procura a melhor opção. O primeiro `if` é verdadeiro, então o bloco dele roda.
# errada: bronze\nprata\nnada | O `else` pertence ao segundo `if`, que deu verdadeiro. Por isso ele não roda.
pontos = 85

if pontos > 50:
    print("bronze")
if pontos > 80:
    print("prata")
else:
    print("nada")

# %% pergunta
# id: condicionais-ternario
# tipo: complete
# enunciado: O que falta para mostrar a faixa certa de quem tem 15 anos?
# aula: comparacao
# certa: "adulto" if idade >= 18 else "menor"
# porque: No ternário, o valor do caso verdadeiro vem antes do `if`, e o `else` é obrigatório.
# errada: "menor" if idade >= 18 else "adulto" | Os valores estão trocados: o primeiro é o do caso verdadeiro.
# errada: if idade >= 18: "adulto" else: "menor" | Essa é a forma do bloco. Depois de um `=` o Python espera um valor e dá erro de sintaxe.
# errada: "adulto" if idade >= 18 | Falta o `else`. Sem ele, `faixa` ficaria sem valor no caso falso, e o Python não aceita.
idade = 15
faixa = ____
print(faixa)

# %% pergunta
# id: condicionais-ordem-errada
# tipo: erro
# enunciado: Compras acima de 200 deveriam ter frete 0, mas esta de 250 paga 10. Como corrigir?
# aula: cuidado
# certa: Testar `total > 200` antes de `total > 50`
# porque: 250 também é maior que 50, então o primeiro bloco vence e o `elif` nem é lido. A condição mais exigente vem primeiro.
# errada: Trocar `>` por `>=` | Só mudaria os valores exatos, 50 e 200. O 250 continuaria parando na primeira pergunta.
# errada: Trocar o `elif` por `else` | O `else` não aceita condição. Daria erro de sintaxe.
# errada: Tirar o `else` | O 250 nem chega no `else`, então nada mudaria para ele.
total = 250

if total > 50:
    frete = 10
elif total > 200:
    frete = 0
else:
    frete = 20

print(frete)

# %% pergunta
# id: condicionais-menu-de-opcoes
# tipo: quando
# enunciado: Um menu compara o mesmo texto digitado com oito opções fixas. O que deixa o código mais claro?
# aula: comparacao
# certa: `match / case`
# porque: É um valor só contra várias opções fixas. O texto aparece uma vez, no `match`, e cada `case` mostra só a opção.
# errada: Ternário | Serve para escolher entre dois valores. Com oito, viraria uma linha ilegível.
# errada: Oito `if` separados | O Python testaria todos, mesmo depois de achar a opção certa, e a variável se repetiria oito vezes.
