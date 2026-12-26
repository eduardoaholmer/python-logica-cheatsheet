# secao: dicts

# %% pergunta
# id: dicts-chave-repetida
# tipo: aparece
# enunciado: O que aparece ao rodar?
# aula: definicao
# porque: `"a"` já existia, então o valor foi trocado por 5. `"c"` é nova e aumenta o total para 3.
# errada: 4 5 | Gravar em `"a"` de novo não cria outro par. Cada chave aparece uma vez só.
# errada: 3 1 | O valor antigo não é protegido: gravar na mesma chave troca o que estava lá.
# errada: 2 5 | A chave `"c"` não existia, e o `=` a criou.
d = {"a": 1, "b": 2}
d["a"] = 5
d["c"] = 3
print(len(d), d["a"])

# %% pergunta
# id: dicts-contar-votos
# tipo: complete
# enunciado: Qual linha conta quantas vezes cada voto aparece?
# aula: cuidado
# certa: contagem[voto] = contagem.get(voto, 0) + 1
# porque: Na primeira vez o `.get()` devolve 0, e a conta começa em 1. Depois, soma sobre o que já está lá.
# errada: contagem[voto] += 1 | Na primeira vez a chave ainda não existe, e ler o valor lança `KeyError`.
# errada: contagem[voto] = 1 | Grava 1 toda vez, em vez de somar. O `sim` ficaria com 1.
# errada: contagem.get(voto, 0) + 1 | A conta é feita e jogada fora: nada foi guardado no dicionário.
votos = ["sim", "não", "sim"]
contagem = {}
for voto in votos:
    ____
print(contagem)

# %% pergunta
# id: dicts-chave-ausente
# tipo: erro
# enunciado: Produto sem preço deveria valer 0, mas o código lança `KeyError`. Como corrigir?
# aula: buscar
# lanca: KeyError
# certa: Usar `precos.get("suco", 0)`
# porque: O `.get()` devolve o segundo valor quando a chave não existe, em vez de lançar erro.
# errada: Usar `precos["suco", 0]` | Dentro dos colchetes, isso é uma chave só, a tupla `("suco", 0)`. Daria `KeyError` também.
# errada: Usar `precos.suco` | Dicionário não abre as chaves com ponto. Daria `AttributeError`.
# errada: Usar `precos.find("suco")` | O `find` é dos textos. Dicionário não tem esse método.
precos = {"café": 10, "pão": 1}
print(precos["suco"])

# %% pergunta
# id: dicts-buscar-por-nome
# tipo: quando
# enunciado: Um programa busca o telefone de alguém pelo nome, muitas vezes. Onde guardar os contatos?
# aula: paralelas
# certa: Num dicionário `{nome: telefone}`
# porque: O nome leva direto ao telefone, sem percorrer nada, e os dois nunca se separam.
# errada: Numa lista de nomes e outra de telefones | Funciona até alguém ordenar ou apagar em uma só. Aí os telefones trocam de dono.
# errada: Num `set` de nomes | O `set` diz se o nome existe, mas não guarda o telefone junto.
