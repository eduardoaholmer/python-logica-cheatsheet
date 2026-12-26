# titulo: Linhas preenchidas
# secao: arquivos
# nivel: médio
# enunciado: `contar_linhas` recebe o caminho de um arquivo e devolve quantas linhas têm algum texto. O arquivo `lista.txt` já é criado para você.
# dica: Percorra o arquivo com `for`. `linha.strip()` de uma linha em branco dá `""`, que vale como falso.

# %% inicial
with open("lista.txt", "w", encoding="utf-8") as f:
    f.write("pão\n\nleite\n   \ncafé\n")

def contar_linhas(caminho):
    ...

# %% solucao
with open("lista.txt", "w", encoding="utf-8") as f:
    f.write("pão\n\nleite\n   \ncafé\n")

def contar_linhas(caminho):
    total = 0
    with open(caminho, encoding="utf-8") as f:
        for linha in f:
            if linha.strip():
                total += 1
    return total

# %% testes
contar_linhas("lista.txt") == 3
erro_de(contar_linhas, "nao-existe.txt") == "FileNotFoundError"
