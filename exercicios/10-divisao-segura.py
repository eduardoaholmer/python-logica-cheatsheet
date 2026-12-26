# titulo: Divisão segura
# secao: erros
# nivel: médio
# enunciado: `dividir` devolve `a / b`. Se `b` for zero, devolve `None`. Se um deles não for número, lança `ValueError`.
# dica: Capture `ZeroDivisionError` e `TypeError` em `except` separados. No segundo, use `raise ValueError(...)`.

# %% inicial
def dividir(a, b):
    ...

# %% solucao
def dividir(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None
    except TypeError:
        raise ValueError("use números") from None

# %% testes
dividir(10, 4) == 2.5
dividir(1, 0) == None
erro_de(dividir, 10, "2") == "ValueError"
