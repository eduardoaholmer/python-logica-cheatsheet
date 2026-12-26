# titulo: Salvar lista
# secao: arquivos
# nivel: fácil
# enunciado: `salvar` recebe um caminho e uma lista de textos, e grava um item por linha. Todas as linhas terminam com `\n`, até a última.
# dica: Abra com `"w"` e percorra a lista com `for`, escrevendo o item seguido de `"\n"`.

# %% inicial
def salvar(caminho, itens):
    ...

def ler(caminho):  # já pronta, os testes usam
    with open(caminho, encoding="utf-8") as f:
        return f.read()

open("compras.txt", "w").close()

# %% solucao
def salvar(caminho, itens):
    with open(caminho, "w", encoding="utf-8") as f:
        for item in itens:
            f.write(item + "\n")

def ler(caminho):  # já pronta, os testes usam
    with open(caminho, encoding="utf-8") as f:
        return f.read()

open("compras.txt", "w").close()

# %% testes
[salvar("compras.txt", ["pão", "café"]), ler("compras.txt")][1] == "pão\ncafé\n"
[salvar("compras.txt", ["chá"]), ler("compras.txt")][1] == "chá\n"
