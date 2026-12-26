# titulo: Palíndromo
# secao: strings
# nivel: médio
# enunciado: `palindromo` diz se o texto é igual de trás para frente, ignorando espaços e maiúsculas.
# dica: Limpe com `.lower()` e `.replace()`. A fatia `[::-1]` inverte.

# %% inicial
def palindromo(texto):
    ...

# %% solucao
def palindromo(texto):
    limpo = texto.lower().replace(" ", "")
    return limpo == limpo[::-1]

# %% testes
palindromo("arara") == True
palindromo("A base do teto desaba") == True
palindromo("python") == False
