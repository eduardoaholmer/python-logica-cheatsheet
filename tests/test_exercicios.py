import json
from itertools import groupby

import pytest
from conftest import ler_pagina
from gerar_exercicios import DESTINO, gerar
from motor import avaliar

EXERCICIOS = json.loads(gerar())
todos = pytest.mark.parametrize("ex", EXERCICIOS, ids=lambda ex: ex["id"])


@pytest.fixture(autouse=True)
def _pasta_temporaria(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)


@todos
def test_solucao_passa(ex):
    resultado = avaliar(ex["solucao"], ex["testes"])
    assert resultado["passou"], resultado


@todos
def test_codigo_inicial_nao_passa(ex):
    """Se o ponto de partida já passa, o desafio não testa nada."""
    resultado = avaliar(ex["inicial"], ex["testes"])
    assert resultado["erro"] is None
    assert not resultado["passou"]


def test_tres_desafios_por_secao_do_facil_ao_dificil():
    niveis = [
        (secao, [ex["nivel"] for ex in grupo])
        for secao, grupo in groupby(EXERCICIOS, key=lambda ex: ex["secao"])
    ]
    secoes = [s for s in ler_pagina().secoes if s["id"] != "resumo"]
    assert [secao for secao, _ in niveis] == [s["id"] for s in secoes]
    for (secao, encontrados), dados in zip(niveis, secoes):
        # Seção sem aula ainda não foi expandida: continua com o desafio original
        esperado = ["fácil", "médio", "difícil"] if dados["aula"] else encontrados[:1]
        assert encontrados == esperado, secao


def test_ids_unicos_e_niveis_validos():
    assert len({ex["id"] for ex in EXERCICIOS}) == len(EXERCICIOS)
    assert {ex["nivel"] for ex in EXERCICIOS} <= {"fácil", "médio", "difícil"}


def test_json_esta_atualizado():
    assert DESTINO.read_text(encoding="utf-8") == gerar(), (
        "rode: python3 ferramentas/gerar_exercicios.py"
    )
