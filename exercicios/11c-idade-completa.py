# titulo: Idade completa
# secao: modulos
# nivel: difícil
# enunciado: `idade` recebe a data de nascimento e a de hoje como texto, tipo `"2004-05-20"`, e devolve quantos anos completos a pessoa tem. Antes do aniversário, o ano ainda não conta.
# dica: Subtraia os anos. Depois compare o mês e o dia juntos, como tuplas: `(hoje.month, hoje.day) < (nasc.month, nasc.day)` diz se o aniversário ainda não chegou.

# %% inicial
from datetime import date

def idade(nascimento, hoje):
    ...

# %% solucao
from datetime import date

def idade(nascimento, hoje):
    nasc = date.fromisoformat(nascimento)
    hoje = date.fromisoformat(hoje)
    anos = hoje.year - nasc.year
    if (hoje.month, hoje.day) < (nasc.month, nasc.day):
        anos -= 1
    return anos

# %% testes
idade("2004-05-20", "2026-05-20") == 22
idade("2004-05-20", "2026-05-19") == 21
idade("2004-12-31", "2026-01-01") == 21
idade("2026-01-01", "2026-06-01") == 0
