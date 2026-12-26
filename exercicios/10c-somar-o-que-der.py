# titulo: Somar o que der
# secao: erros
# nivel: difícil
# enunciado: `somar_validos` recebe uma lista de textos e soma os que são números inteiros, ignorando os outros. Se nenhum servir, lança `ValueError`.
# dica: O `try` fica dentro do `for`: assim um texto ruim não interrompe os outros. Conte quantos deram certo para saber se lança o erro no final.

# %% inicial
def somar_validos(textos):
    ...

# %% solucao
def somar_validos(textos):
    total = 0
    validos = 0
    for texto in textos:
        try:
            total += int(texto)
        except ValueError:
            continue
        validos += 1
    if validos == 0:
        raise ValueError("nenhum número válido")
    return total

# %% testes
somar_validos(["10", "abc", "5"]) == 15
somar_validos(["-3", "2.5", "3"]) == 0
erro_de(somar_validos, ["x", "y"]) == "ValueError"
erro_de(somar_validos, []) == "ValueError"
