# secao: funcoes

# %% pergunta
# id: funcoes-sem-return
# tipo: aparece
# enunciado: O que aparece ao rodar?
# aula: retorno
# porque: Chamar a função imprime `oi`. Como ela não tem `return`, devolve `None`, e é isso que `resposta` guarda.
# errada: oi | O segundo `print` também roda e mostra o que a função devolveu.
# errada: oi\noi | O texto foi impresso, não devolvido. Ele não está dentro de `resposta`.
# errada: None | A função roda na hora da chamada, mesmo dentro de um `=`. O `oi` aparece antes.
def cumprimentar():
    print("oi")

resposta = cumprimentar()
print(resposta)

# %% pergunta
# id: funcoes-devolver-valor
# tipo: complete
# enunciado: Qual linha faz a função servir para a conta do final?
# aula: retorno
# certa: return valor - desconto
# porque: O `return` entrega o 80 para quem chamou, e aí dá para somar o frete.
# errada: print(valor - desconto) | O 80 aparece na tela, mas a função devolve `None`. Somar 5 a `None` lança `TypeError`.
# errada: valor - desconto | A conta é feita e jogada fora. Sem `return`, a função devolve `None`.
# errada: total = valor - desconto | `total` existe só dentro da função e some quando ela acaba.
def preco_final(valor, desconto=0):
    ____

print(preco_final(100, 20) + 5)

# %% pergunta
# id: funcoes-return-no-loop
# tipo: erro
# enunciado: A lista tem um 7, mas o código mostra `True`. Como corrigir?
# aula: cuidado
# certa: Tirar o `return True` de dentro do `for`
# porque: Ele encerra a função logo no primeiro número, sem olhar os outros. Com o recuo do `for`, só roda depois de conferir todos.
# errada: Trocar `!=` por `==` | Isso inverte a pergunta: a função passaria a recusar os pares.
# errada: Trocar `return False` por `break` | A função continuaria acabando no primeiro número, por causa do `return True`.
# errada: Trocar `return True` por `print(True)` | Mostraria `True` a cada par e, sem um `return`, a função não entregaria a resposta.
def todos_pares(nums):
    for n in nums:
        if n % 2 != 0:
            return False
        return True

print(todos_pares([2, 4, 7]))

# %% pergunta
# id: funcoes-quantos-argumentos
# tipo: quando
# enunciado: A função `somar` deve aceitar `somar(1, 2)` e também `somar(1, 2, 3, 4)`. Como escrever o parâmetro?
# aula: parametros
# certa: `*nums`
# porque: O `*` junta todos os valores soltos numa tupla, sejam quantos forem.
# errada: `nums=0` | Isso é um valor padrão para um único argumento. O segundo número já daria erro.
# errada: `**nums` | Dois asteriscos juntam argumentos com nome, como `somar(a=1, b=2)`. Valores soltos dão erro.
