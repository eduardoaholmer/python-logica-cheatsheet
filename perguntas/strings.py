# secao: strings

# %% pergunta
# id: strings-fatia
# tipo: aparece
# enunciado: O que aparece ao rodar?
# aula: fatias
# porque: A fatia começa no índice 1, que é a segunda letra, e para antes do 4: posições 1, 2 e 3.
# errada: ytho | O fim fica de fora. A letra do índice 4 não entra.
# errada: pyt | A contagem começa em 0. O índice 1 já é a segunda letra.
# errada: pyth | São duas trocas: o índice 1 não é a primeira letra, e o 4 não entra.
palavra = "python"
print(palavra[1:4])

# %% pergunta
# id: strings-limpar-email
# tipo: complete
# enunciado: O e-mail foi digitado com espaços e maiúsculas. O que falta para limpar?
# aula: metodos
# certa: email.strip().lower()
# porque: `.strip()` tira os espaços das bordas e devolve um texto. O `.lower()` age sobre ele.
# errada: email.lower() | Fica em minúsculas, mas os espaços das bordas continuam lá.
# errada: email.strip | Sem parênteses, o método não é chamado. Você só está apontando para ele.
# errada: strip(email).lower() | `strip` é um método do texto, não uma função solta. Dá `NameError`.
email = "  ANA@Email.com "
limpo = ____
print(limpo)

# %% pergunta
# id: strings-imutavel
# tipo: erro
# enunciado: O código deveria mostrar `ANA`, mas mostra `ana`. Como corrigir?
# aula: cuidado
# certa: Escrever `nome = nome.upper()`
# porque: `.upper()` não muda o texto original. Ele devolve um novo, que precisa ser guardado.
# errada: Escrever `nome.upper` sem parênteses | Aí o método nem seria chamado.
# errada: Escrever `nome[0] = "A"` | Texto é imutável: trocar uma letra pelo índice lança `TypeError`.
# errada: Escrever `upper(nome)` | `upper` é um método do texto, não uma função solta. Daria `NameError`.
nome = "ana"
nome.upper()
print(nome)

# %% pergunta
# id: strings-juntar-lista
# tipo: quando
# enunciado: Você tem `["pão", "leite", "café"]` e quer o texto `pão, leite, café`. O que usar?
# aula: metodos
# certa: `", ".join(lista)`
# porque: O separador vem antes do ponto e entra só entre os itens, sem sobrar vírgula no fim.
# errada: `lista.join(", ")` | Está invertido. Quem tem o método `join` é o texto, não a lista.
# errada: `str(lista)` | Viraria o texto com colchetes e aspas: `['pão', 'leite', 'café']`.
# errada: `lista.split(", ")` | O `split` faz o caminho contrário, de texto para lista, e só existe em textos.
