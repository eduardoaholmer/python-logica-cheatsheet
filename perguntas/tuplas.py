# secao: tuplas

# %% pergunta
# id: tuplas-set-sem-repetidos
# tipo: aparece
# enunciado: O que aparece ao rodar?
# aula: definicao
# porque: O `set` guarda cada valor uma vez só: 1, 2 e 3. O tamanho é 3.
# errada: 6 | Seria o tamanho de uma lista. O `set` descarta os repetidos ao ser criado.
# errada: 1 | Conta quantos valores diferentes existem, não quantos aparecem sem repetição.
# errada: {1, 2, 3} | Esse é o conteúdo do `set`. O `len()` devolve a quantidade.
numeros = {1, 2, 2, 3, 3, 3}
print(len(numeros))

# %% pergunta
# id: tuplas-trocar-valores
# tipo: complete
# enunciado: Qual linha troca os valores de `a` e `b`?
# aula: desempacotar
# certa: a, b = b, a
# porque: O lado direito vira a tupla `(2, 1)` antes de qualquer variável mudar. Depois cada nome recebe a sua parte.
# errada: a = b; b = a | Depois de `a = b`, o 1 já se perdeu. Os dois ficariam com 2.
# errada: a, b = a, b | Cada um recebe o próprio valor de volta. Nada muda.
# errada: iguais = (a, b) == (b, a) | O `==` só compara as duas tuplas. Nenhuma variável é trocada.
a = 1
b = 2
____
print(a, b)

# %% pergunta
# id: tuplas-imutavel
# tipo: erro
# enunciado: O código lança `TypeError`. Como mudar o `x` do ponto para 5?
# aula: definicao
# lanca: TypeError
# certa: Criar outra tupla: `ponto = (5, ponto[1])`
# porque: Tupla não muda depois de criada. O nome `ponto` pode receber uma tupla nova.
# errada: Usar `ponto.append(5)` | Tupla não tem `append`. E, se tivesse, o 5 iria para o fim.
# errada: Trocar `=` por `==` | O erro some, mas só porque aí é uma pergunta. O ponto continua `(3, 4)`.
# errada: Usar `ponto.x = 5` | As posições de uma tupla não têm nome. Daria `AttributeError`.
ponto = (3, 4)
ponto[0] = 5
print(ponto)

# %% pergunta
# id: tuplas-qual-colecao
# tipo: quando
# enunciado: Um evento tem 50 mil ingressos vendidos. Na porta, o programa confere se cada código está entre eles. Onde guardar os códigos?
# aula: comparacao
# certa: `set`
# porque: Ele responde "está aqui?" sem percorrer tudo, e ainda impede código repetido. A ordem não importa.
# errada: lista | Funciona, mas a cada pessoa o Python compara código por código, até 50 mil vezes.
# errada: tupla | Procura do mesmo jeito que a lista, uma posição por vez, e não aceitaria vendas novas.
