# titulo: Preço do ingresso
# secao: condicionais
# nivel: médio
# enunciado: `ingresso` recebe a idade e se a pessoa é estudante. Até 5 anos não paga: `0`. Estudante ou quem tem 60 anos ou mais paga `20`. O resto paga `40`.
# dica: Comece por quem não paga. A segunda pergunta junta duas condições com `or`.

# %% inicial
def ingresso(idade, estudante):
    ...

# %% solucao
def ingresso(idade, estudante):
    if idade <= 5:
        return 0
    elif estudante or idade >= 60:
        return 20
    return 40

# %% testes
ingresso(30, False) == 40
ingresso(20, True) == 20
ingresso(60, False) == 20
ingresso(5, True) == 0
ingresso(6, False) == 40
