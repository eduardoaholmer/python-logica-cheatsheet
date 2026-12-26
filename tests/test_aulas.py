import pytest
from conftest import ler_aulas, ler_pagina

AULAS = ler_aulas()
PARTES = {"pense", "definicao", "cuidado", "decorar", "alem"}
todas = pytest.mark.parametrize("secao", AULAS)


def test_toda_secao_de_conteudo_tem_aula():
    secoes = ler_pagina().secoes
    assert {s["id"] for s in secoes if s["id"] != "resumo"} == set(AULAS)
    assert {s["id"] for s in secoes if s["aula"]} == set(AULAS)  # é o que cria o botão


@todas
def test_aula_segue_o_roteiro(secao):
    ids = AULAS[secao].ids
    assert len(set(ids)) == len(ids)
    assert all(i.startswith(f"aula-{secao}-") for i in ids)
    assert {f"aula-{secao}-{parte}" for parte in PARTES} <= set(ids)
    assert AULAS[secao].blocos


@todas
def test_aula_aponta_para_a_documentacao_em_portugues(secao):
    links = AULAS[secao].links
    assert links
    assert all(link.startswith("https://docs.python.org/pt-br/3/") for link in links)
