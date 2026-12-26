# secao: loops

# %% pergunta
# id: loops-break-continue
# tipo: aparece
# enunciado: O que aparece ao rodar?
# aula: parar
# porque: No 3, o `continue` pula o `print` e o loop segue. No 5, o `break` encerra tudo antes de imprimir.
# errada: 1\n2 | Isso seria um `break` no 3. O `continue` pula só aquela volta, então o 4 ainda aparece.
# errada: 1\n2\n4\n5 | O `break` vem antes do `print`. Quando `n` vale 5, o loop acaba sem imprimir.
# errada: 1\n2\n3\n4 | No 3, o `continue` volta para o início do loop e o `print` daquela volta não roda.
for n in range(1, 6):
    if n == 3:
        continue
    if n == 5:
        break
    print(n)

# %% pergunta
# id: loops-acumulador
# tipo: complete
# enunciado: Qual linha completa o código para ele mostrar a soma das notas?
# aula: acumulador
# certa: total = 0
# porque: O acumulador começa em 0, uma vez só, antes do loop. A cada volta ele recebe mais uma nota.
# errada: total = notas[0] | A primeira nota entraria duas vezes: uma aqui e outra na primeira volta. Daria 31.
# errada: total = "" | Isso é um texto vazio. O Python não soma texto com número e lança `TypeError`.
# errada: total = notas | Aí `total` seria a própria lista, e somar um número a uma lista lança `TypeError`.
notas = [7, 9, 8]
____
for nota in notas:
    total += nota
print(total)

# %% pergunta
# id: loops-while-infinito
# tipo: erro
# enunciado: Este código imprime 3 sem parar e nunca chega no `Fim!`. O que falta nele?
# aula: cuidado
# lanca: SaidaLonga
# certa: Diminuir `n` dentro do loop
# porque: Nada muda o `n`, então `n > 0` é sempre `True`. Com `n -= 1` depois do `print`, ele mostra 3, 2, 1 e sai.
# errada: Trocar a condição por `n < 0` | Com `n` valendo 3, a condição já começaria em `False` e o bloco não rodaria nenhuma vez.
# errada: Pôr um `break` depois do `print(n)` | O loop acabaria, mas logo na primeira volta: só o 3 apareceria.
# errada: Pôr o `print("Fim!")` dentro do loop | O loop continuaria infinito, agora repetindo o 3 e o `Fim!`.
n = 3
while n > 0:
    print(n)
print("Fim!")

# %% pergunta
# id: loops-for-ou-while
# tipo: quando
# enunciado: Um programa pede a senha de novo até a pessoa acertar. Qual estrutura combina melhor?
# aula: comparacao
# certa: `while`
# porque: Não dá para saber quantas tentativas serão. O que você sabe é a hora de parar: quando a senha bater.
# errada: `for` com `range(10)` | Pararia na décima tentativa, mesmo com a senha errada. Serve quando existe um limite de tentativas.
# errada: `if` | O `if` confere uma vez só. Quem erra não ganha outra chance.
