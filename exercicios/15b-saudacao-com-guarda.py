# titulo: Saudação com guarda
# secao: padroes
# nivel: médio
# enunciado: Escreva `saudacao(nome: str | None = None) -> str`. Sem nome, ou com nome vazio, devolve `"Olá, visitante!"`. Com nome, `"Olá, Ana!"`. Anote os tipos.
# dica: Comece pela guarda: `if not nome` cobre o `None` e o texto vazio de uma vez. Depois dela, o caminho normal não precisa de `else`.

# %% inicial
def saudacao(nome=None):
    ...

# %% solucao
def saudacao(nome: str | None = None) -> str:
    """Saúda pelo nome, ou como visitante se ele faltar."""
    if not nome:
        return "Olá, visitante!"
    return f"Olá, {nome}!"

# %% testes
saudacao("Ana") == "Olá, Ana!"
saudacao() == "Olá, visitante!"
saudacao("") == "Olá, visitante!"
saudacao.__annotations__ == {"nome": str | None, "return": str}
