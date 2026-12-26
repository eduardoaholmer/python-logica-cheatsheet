# titulo: Gastos por categoria
# secao: arquivos
# nivel: difícil
# enunciado: `gastos` lê um CSV com as colunas `categoria` e `valor` e devolve um dicionário com o total de cada categoria. O arquivo `gastos.csv` já é criado para você.
# dica: `csv.DictReader(f)` entrega cada linha como dicionário. O valor chega como texto: converta com `float()`. Some com o padrão do `.get(chave, 0)`.

# %% inicial
import csv

with open("gastos.csv", "w", encoding="utf-8") as f:
    f.write("categoria,valor\nmercado,50.5\nlazer,30\nmercado,20\n")

def gastos(caminho):
    ...

# %% solucao
import csv

with open("gastos.csv", "w", encoding="utf-8") as f:
    f.write("categoria,valor\nmercado,50.5\nlazer,30\nmercado,20\n")

def gastos(caminho):
    totais = {}
    with open(caminho, newline="", encoding="utf-8") as f:
        for linha in csv.DictReader(f):
            categoria = linha["categoria"]
            totais[categoria] = totais.get(categoria, 0) + float(linha["valor"])
    return totais

# %% testes
gastos("gastos.csv") == {"mercado": 70.5, "lazer": 30.0}
erro_de(gastos, "nao-existe.csv") == "FileNotFoundError"
