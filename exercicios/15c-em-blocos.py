# titulo: Em blocos
# secao: padroes
# nivel: difícil
# enunciado: Escreva `blocos(texto: str, tamanho: int) -> list[str]`, que corta o texto em pedaços do tamanho pedido. O último pode ser menor. Tamanho zero ou negativo lança `ValueError`. Anote os tipos.
# dica: Trate o tamanho inválido primeiro, com `raise`. Depois, `range(0, len(texto), tamanho)` dá o começo de cada pedaço, e uma fatia corta.

# %% inicial
def blocos(texto, tamanho):
    ...

# %% solucao
def blocos(texto: str, tamanho: int) -> list[str]:
    """Corta o texto em pedaços de até `tamanho` letras."""
    if tamanho <= 0:
        raise ValueError("o tamanho precisa ser positivo")
    return [texto[i:i + tamanho] for i in range(0, len(texto), tamanho)]

# %% testes
blocos("abcdefg", 3) == ["abc", "def", "g"]
blocos("abcd", 2) == ["ab", "cd"]
blocos("", 5) == []
erro_de(blocos, "abc", 0) == "ValueError"
erro_de(blocos, "abc", -1) == "ValueError"
blocos.__annotations__ == {"texto": str, "tamanho": int, "return": list[str]}
