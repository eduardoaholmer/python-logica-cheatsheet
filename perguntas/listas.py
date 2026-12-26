# secao: listas

# %% pergunta
# id: listas-indice-negativo
# tipo: aparece
# enunciado: O que aparece ao rodar?
# aula: definicao
# porque: Com o 50 no fim, a lista tem 5 itens. `-1` é o 50, então `-2` é o 40.
# errada: 30 5 | Seria o `-2` antes do `append`. O 50 entrou no fim e empurrou a contagem.
# errada: 40 4 | O `append` aumentou a lista: agora são 5 itens.
# errada: 50 5 | O último item é o `-1`. O `-2` é o penúltimo.
t = [10, 20, 30, 40]
t.append(50)
print(t[-2], len(t))

# %% pergunta
# id: listas-ordenar-no-lugar
# tipo: complete
# enunciado: Qual linha deixa a lista `nums` em ordem?
# aula: lugar
# certa: nums.sort()
# porque: `.sort()` ordena a própria lista. Não é preciso guardar nada.
# errada: nums = nums.sort() | `.sort()` devolve `None`. Com o `=`, a lista seria trocada por `None`.
# errada: outra = sorted(nums) | `sorted()` devolve uma lista nova e ordenada, mas `nums` continua como estava.
# errada: nums.sorted() | `sorted` é uma função, não um método da lista. Dá `AttributeError`.
nums = [3, 1, 2]
____
print(nums)

# %% pergunta
# id: listas-ultimo-item
# tipo: erro
# enunciado: A ideia era mostrar o último nome, mas dá `IndexError`. Como corrigir?
# aula: definicao
# lanca: IndexError
# certa: Usar `nomes[-1]`
# porque: São 3 nomes, nos índices 0, 1 e 2. O índice 3 não existe. `-1` é sempre o último, em qualquer tamanho.
# errada: Usar `nomes[len(nomes) + 1]` | Iria ainda mais longe, para o índice 4.
# errada: Usar `nomes[0]` | O erro some, mas esse é o primeiro nome.
# errada: Usar `nomes.last()` | Esse método não existe em Python. Daria `AttributeError`.
nomes = ["Ana", "Bruno", "Carla"]
print(nomes[len(nomes)])

# %% pergunta
# id: listas-append-ou-extend
# tipo: quando
# enunciado: `carrinho` e `novos` são listas. Você quer pôr cada item de `novos` no fim de `carrinho`. O que usar?
# aula: juntar
# certa: `carrinho.extend(novos)`
# porque: O `extend` percorre a outra lista e acrescenta item por item.
# errada: `carrinho.append(novos)` | O `append` põe um item só. A lista inteira entraria como um único item.
# errada: `carrinho.insert(0, novos)` | Também põe a lista inteira como um item, e no começo.
