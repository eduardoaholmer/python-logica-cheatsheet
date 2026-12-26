# titulo: FizzBuzz
# secao: loops
# nivel: médio
# enunciado: `fizzbuzz` devolve uma lista de 1 até `n`, trocando múltiplos de 3 por `"Fizz"`, de 5 por `"Buzz"` e dos dois por `"FizzBuzz"`.
# dica: Teste o múltiplo dos dois primeiro. Se testar o 3 antes, o 15 nunca chega em `FizzBuzz`.

# %% inicial
def fizzbuzz(n):
    resultado = []
    ...
    return resultado

# %% solucao
def fizzbuzz(n):
    resultado = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            resultado.append("FizzBuzz")
        elif i % 3 == 0:
            resultado.append("Fizz")
        elif i % 5 == 0:
            resultado.append("Buzz")
        else:
            resultado.append(i)
    return resultado

# %% testes
fizzbuzz(5) == [1, 2, "Fizz", 4, "Buzz"]
fizzbuzz(15)[-1] == "FizzBuzz"
len(fizzbuzz(30)) == 30
fizzbuzz(0) == []
