"""Junta exercicios/*.py em exercicios.json, que é o que o navegador carrega.

Uso: python3 ferramentas/gerar_exercicios.py
"""

import json
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DESTINO = RAIZ / "exercicios.json"
CAMPOS = ("titulo", "secao", "nivel", "enunciado", "dica")
PARTES = ("inicial", "solucao", "testes")


def ler_exercicio(caminho):
    cabecalho, *partes = re.split(r"^# %% (\w+)\n", caminho.read_text(encoding="utf-8"), flags=re.M)
    campos = dict(re.findall(r"^# (\w+): (.+)$", cabecalho, flags=re.M))
    blocos = {nome: corpo.strip() for nome, corpo in zip(partes[::2], partes[1::2])}

    faltando = [c for c in CAMPOS if c not in campos] + [p for p in PARTES if p not in blocos]
    if faltando:
        raise ValueError(f"{caminho.name}: falta {', '.join(faltando)}")

    # O id sem o número: reordenar os arquivos não apaga o progresso salvo de ninguém.
    return {
        "id": caminho.stem.split("-", 1)[1],
        **{c: campos[c] for c in CAMPOS},
        "inicial": blocos["inicial"],
        "solucao": blocos["solucao"],
        "testes": blocos["testes"].splitlines(),
    }


def gerar():
    exercicios = [ler_exercicio(c) for c in sorted((RAIZ / "exercicios").glob("*.py"))]
    return json.dumps(exercicios, ensure_ascii=False, indent=2) + "\n"


if __name__ == "__main__":
    DESTINO.write_text(gerar(), encoding="utf-8")
    print(f"{DESTINO.name} atualizado")
