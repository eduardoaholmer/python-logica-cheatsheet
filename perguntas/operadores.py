# secao: operadores

# %% pergunta
# id: operadores-divisao-e-resto
# tipo: aparece
# enunciado: São 20 fotos em páginas de 6. O que aparece ao rodar?
# aula: resto
# porque: O 6 cabe 3 vezes inteiras no 20, que dá 18. Sobram 2.
# errada: 2 3 | A ordem está trocada: o `//` vem primeiro e diz quantas vezes cabe.
# errada: 3.33 2 | Quem devolve casa decimal é o `/`. O `//` descarta essa parte.
# errada: 4 2 | O `//` não arredonda para cima. A quarta página não ficaria cheia.
print(20 // 6, 20 % 6)

# %% pergunta
# id: operadores-numero-par
# tipo: complete
# enunciado: Qual condição faz o código mostrar só os números pares?
# aula: resto
# certa: n % 2 == 0
# porque: Par é quem divide por 2 sem sobrar nada, ou seja, com resto 0.
# errada: n % 2 | O resto do 7 é 1, que conta como verdadeiro. Mostraria justamente os ímpares.
# errada: n / 2 | A metade do 7 é 3.5, que também conta como verdadeiro. Mostraria todos.
# errada: n // 2 == 0 | Isso pergunta se o 2 cabe zero vezes no número. Só valeria para 0 e 1.
for n in [7, 8, 10]:
    if ____:
        print(n)

# %% pergunta
# id: operadores-or-incompleto
# tipo: erro
# enunciado: É terça, mas o código mostra `fim de semana`. Por quê?
# aula: cuidado
# certa: `"domingo"` sozinho conta como verdadeiro
# porque: O `or` recebe duas perguntas separadas, e a segunda é só um texto não vazio. O certo é `dia == "sábado" or dia == "domingo"`.
# errada: O `or` deveria ser `and` | Nenhum dia é sábado e domingo ao mesmo tempo. Trocar o operador não conserta a pergunta.
# errada: O `==` deveria ser `=` | O `=` guarda um valor, não compara. Dentro do `if`, daria erro de sintaxe.
# errada: Falta um `else` | O `else` cuida do caso falso, mas aqui a condição nunca é falsa.
dia = "terça"
if dia == "sábado" or "domingo":
    print("fim de semana")

# %% pergunta
# id: operadores-duas-exigencias
# tipo: quando
# enunciado: O brinquedo aceita quem tem 12 anos ou mais e pelo menos 1,40 m. Qual condição libera a entrada?
# aula: comparacao
# certa: `idade >= 12 and altura >= 1.40`
# porque: As duas exigências precisam valer juntas, então é `and`. O `>=` inclui quem está bem no limite.
# errada: `idade >= 12 or altura >= 1.40` | Com `or`, bastaria cumprir uma: uma criança alta de 9 anos entraria.
# errada: `idade > 12 and altura > 1.40` | O `>` barra quem tem exatamente 12 anos ou exatamente 1,40 m.
