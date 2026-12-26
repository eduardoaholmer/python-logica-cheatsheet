# titulo: Dias entre datas
# secao: modulos
# nivel: médio
# enunciado: `dias_entre` recebe duas datas em texto, no formato `"2026-12-25"`, e devolve quantos dias há entre elas, sempre positivo.
# dica: `date.fromisoformat()` lê esse formato. Subtrair duas datas dá um objeto com `.days`.

# %% inicial
from datetime import date

def dias_entre(inicio, fim):
    ...

# %% solucao
from datetime import date

def dias_entre(inicio, fim):
    diferenca = date.fromisoformat(fim) - date.fromisoformat(inicio)
    return abs(diferenca.days)

# %% testes
dias_entre("2026-12-01", "2026-12-25") == 24
dias_entre("2026-12-25", "2026-12-01") == 24
dias_entre("2024-02-28", "2024-03-01") == 2
