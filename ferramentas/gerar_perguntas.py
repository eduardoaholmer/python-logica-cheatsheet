"""Junta perguntas/*.py em perguntas.json, que é o que o navegador carrega.

Em "aparece" e "complete", o resultado vem de executar o código: ninguém o escreve,
então ele não tem como estar errado.

Uso: python3 ferramentas/gerar_perguntas.py
"""

import contextlib
import json
import re
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "python"))

from motor import executar  # noqa: E402

DESTINO = RAIZ / "perguntas.json"
TIPOS = ("aparece", "complete", "erro", "quando")
LACUNA = "____"


def o_que_aparece(codigo):
    """O texto que a pessoa vê ao rodar, com o nome do erro no fim, se houver."""
    # Algumas perguntas gravam arquivos: que seja longe do projeto
    with tempfile.TemporaryDirectory() as pasta, contextlib.chdir(pasta):
        resultado = executar(codigo)
    linhas = []
    for passo in resultado["passos"]:
        linhas += [passo["impresso"].rstrip("\n")] if passo["impresso"] else []
        linhas += [passo["valor"]] if passo["valor"] is not None else []
    if resultado["erro"]:
        linhas.append(f"Dá erro: {resultado['erro']['tipo']}")
    return "\n".join(linhas) or "Nada aparece"


def _ler_opcao(texto):
    resposta, porque = texto.split(" | ", 1)
    return {"texto": resposta.replace("\\n", "\n"), "porque": porque}


def ler_pergunta(trecho, secao):
    linhas = trecho.strip().splitlines()
    fim = next((i for i, linha in enumerate(linhas) if not linha.startswith("# ")), len(linhas))
    pares = [re.fullmatch(r"# (\w+): (.+)", linha).groups() for linha in linhas[:fim]]
    campos = {nome: valor for nome, valor in pares if nome != "errada"}
    codigo = "\n".join(linhas[fim:]).strip()

    pergunta = {
        "id": campos["id"],
        "secao": secao,
        "tipo": campos["tipo"],
        "enunciado": campos["enunciado"],
        "aula": f"aula-{secao}-{campos['aula']}",
        "codigo": codigo,
        "certa": {"texto": campos.get("certa"), "porque": campos["porque"]},
        "erradas": [_ler_opcao(valor) for nome, valor in pares if nome == "errada"],
    }
    if pergunta["tipo"] == "aparece":
        if "certa" in campos:
            raise ValueError(f"{campos['id']}: em 'aparece', a resposta vem do Python")
        pergunta["certa"]["texto"] = o_que_aparece(codigo)
    if pergunta["tipo"] == "complete":
        pergunta["mostra"] = o_que_aparece(codigo.replace(LACUNA, campos["certa"]))
    if "lanca" in campos:
        pergunta["lanca"] = campos["lanca"]
    return pergunta


def ler_arquivo(caminho):
    cabecalho, *trechos = re.split(
        r"^# %% pergunta\n", caminho.read_text(encoding="utf-8"), flags=re.M
    )
    secao = re.search(r"^# secao: (.+)$", cabecalho, flags=re.M)[1]
    return [ler_pergunta(trecho, secao) for trecho in trechos]


def gerar():
    perguntas = [p for c in sorted((RAIZ / "perguntas").glob("*.py")) for p in ler_arquivo(c)]
    return json.dumps(perguntas, ensure_ascii=False, indent=2) + "\n"


if __name__ == "__main__":
    DESTINO.write_text(gerar(), encoding="utf-8")
    print(f"{DESTINO.name} atualizado")
