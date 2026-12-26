# titulo: Duração do filme
# secao: variaveis
# nivel: difícil
# enunciado: `duracao` recebe os minutos como texto, tipo `"135"`, e devolve `"2h15min"`.
# dica: Converta para `int`. `// 60` dá as horas inteiras e `% 60` dá os minutos que sobram. Para juntar com texto, volte para `str()` ou use uma f-string.

# %% inicial
def duracao(minutos):
    ...

# %% solucao
def duracao(minutos):
    total = int(minutos)
    horas = total // 60
    resto = total % 60
    return f"{horas}h{resto}min"

# %% testes
duracao("135") == "2h15min"
duracao("45") == "0h45min"
duracao("120") == "2h0min"
