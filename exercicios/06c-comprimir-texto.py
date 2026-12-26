# titulo: Comprimir texto
# secao: strings
# nivel: difícil
# enunciado: `comprimir` troca cada sequência de letras iguais pela letra e a quantidade: `"aaabb"` vira `"a3b2"`. Se a letra voltar depois, conta de novo: `"aba"` vira `"a1b1a1"`.
# dica: Guarde a letra atual e quantas já viu. Quando a próxima for diferente, escreva as duas no resultado e recomece a contagem. A última sequência só é escrita depois do loop.

# %% inicial
def comprimir(texto):
    ...

# %% solucao
def comprimir(texto):
    if not texto:
        return ""
    resultado = ""
    atual = texto[0]
    vezes = 0
    for letra in texto:
        if letra == atual:
            vezes += 1
        else:
            resultado += f"{atual}{vezes}"
            atual = letra
            vezes = 1
    return resultado + f"{atual}{vezes}"

# %% testes
comprimir("aaabb") == "a3b2"
comprimir("aba") == "a1b1a1"
comprimir("z") == "z1"
comprimir("") == ""
