# secao: modulos

# %% pergunta
# id: modulos-diferenca-de-datas
# tipo: aparece
# enunciado: O que aparece ao rodar?
# aula: definicao
# porque: Subtrair datas dá a distância entre elas: do dia 20 ao dia 25 passam 5 dias.
# errada: 6 | Seria contar também o próprio dia 20. A subtração conta quantos dias passaram.
# errada: 5 days, 0:00:00 | É o que apareceria sem o `.days`: o objeto inteiro, não só o número.
# errada: -5 | Seria a conta ao contrário, da data menor menos a maior.
from datetime import date

falta = date(2026, 12, 25) - date(2026, 12, 20)
print(falta.days)

# %% pergunta
# id: modulos-usar-o-import
# tipo: complete
# enunciado: Com este `import`, como calcular a raiz de 16?
# aula: formas
# certa: math.sqrt(16)
# porque: `import math` traz o módulo inteiro. A função fica dentro dele, então o nome vem com `math.` na frente.
# errada: sqrt(16) | Só funcionaria com `from math import sqrt`. Do jeito que está, dá `NameError`.
# errada: math(16) | `math` é o módulo, não uma função. Chamar um módulo lança `TypeError`.
# errada: math.sqrt | Sem parênteses, você mostra a função em vez de usá-la.
import math

print(____)

# %% pergunta
# id: modulos-dumps-ou-loads
# tipo: erro
# enunciado: O objetivo é transformar o dicionário em texto JSON, mas dá `TypeError`. Como corrigir?
# aula: json
# lanca: TypeError
# certa: Trocar `loads` por `dumps`
# porque: `dumps` vai do dado para o texto. O `loads` faz o caminho contrário e por isso esperava receber um texto.
# errada: Trocar `loads` por `load` | O `load` também lê JSON, só que de um arquivo aberto. O caminho continua invertido.
# errada: Trocar por `str(dados)` | Sai um texto, mas com aspas simples. Isso não é JSON válido, e outros programas não leem.
# errada: Tirar o `import json` | Aí o nome `json` nem existiria, e o erro viraria `NameError`.
import json

dados = {"nome": "Ana"}
texto = json.loads(dados)
print(texto)

# %% pergunta
# id: modulos-sortear-nome
# tipo: quando
# enunciado: Você quer sortear um nome da lista `alunos`, sem mudar a lista. O que usar?
# aula: sorteio
# certa: `random.choice(alunos)`
# porque: Devolve um item qualquer e deixa a lista como estava.
# errada: `random.shuffle(alunos)` | Embaralha a própria lista e devolve `None`. Não escolhe ninguém.
# errada: `random.randint(alunos)` | O `randint` sorteia um inteiro entre dois números. Não aceita uma lista.
