"""Confere a cola contra o Python de verdade.

Convenção do index.html: `# → resultado` é uma promessa. O teste executa o bloco e
compara. Depois de "  — " vem explicação, que é ignorada.
"""

import ast
import io
import re
import tokenize

import pytest
from conftest import ler_aulas, ler_pagina
from motor import executar

PAGINA = ler_pagina()
BLOCOS = PAGINA.blocos + [
    (f"aula-{secao}", linha, codigo)
    for aula in ler_aulas().values()
    for secao, linha, codigo in aula.blocos
]
EXPLICACAO = re.compile(r"\s{2,}— .*$")


def comentarios(codigo):
    """Pares (linha, texto) dos comentários, sem o `#`."""
    for token in tokenize.generate_tokens(io.StringIO(codigo).readline):
        if token.type == tokenize.COMMENT:
            yield token.start[0], token.string.lstrip("# ").rstrip()


def eh_literal(texto):
    try:
        ast.literal_eval(texto)
    except ValueError, SyntaxError:
        return False
    return True


def conferir(codigo):
    """Executa o bloco e devolve (quantas promessas conferiu, lista de divergências)."""
    instrucoes = ast.parse(codigo).body
    promessas, falhas = {}, []

    for linha, texto in comentarios(codigo):
        anteriores = [no for no in instrucoes if no.lineno <= linha]
        if texto.startswith("→"):
            assert anteriores, f"linha {linha}: resultado sem instrução antes"
            esperado = EXPLICACAO.sub("", texto.removeprefix("→").strip())
            promessas.setdefault(anteriores[-1].lineno, []).append(esperado)
            continue
        depois_de_expressao = anteriores and isinstance(anteriores[-1], ast.Expr)
        if depois_de_expressao and eh_literal(EXPLICACAO.sub("", texto)):
            falhas.append(f"linha {linha}: use `# → {texto}` para o resultado ser conferido")

    ambiente = {"__name__": "__main__"}
    conferidas = 0

    def ao_terminar(no, valor, impresso):
        nonlocal conferidas
        esperado = promessas.get(no.lineno)
        if esperado is None:
            return
        conferidas += len(esperado)

        if isinstance(no, ast.Assign):
            alvo = ast.unparse(no.targets[0])
            valor = eval(alvo, ambiente)
        if valor is None:
            obtido, texto = " ".join(impresso.split()), " ".join(" ".join(esperado).split())
            certo = obtido == texto
        else:
            obtido, texto = valor, " ".join(esperado)
            literal = ast.literal_eval(texto)
            certo = literal == valor and type(literal) is type(valor)
        if not certo:
            falhas.append(f"linha {no.lineno}: a cola diz {texto}, o Python diz {obtido!r}")

    erro = executar(codigo, ambiente, ao_terminar)["erro"]
    if erro:
        falhas.append(f"linha {erro['linha']}: {erro['tipo']}: {erro['mensagem']}")
    return conferidas, falhas


@pytest.mark.parametrize("codigo", [pytest.param(c, id=f"{s}-L{linha}") for s, linha, c in BLOCOS])
def test_bloco_roda_e_resultados_batem(codigo, tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)  # os exemplos de arquivo escrevem em disco
    _, falhas = conferir(codigo)
    assert not falhas, "\n".join(falhas)


TABELA = [(linha, t) for linha, t in PAGINA.celulas if "→" in t]


@pytest.mark.parametrize("texto", [pytest.param(t, id=f"L{linha}") for linha, t in TABELA])
def test_resultado_em_tabela(texto):
    expressao, esperado = texto.split("→")
    assert repr(eval(expressao)) == esperado.strip()


def test_o_conferidor_pega_resultado_errado():
    """Os dois erros que estavam publicados antes de existir este teste."""
    assert conferir('"email@exemplo.com".count("e")  # → 2')[1]
    assert conferir('sorted(["Carla", "Ana", "Bruno"], key=len)\n# → ["Ana", "Bruno", "Carla"]')[1]


def test_o_conferidor_cobra_a_seta():
    assert conferir("1 + 1  # 2")[1]
    assert not conferir("1 + 1  # soma")[1]


def test_navegacao_e_secoes_na_mesma_ordem():
    ids = [s["id"] for s in PAGINA.secoes]
    assert [n for n in PAGINA.nav if n in ids] == ids
    assert [s["numero"] for s in PAGINA.secoes] == [f"{n:02}" for n in range(1, len(ids) + 1)]
