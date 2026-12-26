# titulo: Mesclar configurações
# secao: pegadinhas
# nivel: difícil
# enunciado: `mesclar` recebe a configuração padrão e a do usuário e devolve uma nova, em que a do usuário vence. Se os dois lados tiverem um dicionário na mesma chave, junte os dois. Nenhum dos originais pode mudar.
# dica: `padrao.copy()` copia só a primeira camada: o dicionário de dentro continua o mesmo. Copie também os de dentro antes de mexer. `isinstance(valor, dict)` diz se é um dicionário.

# %% inicial
def mesclar(padrao, usuario):
    novo = padrao
    novo.update(usuario)
    return novo

# %% solucao
def mesclar(padrao, usuario):
    novo = padrao.copy()
    for chave, valor in usuario.items():
        antigo = novo.get(chave)
        if isinstance(antigo, dict) and isinstance(valor, dict):
            novo[chave] = {**antigo, **valor}
        else:
            novo[chave] = valor
    return novo

# %% testes
mesclar({"tema": "claro", "som": True}, {"tema": "escuro"}) == {"tema": "escuro", "som": True}
mesclar({"fonte": {"cor": "preto", "tamanho": 12}}, {"fonte": {"tamanho": 14}}) == {"fonte": {"cor": "preto", "tamanho": 14}}
[mesclar(p := {"f": {"a": 1}}, {"f": {"a": 2}}), p] == [{"f": {"a": 2}}, {"f": {"a": 1}}]
