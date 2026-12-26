# titulo: Contar vogais
# secao: strings
# nivel: fácil
# enunciado: `vogais` devolve quantas vogais o texto tem, contando maiúsculas e minúsculas. Não se preocupe com acentos.
# dica: Um `for` percorre o texto letra por letra. `letra in "aeiou"` diz se é vogal. Passe para minúsculas antes.

# %% inicial
def vogais(texto):
    ...

# %% solucao
def vogais(texto):
    total = 0
    for letra in texto.lower():
        if letra in "aeiou":
            total += 1
    return total

# %% testes
vogais("banana") == 3
vogais("Python") == 1
vogais("AEIOU") == 5
vogais("") == 0
