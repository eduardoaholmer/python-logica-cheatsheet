# secao: arquivos

# %% pergunta
# id: arquivos-escrever-duas-vezes
# tipo: aparece
# enunciado: O que aparece ao rodar?
# aula: cuidado
# porque: O segundo `open` com `"w"` apagou o que havia. Só `dois` ficou no arquivo.
# errada: um\ndois | Isso aconteceria com `"a"` na segunda vez. O `"w"` sempre começa do zero.
# errada: um | O arquivo não fica protegido depois da primeira escrita: `"w"` substitui tudo.
# errada: umdois | Seria o resultado de escrever duas vezes no mesmo `with`, sem o `\n`.
with open("teste.txt", "w") as f:
    f.write("um")

with open("teste.txt", "w") as f:
    f.write("dois")

with open("teste.txt") as f:
    print(f.read())

# %% pergunta
# id: arquivos-modo-de-abertura
# tipo: complete
# enunciado: Qual modo acrescenta a terça sem perder a segunda?
# aula: cuidado
# certa: "a"
# porque: `"a"` vem de append: escreve depois do que já existe.
# errada: "w" | Apagaria a segunda ao abrir. Só a terça ficaria no arquivo.
# errada: "r" | Abre só para ler. O `write` lançaria erro.
# errada: "x" | Serve para criar um arquivo novo. Como ele já existe, lança `FileExistsError`.
with open("diario.txt", "w") as f:
    f.write("segunda\n")

with open("diario.txt", ____) as f:
    f.write("terça\n")

with open("diario.txt") as f:
    print(f.read())

# %% pergunta
# id: arquivos-sem-quebra-de-linha
# tipo: erro
# enunciado: Cada nome deveria ficar numa linha, mas aparece `AnaBia`. Como corrigir?
# aula: cuidado
# certa: Escrever `"Ana\n"` e `"Bia\n"`
# porque: O `write` grava exatamente o texto recebido. A quebra de linha é um caractere, e você precisa pedir.
# errada: Abrir com `"a"` em vez de `"w"` | Mudaria onde a escrita começa. Os dois nomes continuariam grudados.
# errada: Usar um `with` para cada nome | O segundo `"w"` apagaria o primeiro nome, e sobraria só `Bia`.
# errada: Trocar `read()` por `readlines()` | O arquivo tem uma linha só. A leitura não separa o que foi gravado junto.
with open("nomes.txt", "w") as f:
    f.write("Ana")
    f.write("Bia")

with open("nomes.txt") as f:
    print(f.read())

# %% pergunta
# id: arquivos-arquivo-enorme
# tipo: quando
# enunciado: Um arquivo de 20 GB precisa ter as linhas contadas, num computador com 8 GB de memória. Como ler?
# aula: comparacao
# certa: `for linha in f`
# porque: Só uma linha fica na memória por vez, então o tamanho do arquivo não importa.
# errada: `f.read()` | Tentaria carregar os 20 GB de uma vez num só texto.
# errada: `f.readlines()` | Também carrega tudo, agora numa lista com todas as linhas.
