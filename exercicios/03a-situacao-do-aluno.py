# titulo: Situação do aluno
# secao: condicionais
# nivel: fácil
# enunciado: `situacao` recebe uma nota: a partir de 7 devolve `"aprovado"`, de 5 até antes de 7 `"recuperação"`, abaixo de 5 `"reprovado"`.
# dica: Comece pela maior nota. Quando chega no `elif`, a primeira pergunta já deu falso.

# %% inicial
def situacao(nota):
    ...

# %% solucao
def situacao(nota):
    if nota >= 7:
        return "aprovado"
    elif nota >= 5:
        return "recuperação"
    return "reprovado"

# %% testes
situacao(9) == "aprovado"
situacao(7) == "aprovado"
situacao(6.9) == "recuperação"
situacao(5) == "recuperação"
situacao(2) == "reprovado"
