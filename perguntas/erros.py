# secao: erros

# %% pergunta
# id: erros-ordem-dos-blocos
# tipo: aparece
# enunciado: O que aparece ao rodar?
# aula: fluxo
# porque: `A` aparece, o `int("x")` falha e o `B` é pulado. O `except` mostra `C` e o `finally` roda sempre.
# errada: A\nB\nC\nD | A linha que falha interrompe o `try`. O que vem depois dela, ali dentro, não roda.
# errada: C\nD | O que rodou antes da falha não é desfeito: o `A` já apareceu.
# errada: A\nC | O `finally` roda com erro ou sem erro.
try:
    print("A")
    int("x")
    print("B")
except ValueError:
    print("C")
finally:
    print("D")

# %% pergunta
# id: erros-qual-excecao
# tipo: complete
# enunciado: Qual erro capturar para mostrar o aviso?
# aula: ler
# certa: ValueError
# porque: O tipo está certo, já que `int()` aceita texto. O problema é o valor: `"dez"` não representa um número.
# errada: TypeError | Seria passar um tipo que o `int()` não aceita, como uma lista. Aqui o erro escaparia.
# errada: NameError | É o erro de usar um nome que não existe. Aqui todos existem.
# errada: KeyError | É o erro de chave ausente num dicionário. O `except` não pegaria este.
try:
    idade = int("dez")
except ____:
    print("Digite um número.")

# %% pergunta
# id: erros-except-generico
# tipo: erro
# enunciado: A soma deveria dar 15, mas aparece 0. O que está escondendo o problema?
# aula: cuidado
# certa: O `except Exception` captura até o erro de digitação em `iten`
# porque: `iten` não existe e lança `NameError`. O `except` genérico engole o erro e devolve 0, como se fosse a resposta.
# errada: O `sum()` não funciona com listas | Funciona, sim. O problema é o nome escrito dentro dele.
# errada: O `return 0` deveria estar num `finally` | O `finally` roda sempre. A função passaria a devolver 0 em todos os casos.
# errada: Falta um `else` depois do `except` | O `else` só roda quando não há erro, então não mudaria nada aqui.
def somar(itens):
    try:
        return sum(iten)
    except Exception:
        return 0

print(somar([5, 10]))

# %% pergunta
# id: erros-quando-lancar
# tipo: quando
# enunciado: A função `sacar` recebeu um valor maior que o saldo. Como ela deve avisar quem chamou?
# aula: avisar
# certa: `raise ValueError("Saldo insuficiente")`
# porque: A função para ali, e quem chamou é obrigado a decidir o que fazer. O erro não passa em silêncio.
# errada: `print("Saldo insuficiente")` | Uma pessoa pode ler, mas o programa não fica sabendo e segue como se tivesse dado certo.
# errada: `return 0` | Zero parece uma resposta normal, como um saldo zerado. Quem chamou não percebe a falha.
