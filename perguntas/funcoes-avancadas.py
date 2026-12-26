# secao: funcoes-avancadas

# %% pergunta
# id: avancadas-map-esgotado
# tipo: aparece
# enunciado: O que aparece ao rodar?
# aula: cuidado
# porque: O `map` entrega cada item uma vez só. O primeiro `list()` pegou todos, e não sobrou nada para o segundo.
# errada: [2, 4]\n[2, 4] | Seria assim se `dobros` fosse uma lista. O `map` se esgota depois de percorrido.
# errada: [2, 4]\n[4, 8] | O segundo `list()` não aplica a função de novo sobre os resultados.
# errada: [1, 2]\n[2, 4] | O `map` já entrega os itens transformados desde a primeira vez.
dobros = map(lambda x: x * 2, [1, 2])
print(list(dobros))
print(list(dobros))

# %% pergunta
# id: avancadas-comprehension-com-filtro
# tipo: complete
# enunciado: O que falta para listar, em maiúsculas, só os nomes com mais de 3 letras?
# aula: transformar
# certa: n.upper() for n in nomes if len(n) > 3
# porque: A ordem é: o que eu quero, de onde vem, quais passam. O filtro vai no fim.
# errada: n for n in nomes if len(n) > 3 | Filtra certo, mas não transforma: os nomes sairiam como entraram.
# errada: n.upper() if len(n) > 3 for n in nomes | O filtro está no lugar errado. Antes do `for`, um `if` exige `else`, e dá erro de sintaxe.
# errada: n.upper() for n in nomes | Transforma todos, sem filtrar. `ANA` também apareceria.
nomes = ["Ana", "Bruno", "Carla"]
print([____])

# %% pergunta
# id: avancadas-funcao-com-parenteses
# tipo: erro
# enunciado: Este código lança `TypeError`. Como corrigir?
# aula: definicao
# lanca: TypeError
# certa: Escrever `map(dobro, nums)`
# porque: O `map` precisa da função, para chamá-la com cada item. Com `()`, você a chama antes, sem o argumento que ela exige.
# errada: Escrever `map(dobro(nums), nums)` | Chamaria a função com a lista inteira, e o `map` receberia uma lista no lugar da função.
# errada: Trocar `map` por `filter` | O `filter` também espera uma função. E ele escolhe itens, não transforma.
# errada: Inverter para `map(nums, dobro())` | A ordem é função primeiro, coleção depois. E os parênteses continuariam errados.
def dobro(x):
    return x * 2

nums = [1, 2, 3]
print(list(map(dobro(), nums)))

# %% pergunta
# id: avancadas-algum-tirou-dez
# tipo: quando
# enunciado: Você só precisa saber se algum aluno tirou 10. O que usar?
# aula: perguntar
# certa: `any(n == 10 for n in notas)`
# porque: Responde `True` ou `False` e para no primeiro 10 que encontrar.
# errada: `all(n == 10 for n in notas)` | Isso pergunta se todos tiraram 10.
# errada: `filter(lambda n: n == 10, notas)` | Devolve um iterador com as notas 10, não uma resposta de sim ou não. No `if`, ele conta como verdadeiro até quando está vazio.
